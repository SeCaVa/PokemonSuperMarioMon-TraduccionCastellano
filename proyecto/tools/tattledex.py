"""Lista del Tattledex (hoja 0x137B044 del hack), capturas 13-nov.

Pantalla principal (mapa 0x137EF74): «MENU» y «SEARCH» bajo los botones START/SELECT → MENÚ y BUSCAR (como la
Esmeralda ES). Menú de START (mapa 0x137ECB4): BACK TO LIST / LIST TOP / LIST BOTTOM / CLOSE TATTLEDEX → VER LA
LISTA / IR AL INICIO / IR AL FINAL / CERRAR (la Esmeralda ES dice VER LA LISTA, IR AL INICIO, IR AL FINAL,
CERRAR POKéDEX; «CERRAR TATTLEDEX» no cabe en la caja). El logo TATTLE DEX es el nombre del aparato y se queda.
Las letras salen de las propias palabras inglesas (trazo de un color con sombra a la derecha y abajo); las que no
están (B grande; V, R, N y F finas) van a mano con el mismo trazo. Las teselas que cambian y se comparten con otra
cosa pasan a huecos libres de la hoja (ningún mapa los usa).
"""
import struct
from lz77 import descomprimir, comprimir

HOJA = 0x137B044
MAPAS = (0x137EF74, 0x137F0EC, 0x137ECB4)


def _m(*f):
    return [[c == '#' for c in x] for x in f]


# (mapa, y0, alto, trazo, sombra, [(x0, x1, inglés, castellano)])
RENGLONES = [
    (0x137EF74, 150, 9, 0xF, 0x4, [(114, 146, 'MENU', 'MENÚ'), (148, 182, 'SEARCH', 'BUSCAR')]),
    (0x137ECB4, 11, 9, 0xF, 0x3, [(142, 234, 'BACK TO LIST', 'VER LA LISTA')]),
    (0x137ECB4, 27, 9, 0xF, 0x3, [(142, 234, 'LIST TOP', 'IR AL INICIO')]),
    (0x137ECB4, 43, 9, 0xF, 0x3, [(142, 234, 'LIST BOTTOM', 'IR AL FINAL')]),
    (0x137ECB4, 59, 9, 0xF, 0x3, [(142, 234, 'CLOSE TATTLEDEX', 'CERRAR')]),
]
A_MANO = {
    ('grande', 'B'): _m('###.', '#..#', '#..#', '###.', '#..#', '#..#', '#..#', '#..#', '###.'),
    ('fina', 'V'): _m('#...#', '#...#', '#...#', '#...#', '#...#', '.#.#.', '.#.#.', '..#..', '..#..'),
    ('fina', 'R'): _m('####.', '#...#', '#...#', '#...#', '####.', '#.#..', '#..#.', '#...#', '#...#'),
    ('fina', 'N'): _m('#...#', '##..#', '##..#', '#.#.#', '#.#.#', '#..##', '#..##', '#...#', '#...#'),
    ('fina', 'F'): _m('#####', '#....', '#....', '#....', '####.', '#....', '#....', '#....', '#....'),
}


