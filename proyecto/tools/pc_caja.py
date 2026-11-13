"""PC de cajas (hoja 0x1390648 del hack, comprimida; un solo puntero), capturas 13-nov.

- Teselas que el hack dejó tal cual de la vanilla USA (recuadro «PARTY POKéMON», «CANCEL») → las de la vanilla ES
  en el mismo índice (EQUIPO POKéMON, SALIR).
- Botones propios del hack: pestaña «PARTY» (teselas 121-124) → EQUIPO y botón «CLOSE BOX» (112-120 / 128-136) →
  CERRAR CAJA (oficial Esmeralda ES). Letras de 4x7 sacadas de los propios botones (trazo 0xA, sombra en
  diagonal abajo a la derecha); J, Q, U, I a mano con el mismo trazo.
"""
from lz77 import descomprimir
import tattledex

HOJA = 0x1390648
VEN, VES = 0xDD2FE8, 0xDD3188          # misma hoja en Esmeralda USA / ES
PUNTERO = 0xF3240                      # único literal que la carga

# (fila de teselas, columna px inicial, columna px final, fondo, sombra, inglés, castellano)
BOTONES = [
    (7, 0, 72, 0xB, 0x8, 'CLOSE BOX', 'CERRAR CAJA'),
    (7, 72, 104, 0x2, 0xD, 'PARTY', 'EQUIPO'),
]
# columnas (dentro del lienzo) donde va el rótulo: el resto es el marco del botón
INTERIOR = {'CLOSE BOX': (4, 67), 'PARTY': (0, 32)}
TRAZO = 0xA


def _m(*f):
    return [[c == '#' for c in x] for x in f]


A_MANO = {
    'J': _m('...#', '...#', '...#', '...#', '#..#', '#..#', '.##.'),
    'U': _m('#..#', '#..#', '#..#', '#..#', '#..#', '#..#', '.##.'),
    'I': _m('###', '.#.', '.#.', '.#.', '.#.', '.#.', '###'),
    'Q': _m('.##.', '#..#', '#..#', '#..#', '#..#', '#.#.', '.#.#'),
}


def _px(g, t, x, y):
    return (g[t * 32 + y * 4 + x // 2] >> (4 * (x & 1))) & 15


def _pon(g, t, x, y, v):
    i = t * 32 + y * 4 + x // 2
    g[i] = (g[i] & (0xF0 if x & 1 == 0 else 0x0F)) | (v << (4 * (x & 1)))


def _lienzo(g, fila, x0, x1):
    return [[_px(g, fila * 16 + x // 8 + (y // 8) * 16, x % 8, y % 8) for x in range(x0, x1)] for y in range(16)]


def _letras(L):
    cols = [any(L[y][x] == TRAZO for y in range(16)) for x in range(len(L[0]))]
    out, cur = [], None
    for i, c in enumerate(cols + [False]):
        if c and cur is None: cur = i
        if not c and cur is not None: out.append((cur, i)); cur = None
    return out


def _glifo(L, a, b):
    filas = [y for y in range(16) if any(L[y][x] == TRAZO for x in range(a, b))]
    return filas[0], [[L[y][x] == TRAZO for x in range(a, b)] for y in range(filas[0], filas[-1] + 1)]


def _dibujar(L, x, ytop, texto, F, fondo, sombra, espacio, interior):
    for y in range(len(L)):
        for xx in range(*interior):
            if L[y][xx] in (TRAZO, sombra) and ytop - 1 <= y <= ytop + 8: L[y][xx] = fondo
    pts = set()
    for c in texto:
        if c == ' ':
            x += espacio; continue
        g = F[c]
        pts |= {(x + i, ytop + j) for j, f in enumerate(g) for i, v in enumerate(f) if v}
        x += len(g[0]) + 1
    for a, b in pts:
        if (a + 1, b + 1) not in pts: L[b + 1][a + 1] = sombra
    for a, b in pts:
        L[b][a] = TRAZO
    return x - 2                    # última columna de trazo


def aplicar(d, ven, ves, pos):
    # el paso 4 de parches.py (hojas vanilla) ya la recoloca con EQUIPO POKéMON / SALIR: seguir el puntero
    import struct
    hoja = struct.unpack_from('<I', d, PUNTERO)[0] - 0x08000000
    assert hoja == HOJA or d[HOJA:HOJA + 4] == bytes.fromhex('10001200'), 'puntero de la hoja del PC cambiado'
    g = bytearray(descomprimir(d, hoja)[0])
    assert len(g) == 4608, 'hoja del PC cambiada'
    E, S = bytes(descomprimir(ven, VEN)[0]), bytes(descomprimir(ves, VES)[0])
    t32 = lambda x, i: bytes(x[i * 32:i * 32 + 32])
    van = 0
    for i in range(len(g) // 32):
        if t32(g, i) == t32(E, i) and t32(E, i) != t32(S, i):
            g[i * 32:i * 32 + 32] = t32(S, i); van += 1
    F, sitios = {}, []
    for fila, x0, x1, fondo, sombra, en, es in BOTONES:
        L = _lienzo(g, fila, x0, x1)
        cajas = _letras(L)
        assert len(cajas) == len(en.replace(' ', '')), (en, cajas)
        ytop = None
        for c, (a, b) in zip(en.replace(' ', ''), cajas):
            y, gl = _glifo(L, a, b)
            ytop = y if ytop is None else min(ytop, y)
            F.setdefault(c, gl)
        sitios.append((fila, x0, x1, fondo, sombra, en, es, L, cajas, ytop))
    F.update(A_MANO)
    for fila, x0, x1, fondo, sombra, en, es, L, cajas, ytop in sitios:
        # comprobar que la fuente reproduce el inglés tal cual
        prueba = [f[:] for f in L]
        esp = 3 if ' ' in en else 0
        _dibujar(prueba, cajas[0][0], ytop, en, F, fondo, sombra, esp, INTERIOR[en])
        assert prueba == L, ('la fuente no reproduce', en)
        ancho = sum(len(F[c][0]) + 1 for c in es if c != ' ') - 1 + 3 * es.count(' ')
        centro = (cajas[0][0] + cajas[-1][1]) / 2
        x = int(round(centro - ancho / 2))
        ia, ib = INTERIOR[en]
        x = max(x, ia + 1)
        fin = _dibujar(L, x, ytop, es, F, fondo, sombra, 3, INTERIOR[en])
        assert fin + 1 < ib, ('no cabe', es, x, fin)
        for y in range(16):
            for xx in range(x1 - x0):
                X = x0 + xx
                _pon(g, fila * 16 + X // 8 + (y // 8) * 16, X % 8, y % 8, L[y][xx])
    pos = tattledex._poner(d, pos, bytes(g), hoja)
    print('PC: %d teselas de la vanilla ES (EQUIPO POKéMON, SALIR) + EQUIPO / CERRAR CAJA' % van)
    return pos

