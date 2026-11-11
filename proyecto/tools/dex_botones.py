"""Botones del buscador de la Pokédex del hack (hojas propias con rótulos en inglés), barrido 11-nov.

Las letras salen de la propia hoja: trazo de un color + sombra a la derecha y abajo (al repintar el inglés con
este modelo sale idéntico). Cada palabra inglesa se busca en todos los mapas que usan la hoja (también los mapas
de origen con botones resaltados o en espejo), se repinta en castellano centrada en el mismo sitio y se vuelve a
las teselas celda a celda; si una tesela tiene que mostrar dos cosas, se duplica al final de la hoja (la hoja se
carga con 0x2000 bytes = 256 teselas). Textos de la Esmeralda ES: BUSCAR, CAMBIO, SALIR, NOMBRE, TIPO, ORDEN, MODO.
"""
import struct
from lz77 import descomprimir, comprimir

# hoja → mapas que la usan (0x140ADA0: buscador nuevo del hack; 0xE9D40: buscador de la vanilla). El mapa 0x137EF74
# (piezas sueltas y en espejo de la animación) usa las mismas teselas y se queda como está: sale ya en castellano.
HOJAS = {0x137DDB8: (0x137FE60, 0x137FCAC)}   # 0x137A474 (buscador vanilla) ya va en graf_pares.json
PALABRAS = [('SEARCH', 'BUSCAR'), ('SHIFT', 'CAMBIO'), ('CANCEL', 'SALIR'), ('NAME', 'NOMBRE'),
            ('TYPE', 'TIPO'), ('ORDER', 'ORDEN'), ('MODE', 'MODO')]
# de dónde se sacan las letras: mapa 0x137FE60 de la hoja 0x137DDB8, (x0, x1, y0, palabra, fuente)
MUESTRAS = [(5, 35, 4, 'SEARCH', 'e'), (53, 83, 4, 'SHIFT', 'a'), (101, 131, 4, 'CANCEL', 'e'),
            (4, 36, 20, 'NAME', 'a'), (4, 36, 36, 'COLOR', 'a'), (4, 36, 52, 'TYPE', 'a'),
            (4, 36, 68, 'ORDER', 'a'), (4, 36, 84, 'MODE', 'a')]


def _m(*filas):
    return [[c == '#' for c in f] for f in filas]


# letras estrechas que la hoja no trae (a mano, mismo estilo)
ESTRECHA_EXTRA = {
    'O': _m('.##.', '#..#', '#..#', '#..#', '#..#', '#..#', '.##.'),
    'M': _m('#..#', '####', '####', '#..#', '#..#', '#..#', '#..#'),
    'B': _m('###.', '#..#', '#..#', '###.', '#..#', '#..#', '###.'),
    'U': _m('#..#', '#..#', '#..#', '#..#', '#..#', '#..#', '.##.'),
    'I': _m('###', '.#.', '.#.', '.#.', '.#.', '.#.', '###'),
}


