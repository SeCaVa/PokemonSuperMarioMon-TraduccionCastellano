"""Barra de pestañas de la ficha de la Pokédex del hack (INFO AREA STATS EVO CRY SIZE), capturas 13-nov.

Tres hojas (ficha/estadísticas, evolución/formas, grito/tamaño), cada una con dos mapas; en cada mapa la pestaña
activa va con otros colores (relleno 1, borde F) y las demás con relleno 6 y borde 9 sobre fondo 7. Las letras son
bloques de 6 px con borde de 1 px alrededor (dilatación 8-vecina del relleno).
Textos: vanilla Esmeralda ES (ÁREA, GRIT., TAM.); INFO se queda; STATS → CARAC. (características, como en los
juegos en castellano); EVO se queda. Las letras salen de la propia barra; G, M, el punto y la tilde, a mano en el
mismo estilo. Cada palabra se centra donde estaba la inglesa. Las teselas que tendrían que mostrar dos cosas usan
huecos libres de la hoja (sin pasar de su tamaño: no se carga más VRAM).
"""
import struct
from lz77 import descomprimir, comprimir

HOJAS = {0x137CE10: (0x137F1C0, 0x137F364), 0x137D534: (0x137F6C0, 0x137F820), 0x137D8B4: (0x137F98C, 0x137FB14)}
# (inglés, castellano, columna central de la palabra inglesa)
PALABRAS = [('INFO', 'INFO', None), ('AREA', 'ÁREA', None), ('STATS', 'CARAC.', None),
            ('EVO', 'EVO', None), ('CRY', 'GRIT.', None), ('SIZE', 'TAM.', None)]
# pestaña ÁREA activa (pantalla del mapa de la zona): sin mapa propio, piezas puestas por código (volcado de VRAM
# 13-nov): mapa base y {posición del mapa: pieza}
CODIGO = {0x137CE10: (0x137F1C0, dict(zip([2, 3, 4, 5, 7, 8, 9, 10, 34, 35, 36, 37, 39, 40, 41, 42],
                                          [0x71, 0x72, 0x73, 0x74, 0x75, 0x76, 0x77, 0x78,
                                           0x79, 0x7A, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F, 0x80])))}
DEPURAR = False
# CARAC. es más ancha que STATS: centrada pisaba la pieza 0x24 (hueco tras STATS), que se repite entre INFO y AREA
DESPLAZA = {'CARAC.': -2}
FONDO, NORMAL, ACTIVA = 7, (6, 9), (1, 15)
X0, X1, Y0, Y1 = 18, 223, 0, 13          # zona de la barra que se repinta (el resto: flechas y borde)


def _m(*f):
    return [[c == '#' for c in x] for x in f]


A_MANO = {
    'G': _m('.####.', '######', '##....', '##.###', '##.###', '##..##', '######', '.####.'),
    'M': _m('##...##', '###.###', '#######', '##.#.##', '##...##', '##...##', '##...##', '##...##'),
    '.': _m('..', '..', '..', '..', '..', '..', '##', '##'),
}


