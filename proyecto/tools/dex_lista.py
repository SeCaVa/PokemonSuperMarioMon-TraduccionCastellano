"""Hoja de la lista de la Pokédex del hack (0x137C784, «Seen/Own», SELECT/START…), barrido 11-nov.

Es la hoja vanilla gPokedexMenu_Gfx (EN 0xDC234C, ES 0xDC2398) recoloreada y recolocada por el hack: cada pieza
que coincide de forma (misma forma, otros índices de color) con una pieza de la inglesa que cambia en la
castellana se sustituye por la castellana con la misma correspondencia de colores.
«Seen»/«Own» los redibujó el hack con su propia letra (la ES pone AVISTADOS/ATRAPADOS, que no caben): se pintan
«Vist.»/«Capt.» con letras del mismo estilo (trazo F, sombra 4 a la derecha y abajo) en su hueco de la hoja.
"""
import struct
from lz77 import descomprimir, comprimir

HACK, VEN, VES = 0x137C784, 0xDC234C, 0xDC2398


def _px(g, t):
    return [(g[t * 32 + i // 2] >> (4 * (i & 1))) & 15 for i in range(64)]


def _canon(p):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in p)


def _m(*f):
    return [[c == '#' for c in x] for x in f]


LETRA = {
    'V': _m('#...#', '#...#', '#...#', '.#.#.', '..#..'), 'i': _m('#', '.', '#', '#', '#'),
    's': _m('.###', '#...', '.##.', '...#', '###.'), 't': _m('.#.', '###', '.#.', '.#.', '..#'),
    '.': _m('.', '.', '.', '.', '#'), 'C': _m('.###', '#...', '#...', '#...', '.###'),
    'a': _m('.##.', '...#', '.###', '#..#', '.###'), 'p': _m('###.', '#..#', '###.', '#...', '#...'),
}


def _rotulo(gh, y0, texto, x0=80, x1=112):
    def get(x, y):
        t, i = (y // 8) * 32 + x // 8, (y % 8) * 8 + x % 8
        return (gh[t * 32 + i // 2] >> (4 * (i & 1))) & 15

    def put(x, y, v):
        t, i = (y // 8) * 32 + x // 8, (y % 8) * 8 + x % 8
        b = t * 32 + i // 2
        gh[b] = (gh[b] & 0xF0) | v if i & 1 == 0 else (gh[b] & 0x0F) | v << 4
    for y in range(y0, y0 + 6):
        for x in range(x0 - 1, x1):
            if get(x, y) in (0xF, 0x4): put(x, y, 0)
    trz, x = set(), x0
    for c in texto:
        g = LETRA[c]
        for yy, f in enumerate(g):
            for xx, v in enumerate(f):
                if v: trz.add((x + xx, y0 + yy))
        x += len(g[0]) + 1
    assert x <= x1, texto
    for a, b in trz:
        for da, db in ((1, 0), (0, 1), (1, 1)):
            if (a + da, b + db) not in trz: put(a + da, b + db, 4)
    for a, b in trz:
        put(a, b, 0xF)


def aplicar(d, ven, ves, pos):
    gh = bytearray(descomprimir(d, HACK)[0])
    ge, gs = descomprimir(ven, VEN)[0], descomprimir(ves, VES)[0]
    por_forma = {}
    for j in range(len(ge) // 32):
        por_forma.setdefault(_canon(_px(ge, j)), []).append(j)
    cambiadas = sin_color = 0
    for t in range(len(gh) // 32):
        ph = _px(gh, t)
        if len(set(ph)) < 2: continue
        js = [j for j in por_forma.get(_canon(ph), []) if ge[j * 32:j * 32 + 32] != gs[j * 32:j * 32 + 32]]
        if len({bytes(gs[j * 32:j * 32 + 32]) for j in js}) != 1: continue
        j = js[0]
        pe, ps = _px(ge, j), _px(gs, j)
        m = dict(zip(pe, ph))
        if not all(c in m for c in ps):
            sin_color += 1; continue
        n = [m[c] for c in ps]
        gh[t * 32:t * 32 + 32] = bytes(n[2 * i] | n[2 * i + 1] << 4 for i in range(32))
        cambiadas += 1
    _rotulo(gh, 16, 'Vist.')
    _rotulo(gh, 24, 'Capt.')
    blo = comprimir(bytes(gh))
    assert d[pos:pos + len(blo)] == b'\xff' * len(blo), 'espacio libre ocupado'
    d[pos:pos + len(blo)] = blo
    v, nv = struct.pack('<I', 0x08000000 + HACK), struct.pack('<I', 0x08000000 + pos)
    sit, k = 0, 0
    while True:
        k = d.find(v, k)
        if k == -1: break
        if k % 4 == 0: d[k:k + 4] = nv; sit += 1
        k += 1
    assert sit, 'sin punteros a %X' % HACK
    print('lista de la Pokédex %X: %d piezas ES (%d sin color) → %X (%d punteros)' % (HACK, cambiadas, sin_color, pos, sit))
    return (pos + len(blo) + 3) & ~3