def _hoja(g):
    return [[[(g[t * 32 + (y * 8 + x) // 2] >> (4 * (x & 1))) & 15 for x in range(8)] for y in range(8)]
            for t in range(len(g) // 32)]


def _bytes(T):
    return bytes(T[t][y][x] | T[t][y][x + 1] << 4 for t in range(len(T)) for y in range(8) for x in range(0, 8, 2))


def _pantalla(T, M):
    scr = [[0] * 256 for _ in range(160)]
    for k, v in enumerate(M):
        t, hf, vf = v & 0x3FF, v >> 10 & 1, v >> 11 & 1
        if t >= len(T): continue
        cx, cy = (k % 32) * 8, (k // 32) * 8
        for y in range(8):
            for x in range(8):
                scr[cy + y][cx + x] = T[t][7 - y if vf else y][7 - x if hf else x]
    return scr


def _letras(scr, x0, x1, y0):
    cols = [any(scr[y][x] == 3 for y in range(y0, y0 + 7)) for x in range(x0, x1)]
    grupos, cur = [], None
    for i, c in enumerate(cols + [False]):
        if c and cur is None: cur = i
        if not c and cur is not None: grupos.append((cur, i)); cur = None
    return [[[scr[y0 + yy][x0 + xx] == 3 for xx in range(a, b)] for yy in range(7)] for a, b in grupos]


def _mascara(glifos):
    """Trazo de la palabra: conjunto de (dx, dy) y ancho."""
    s, x = set(), 0
    for g in glifos:
        for yy, f in enumerate(g):
            for xx, v in enumerate(f):
                if v: s.add((x + xx, yy))
        x += len(g[0]) + 1
    return s, x - 1


def _buscar(scr, mask, ancho):
    """Posiciones (x, y, color) donde la palabra está escrita con trazo de un solo color."""
    out = []
    for y in range(0, 160 - 7):
        for x in range(0, 256 - ancho):
            c = scr[y][x + min(dx for dx, dy in mask if dy == 0)] if any(dy == 0 for _, dy in mask) else None
            if c is None: continue
            if all(scr[y + dy][x + dx] == c for dx, dy in mask) and \
                    all(scr[y + dy][x + dx] != c for dy in range(7) for dx in range(ancho) if (dx, dy) not in mask):
                out.append((x, y, c))
    return out


def _repintar(scr, x, y, c, mask_en, ancho_en, mask_es, ancho_es):
    caja = {(x + dx, y + dy) for dx in range(-1, ancho_en + 2) for dy in range(0, 8)}
    sombra = {}
    for dx, dy in mask_en:
        for a, b in ((1, 0), (0, 1), (1, 1)):
            p = (x + dx + a, y + dy + b)
            if (dx + a, dy + b) not in mask_en:
                sombra[scr[p[1]][p[0]]] = sombra.get(scr[p[1]][p[0]], 0) + 1
    sc = max(sombra, key=sombra.get)
    fondo = {}
    for dy in range(7):
        for dx in range(ancho_en):
            v = scr[y + dy][x + dx]
            if v not in (c, sc): fondo[v] = fondo.get(v, 0) + 1
    fc = max(fondo, key=fondo.get)
    # borrar el inglés (trazo y su sombra)
    for dx, dy in mask_en:
        scr[y + dy][x + dx] = fc
        for a, b in ((1, 0), (0, 1), (1, 1)):
            if scr[y + dy + b][x + dx + a] == sc: scr[y + dy + b][x + dx + a] = fc
    x2 = x + (ancho_en - ancho_es) // 2
    trz = {(x2 + dx, y + dy) for dx, dy in mask_es}
    for a, b in trz:
        for da, db in ((1, 0), (0, 1), (1, 1)):
            p = (a + da, b + db)
            if p not in trz:
                assert scr[p[1]][p[0]] in (fc, sc), 'el castellano pisa el borde en %d,%d' % p
                scr[p[1]][p[0]] = sc
    for a, b in trz:
        assert scr[b][a] in (fc, sc), 'el castellano pisa el borde en %d,%d' % (a, b)
        scr[b][a] = c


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
    return (pos + len(blo) + 3) & ~3, sit


def _fuentes(d):
    T = _hoja(descomprimir(d, 0x137DDB8)[0])
    scr = _pantalla(T, struct.unpack('<640H', bytes(descomprimir(d, 0x137FE60)[0])))
    f = {'a': {}, 'e': {}}
    for x0, x1, y0, en, fu in MUESTRAS:
        L = _letras(scr, x0, x1, y0)
        assert len(L) == len(en), (en, len(L))
        for ch, g in zip(en, L):
            f[fu].setdefault(ch, g)
    f['e'].update(ESTRECHA_EXTRA)
    return f


def aplicar(d, pos):
    F = _fuentes(d)
    pal = []
    for en, es in PALABRAS:
        for fu in ('a', 'e'):
            if all(c in F[fu] for c in en):
                me, ae = _mascara([F[fu][c] for c in en])
                ma, aa = _mascara([F['a'][c] for c in es]) if all(c in F['a'] for c in es) else (None, 999)
                if aa > ae + 1:
                    ma, aa = _mascara([F['e'][c] for c in es])
                pal.append((en, es, me, ae, ma, aa))
    for hoja, mapas_dir in HOJAS.items():
        viejo = _hoja(descomprimir(d, hoja)[0])
        mapas = {a: list(struct.unpack('<%dH' % (len(descomprimir(d, a)[0]) // 2), bytes(descomprimir(d, a)[0])))
                 for a in mapas_dir}
        deseo, hechas = {}, []
        for a, M in mapas.items():
            scr = _pantalla(viejo, M)
            for espejo in (False, True):
                if espejo: scr = [f[::-1] for f in scr]
                for en, es, me, ae, ma, aa in pal:
                    for x, y, c in _buscar(scr, me, ae):
                        _repintar(scr, x, y, c, me, ae, ma, aa)
                        hechas.append('%X:%s%s@%d,%d' % (a, '~' if espejo else '', en, x, y))
                if espejo: scr = [f[::-1] for f in scr]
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
        tocadas, nuevas = 0, 0
        for t, conts in deseo.items():
            orig = tuple(map(tuple, viejo[t]))
            orden = sorted(conts, key=lambda c: (c != orig, -len(conts[c])))
            if orden[0] != orig:
                T[t] = [list(f) for f in orden[0]]; tocadas += 1
            for c in orden[1:]:
                n = len(T); T.append([list(f) for f in c]); nuevas += 1
                for a, k in conts[c]:
                    mapas[a][k] = (mapas[a][k] & ~0x3FF) | n
        assert len(T) <= 256, 'la hoja %X pasa de 256 teselas' % hoja
        pos, sit = _poner(d, pos, _bytes(T), hoja)
        print('Pokédex %X: %d palabras, %d teselas cambiadas, %d nuevas (%d punteros)'
              % (hoja, len(hechas), tocadas, nuevas, sit))
        print('  ' + ' '.join(hechas))
        if nuevas:
            for a, M in mapas.items():
                pos, sit = _poner(d, pos, struct.pack('<%dH' % len(M), *M), a)
    return pos