def _pantalla(T, M):
    scr = [[0] * 256 for _ in range(16)]
    for k, v in enumerate(M[:64]):
        t, hf, vf = v & 0x3FF, v >> 10 & 1, v >> 11 & 1
        cx, cy = (k % 32) * 8, (k // 32) * 8
        for y in range(8):
            for x in range(8):
                scr[cy + y][cx + x] = T[t][7 - y if vf else y][7 - x if hf else x]
    return scr


def _hoja(g):
    return [[[(g[t * 32 + (y * 8 + x) // 2] >> (4 * (x & 1))) & 15 for x in range(8)] for y in range(8)]
            for t in range(len(g) // 32)]


def _bytes(T):
    return bytes(T[t][y][x] | T[t][y][x + 1] << 4 for t in range(len(T)) for y in range(8) for x in range(0, 8, 2))


def _grupos(scr, rellenos):
    """palabras de la barra: [(x0, x1, activa)] por columnas con relleno, separadas por ≥ 3 columnas sin él"""
    cols = [any(scr[y][x] in rellenos for y in range(Y0, Y1)) for x in range(256)]
    out, cur, hueco = [], None, 0
    for x in range(X0, X1 + 1):
        if cols[x]:
            if cur is None: cur = [x, x]
            cur[1] = x; hueco = 0
        elif cur is not None:
            hueco += 1
            if hueco >= 3:
                out.append(tuple(cur)); cur = None
    if cur: out.append(tuple(cur))
    return [(a, b, any(scr[y][x] == ACTIVA[0] for y in range(Y0, Y1) for x in range(a, b + 1))) for a, b in out]


def _letras(scr, a, b, relleno):
    cols = [any(scr[y][x] == relleno for y in range(Y0, Y1)) for x in range(a, b + 1)]
    out, cur = [], None
    for i, c in enumerate(cols + [False]):
        if c and cur is None: cur = i
        if not c and cur is not None:
            out.append([[scr[y][a + x] == relleno for x in range(cur, i)] for y in range(3, 11 + 1)]); cur = None
    return out


def _fuente(d):
    F = {}
    for hoja, mapas in HOJAS.items():
        T = _hoja(descomprimir(d, hoja)[0])
        for a in mapas:
            scr = _pantalla(T, struct.unpack('<%dH' % (len(descomprimir(d, a)[0]) // 2), bytes(descomprimir(d, a)[0])))
            gr = _grupos(scr, (NORMAL[0], ACTIVA[0]))
            assert len(gr) == len(PALABRAS), (hex(hoja), gr)
            for (x0, x1, act), (en, _, _) in zip(gr, PALABRAS):
                if act: continue
                L = _letras(scr, x0, x1, NORMAL[0])
                assert len(L) == len(en), (en, len(L))
                for c, g in zip(en, L):
                    F.setdefault(c, g)
    for c, g in A_MANO.items():
        F[c] = g + [[False] * len(g[0])] * (9 - len(g))
    a = F['A']
    F['Á'] = a        # la tilde se pinta aparte (encima)
    return F


def _pintar(scr, x0, x1, texto, act, F):
    rel, bor = ACTIVA if act else NORMAL
    ancho = sum(len(F[c][0]) for c in texto) + len(texto) - 1
    x = (x0 + x1 + 1 - ancho) // 2 + DESPLAZA.get(texto, 0)
    trazo = set()
    for c in texto:
        g = F[c]
        for yy, f in enumerate(g):
            for xx, v in enumerate(f):
                if v: trazo.add((x + xx, 3 + yy))
        if c == 'Á':
            trazo |= {(x + 3, 1), (x + 4, 1)}
        x += len(g[0]) + 1
    for px, py in trazo:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                q = (px + dx, py + dy)
                if q not in trazo:
                    assert X0 <= q[0] <= X1 and 0 <= q[1] < 13, ('la palabra se sale de la barra', texto, q)
                    scr[q[1]][q[0]] = bor
    for px, py in trazo:
        scr[py][px] = rel


def aplicar(d, pos):
    F = _fuente(d)
    for hoja, mapas_dir in HOJAS.items():
        viejo = _hoja(descomprimir(d, hoja)[0])
        mapas = {a: list(struct.unpack('<%dH' % (len(descomprimir(d, a)[0]) // 2), bytes(descomprimir(d, a)[0])))
                 for a in mapas_dir}
        # ÁREA activa: no tiene mapa; el código pone las piezas 0x71-0x80 en las columnas 2-10 (la 6 es la normal) del
        # mapa de la ficha. Se monta un mapa virtual igual para pintarla y esas piezas no se mueven de sitio
        if hoja in CODIGO:
            base, piezas = CODIGO[hoja]
            V = list(mapas[base])
            for k, t in piezas.items():
                V[k] = (V[k] & ~0x3FF) | t
            mapas['codigo'] = V
            # la hoja no tiene huecos libres aparte de esas piezas: se juntan piezas repetidas (también volteadas)
            # de los dos mapas de la hoja (no las del código), y quedan libres sus índices
            fuera = set(piezas.values())
            vistas = {}
            for a in mapas_dir:
                M = mapas[a]
                for k in range(len(M)):
                    t = M[k] & 0x3FF
                    if t in fuera or t >= len(viejo):
                        continue
                    for hf in (0, 1):
                        for vf in (0, 1):
                            cc = tuple(tuple(viejo[t][7 - y if vf else y][7 - x if hf else x] for x in range(8))
                                       for y in range(8))
                            if cc in vistas and vistas[cc] != t:
                                u = vistas[cc]
                                for b in mapas_dir:
                                    mapas[b] = [((w & ~0x3FF) | u) ^ (hf << 10) ^ (vf << 11) if w & 0x3FF == t
                                                else w for w in mapas[b]]
                                break
                        else:
                            continue
                        break
                    else:
                        vistas.setdefault(tuple(map(tuple, viejo[t])), t)
            mapas['codigo'] = [V[k] if k in piezas else mapas[base][k] for k in range(len(V))]
        usadas = {v & 0x3FF for M in mapas.values() for v in M}
        libres = [t for t in range(len(viejo)) if t not in usadas]
        deseo = {}
        for a, M in mapas.items():
            scr = _pantalla(viejo, M)
            gr = _grupos(scr, (NORMAL[0], ACTIVA[0]))
            for y in range(Y0, Y1):
                for x in range(X0, X1 + 1):
                    if scr[y][x] in (NORMAL + ACTIVA): scr[y][x] = FONDO
            for (x0, x1, act), (_, es, _) in zip(gr, PALABRAS):
                _pintar(scr, x0, x1, es, act, F)
            for k in range(64):
                t, hf, vf = M[k] & 0x3FF, M[k] >> 10 & 1, M[k] >> 11 & 1
                cx, cy = k % 32 * 8, k // 32 * 8
                c = [[0] * 8 for _ in range(8)]
                for y in range(8):
                    for x in range(8):
                        c[7 - y if vf else y][7 - x if hf else x] = scr[cy + y][cx + x]
                if a == 'codigo' and k not in CODIGO[hoja][1]:
                    continue            # fuera de las piezas del código se ve el mapa normal
                deseo.setdefault(t, {}).setdefault(tuple(map(tuple, c)), []).append((a, k))
        T = [[f[:] for f in t] for t in viejo]
        nuevas = reusadas = 0
        resto = []
        for t, conts in deseo.items():
            # lo que pide el mapa virtual (piezas fijas del código) se queda en su índice
            orden = sorted(conts, key=lambda c: (not any(a == 'codigo' for a, _ in conts[c]), -len(conts[c])))
            assert sum(any(a == 'codigo' for a, _ in conts[c]) for c in conts) <= 1, 'pieza fija %X con dos dibujos' % t
            T[t] = [list(f) for f in orden[0]]
            resto += [(c, conts[c]) for c in orden[1:]]
            if len(orden) > 1 and DEPURAR: print('conflicto %X' % t, [(hex(a) if a != 'codigo' else a, k) for c in orden for a, k in conts[c][:3]])
        # las que sobran: primero una pieza que ya tenga ese dibujo (también volteada); si no, un hueco libre
        fijas = {}
        for j in deseo:
            fijas.setdefault(tuple(map(tuple, T[j])), j)
        for c, quien in resto:
            hecho = None
            for hf in (0, 1):
                for vf in (0, 1):
                    cc = tuple(tuple(c[7 - y if vf else y][7 - x if hf else x] for x in range(8)) for y in range(8))
                    if cc in fijas and hecho is None:
                        hecho = (fijas[cc], hf, vf)
            if hecho:
                n, hf, vf = hecho; reusadas += 1
            else:
                assert libres, 'hoja %X sin teselas libres (faltan %d)' % (hoja, sum(1 for c2, _ in resto) - nuevas - reusadas)
                n, hf, vf = libres.pop(0), 0, 0; T[n] = [list(f) for f in c]; nuevas += 1
                fijas[c] = n
            for a, k in quien:
                if a == 'codigo':
                    continue
                mapas[a][k] = ((mapas[a][k] & ~0x3FF) | n) ^ (hf << 10) ^ (vf << 11)
        nuevas += reusadas
        pos = _poner(d, pos, _bytes(T), hoja)
        if nuevas:
            for a, M in mapas.items():
                if a != 'codigo':
                    pos = _poner(d, pos, struct.pack('<%dH' % len(M), *M), a)
        print('pestañas de la Pokédex %X: %d piezas recolocadas (%d reusadas)' % (hoja, nuevas, reusadas))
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