def _hoja(g):
    return [[[(g[t * 32 + (y * 8 + x) // 2] >> (4 * (x & 1))) & 15 for x in range(8)] for y in range(8)]
            for t in range(len(g) // 32)]


def _bytes(T):
    return bytes(T[t][y][x] | T[t][y][x + 1] << 4 for t in range(len(T)) for y in range(8) for x in range(0, 8, 2))


def _pantalla(T, M):
    alto = (len(M) + 31) // 32 * 8
    scr = [[0] * 256 for _ in range(alto)]
    for k, v in enumerate(M):
        t, hf, vf = v & 0x3FF, v >> 10 & 1, v >> 11 & 1
        if t >= len(T): continue
        cx, cy = (k % 32) * 8, (k // 32) * 8
        for y in range(8):
            for x in range(8):
                scr[cy + y][cx + x] = T[t][7 - y if vf else y][7 - x if hf else x]
    return scr


def _letras(scr, x0, x1, y0, alto, trazo):
    cols = [any(scr[y][x] == trazo for y in range(y0, y0 + alto)) for x in range(x0, x1)]
    out, cur = [], None
    for i, c in enumerate(cols + [False]):
        if c and cur is None: cur = i
        if not c and cur is not None:
            out.append((x0 + cur, [[scr[y][x0 + x] == trazo for x in range(cur, i)] for y in range(y0, y0 + alto)]))
            cur = None
    return out


def _fuente(scr_por_mapa):
    F, espacio = {}, {}
    for mapa, y0, alto, trazo, sombra, cosas in RENGLONES:
        clase = 'grande' if mapa == 0x137EF74 else 'fina'
        scr = scr_por_mapa[mapa]
        for x0, x1, en, es in cosas:
            L = _letras(scr, x0, x1, y0, alto, trazo)
            letras = en.replace(' ', '')
            assert len(L) == len(letras), (en, len(L))
            for c, (x, g) in zip(letras, L):
                F.setdefault((clase, c), g)
            # hueco de una palabra a otra (para el espacio)
            pal = en.split(' ')
            k = 0
            for p in pal[:-1]:
                k += len(p)
                espacio[clase] = max(espacio.get(clase, 0), L[k][0] - (L[k - 1][0] + len(L[k - 1][1][0])))
    F.update(A_MANO)
    return F, espacio


def _pintar(scr, x0, x1, y0, alto, trazo, sombra, es, F, clase, espacio):
    # empieza donde empezaba la palabra inglesa; borrar trazo y sombra con el fondo de la fila (a la izquierda)
    x = _letras(scr, x0, x1, y0, alto, trazo)[0][0]
    for y in range(y0 - 1, y0 + alto + 1):
        for xx in range(x0, x1):
            # en la caja del menú se borra todo (quedaba un píxel de otro color tras BOTTOM)
            if scr[y][xx] in (trazo, sombra) or (clase == 'fina' and y >= y0):
                scr[y][xx] = scr[y][x0 - 1]
    hueco = espacio.get(clase, 4) - 1           # tras cada letra ya va 1 px de separación
    pts = set()
    for c in es:
        if c == ' ':
            x += hueco; continue
        base = 'U' if c == 'Ú' else c
        g = F[(clase, base)]
        for yy, f in enumerate(g):
            for xx, v in enumerate(f):
                if v: pts.add((x + xx, y0 + yy))
        if c == 'Ú':
            pts |= {(x + 2, y0 - 1), (x + 3, y0 - 1)}
        x += len(g[0]) + 1
    assert x <= x1, ('no cabe', es, x, x1)
    for a, b in pts:
        for da, db in ((1, 0), (0, 1), (1, 1)):
            if (a + da, b + db) not in pts: scr[b + db][a + da] = sombra
    for a, b in pts:
        scr[b][a] = trazo


def aplicar(d, pos):
    viejo = _hoja(descomprimir(d, HOJA)[0])
    mapas = {a: list(struct.unpack('<%dH' % (len(descomprimir(d, a)[0]) // 2), bytes(descomprimir(d, a)[0])))
             for a in MAPAS}
    scrs = {a: _pantalla(viejo, M) for a, M in mapas.items()}
    F, espacio = _fuente(scrs)
    usadas = {v & 0x3FF for M in mapas.values() for v in M}
    libres = [t for t in range(len(viejo)) if t not in usadas]
    for mapa, y0, alto, trazo, sombra, cosas in RENGLONES:
        scr = scrs[mapa]
        clase = 'grande' if mapa == 0x137EF74 else 'fina'
        for x0, x1, en, es in cosas:
            _pintar(scr, x0, x1, y0, alto, trazo, sombra, es, F, clase, espacio)
    deseo = {}
    for a, M in mapas.items():
        scr = scrs[a]
        for k, v in enumerate(M):
            t, hf, vf = v & 0x3FF, v >> 10 & 1, v >> 11 & 1
            if t >= len(viejo): continue
            cx, cy = k % 32 * 8, k // 32 * 8
            c = [[0] * 8 for _ in range(8)]
            for y in range(8):
                for x in range(8):
                    c[7 - y if vf else y][7 - x if hf else x] = scr[cy + y][cx + x]
            deseo.setdefault(t, {}).setdefault(tuple(map(tuple, c)), []).append((a, k))
    T = [[f[:] for f in t] for t in viejo]
    nuevas = cambiadas = 0
    for t, conts in deseo.items():
        orig = tuple(map(tuple, viejo[t]))
        orden = sorted(conts, key=lambda c: (c != orig, -len(conts[c])))
        if orden[0] != orig:
            T[t] = [list(f) for f in orden[0]]; cambiadas += 1
        for c in orden[1:]:
            assert libres, 'hoja %X sin teselas libres' % HOJA
            n = libres.pop(0); T[n] = [list(f) for f in c]; nuevas += 1
            for a, k in conts[c]:
                mapas[a][k] = (mapas[a][k] & ~0x3FF) | n
    pos = _poner(d, pos, _bytes(T), HOJA)
    if nuevas:
        for a, M in mapas.items():
            pos = _poner(d, pos, struct.pack('<%dH' % len(M), *M), a)
    print('Tattledex %X: %d teselas cambiadas, %d en huecos libres' % (HOJA, cambiadas, nuevas))
    return pos


def _poner(d, pos, datos, viejo_dir):
    blo = comprimir(datos)
    assert d[pos:pos + len(blo)] == b'\xff' * len(blo), 'espacio libre ocupado'
    d[pos:pos + len(blo)] = blo
    v, nv = struct.pack('<I', 0x08000000 + viejo_dir), struct.pack('<I', 0x08000000 + pos)
    sit, k = 0, 0
    while True:
        k = d.find(v, k)
        if k == -1: break
        if k % 4 == 0: d[k:k + 4] = nv; sit += 1
        k += 1
    assert sit, 'sin punteros a %X' % viejo_dir
    return (pos + len(blo) + 3) & ~3
