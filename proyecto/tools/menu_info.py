"""menu_info del hack (gMenuInfoElements_Gfx, 128x128 4bpp SIN comprimir, 0x1380B38; un literal en 0x1D1AB0):
tipos y TYPE/POWER/ACCURACY/PP/EFFECT del estuche de MT y del menú de movimientos. Regla del barrido
menu_info_ingles (13-nov). El hack la deja como la vanilla USA salvo la caja 0x04 (FAIRY): las teselas iguales a la
USA se cambian por las de la Esmeralda ES en el mismo índice (oficial); FAIRY → HADA con letras de las cajas de la
propia hoja (A de FAIRY, H de HIELO, D de DRAGÓN de la ES; tinta 0xF, sombra 0xE a la derecha y abajo).
"""
HOJA = 0x1380B38
VEN, VES = 0xDC4378, 0xDC4410
TINTA, SOMBRA = 0xF, 0xE


def _px(g, t, x, y):
    return (g[t * 32 + y * 4 + x // 2] >> (4 * (x & 1))) & 15


def _pon(g, t, x, y, v):
    i = t * 32 + y * 4 + x // 2
    g[i] = (g[i] & (0xF0 if x & 1 == 0 else 0x0F)) | (v << (4 * (x & 1)))


def _caja(g, t0):
    """caja de tipo de 32x16 px (4 teselas de ancho, 2 filas) → lienzo [y][x]"""
    return [[_px(g, t0 + x // 8 + (y // 8) * 16, x % 8, y % 8) for x in range(32)] for y in range(16)]


def _letras(L):
    cols = [any(L[y][x] == TINTA for y in range(16)) for x in range(32)]
    out, cur = [], None
    for i, c in enumerate(cols + [False]):
        if c and cur is None: cur = i
        if not c and cur is not None: out.append((cur, i)); cur = None
    return [[[L[y][x] == TINTA for x in range(a, b)] for y in range(16)] for a, b in out], out


def aplicar(d, ven, ves, pos):
    E, S = ven[VEN:VEN + 0x2000], ves[VES:VES + 0x2000]
    g = bytearray(d[HOJA:HOJA + 0x2000])
    assert g[0x24 * 32:0x28 * 32] == E[0x24 * 32:0x28 * 32], 'menu_info del hack movido'
    t32 = lambda x, i: bytes(x[i * 32:i * 32 + 32])
    n = 0
    for i in range(256):
        if t32(g, i) == t32(E, i) and t32(E, i) != t32(S, i):
            g[i * 32:i * 32 + 32] = t32(S, i); n += 1
    # FAIRY → HADA
    fairy = _caja(g, 0x04)
    gl_f, pos_f = _letras(fairy)
    assert len(gl_f) == 5, 'FAIRY'
    hielo, _ = _letras(_caja(S, 0x4C))
    dragon, _ = _letras(_caja(S, 0xA0))
    F = {'A': gl_f[1], 'H': hielo[0], 'D': dragon[0]}
    fondo = {y: fairy[y][1] for y in range(16)}          # columna 1: fondo de cada fila (franja de dos colores)
    x0, x1 = pos_f[0][0], pos_f[-1][1] + 1
    for y in range(16):
        for x in range(x0, x1 + 1):
            if fairy[y][x] in (TINTA, SOMBRA): fairy[y][x] = fondo[y]
    texto = 'HADA'
    ancho = sum(len(F[c][0]) + 1 for c in texto) - 1
    x = (x0 + x1 - 1) // 2 - ancho // 2
    pts = set()
    for c in texto:
        pts |= {(x + i, y) for y in range(16) for i, v in enumerate(F[c][y]) if v}
        x += len(F[c][0]) + 1
    for a, b in pts:
        for da, db in ((1, 0), (0, 1), (1, 1)):
            if (a + da, b + db) not in pts and fairy[b + db][a + da] != TINTA: fairy[b + db][a + da] = SOMBRA
    for a, b in pts:
        fairy[b][a] = TINTA
    for y in range(16):
        for xx in range(32):
            _pon(g, 0x04 + xx // 8 + (y // 8) * 16, xx % 8, y % 8, fairy[y][xx])
    d[HOJA:HOJA + 0x2000] = g
    print('menu_info: %d teselas de la Esmeralda ES + HADA' % n)
    return pos
