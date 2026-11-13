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
# 13-nov (capturas): la otra Pokédex del hack (estilo Tattledex, SEEN/OWN en mayúsculas) usa 0x137C100, misma
# disposición: se trata igual (la lista de hojas que carga el juego está en 0x1413AB8)
HOJAS = (0x137C784, 0x137C100)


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


# Hoja 0x137C100 (Pokédex estilo Tattledex): son sprites con mapeo 1D (DISPCNT bit 6), no una hoja de 32 piezas de
# ancho; cada rótulo es un sprite: WORLD (piezas 160.., 32x16), SEEN (64.., 64x32), OWN (96.., 64x32). Letras de
# 7 px con trazo F y sombra 4 a la derecha y abajo; las que no están en WORLD/SEEN/OWN, a mano.
SPR = [(160, 32, 4, 'WORLD', 'MUNDO'), (64, 64, 6, 'SEEN', 'VIST.'), (96, 64, 6, 'OWN', 'CAPT.')]
LETRA7 = {
    'V': _m('#...#', '#...#', '#...#', '#...#', '.#.#.', '.#.#.', '..#..'),
    'I': _m('###', '.#.', '.#.', '.#.', '.#.', '.#.', '###'),
    'T': _m('#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'),
    'C': _m('.###.', '#...#', '#....', '#....', '#....', '#...#', '.###.'),
    'A': _m('.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'),
    'P': _m('####.', '#...#', '#...#', '####.', '#....', '#....', '#....'),
    'M': _m('#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#'),
    'U': _m('#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'),
    '.': _m('.', '.', '.', '.', '.', '.', '#'),
}


def _rotulos_spr(gh):
    def lienzo(t0, w):
        return [(t0 + (y // 8) * (w // 8) + x // 8, (y % 8) * 8 + x % 8) for y in range(32 if w == 64 else 16)
                for x in range(w)]

    def get(t, i):
        return (gh[t * 32 + i // 2] >> (4 * (i & 1))) & 15

    def put(t, i, v):
        b = t * 32 + i // 2
        gh[b] = (gh[b] & 0xF0) | v if i & 1 == 0 else (gh[b] & 0x0F) | v << 4
    fuente = {}
    for t0, w, y0, en, _ in SPR:
        L = lienzo(t0, w)
        px = lambda x, y: get(*L[y * w + x])
        cols = [x for x in range(w) if any(px(x, y) == 0xF for y in range(y0, y0 + 7))]
        grupos, cur = [], [cols[0]]
        for x in cols[1:]:
            if x == cur[-1] + 1: cur.append(x)
            else: grupos.append(cur); cur = [x]
        grupos.append(cur)
        assert len(grupos) == len(en), (en, grupos)
        for c, gx in zip(en, grupos):
            fuente.setdefault(c, [[px(x, y) == 0xF for x in gx] for y in range(y0, y0 + 7)])
    fuente.update(LETRA7)
    for t0, w, y0, en, es in SPR:
        L = lienzo(t0, w)
        h = len(L) // w
        x0 = min(x for x in range(w) if any(get(*L[y * w + x]) == 0xF for y in range(y0, y0 + 7)))
        for y in range(y0 - 1, min(y0 + 8, h)):
            for x in range(w):
                if get(*L[y * w + x]) in (0xF, 0x4): put(*L[y * w + x], 0)
        trz, x = set(), x0
        for c in es:
            g = fuente[c]
            for yy, f in enumerate(g):
                for xx, v in enumerate(f):
                    if v: trz.add((x + xx, y0 + yy))
            x += len(g[0]) + 1
        assert x <= 46, (es, x)          # las cifras van en x 48 del sprite
        for a, b in trz:
            for da, db in ((1, 0), (0, 1), (1, 1)):
                if (a + da, b + db) not in trz: put(*L[(b + db) * w + a + da], 4)
        for a, b in trz:
            put(*L[b * w + a], 0xF)


def aplicar(d, ven, ves, pos):
    for h in HOJAS:
        pos = _aplicar(d, ven, ves, pos, h)
    return pos


def _aplicar(d, ven, ves, pos, HACK):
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
    if HACK == 0x137C100:
        _rotulos_spr(gh)
    else:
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
