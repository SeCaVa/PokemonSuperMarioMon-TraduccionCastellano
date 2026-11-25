"""Rótulos dibujados en hojas de gráficos (4 bpp) que el hack redibujó con otros colores pero en el mismo sitio que la
vanilla: se copian los píxeles de la vanilla ES en ese rectángulo traduciendo cada color con la correspondencia
vanilla EN → hack del mismo rectángulo (color del hack más frecuente en los píxeles donde la EN tiene ese color)."""
from collections import Counter, defaultdict

def pix(g, ancho_t, x, y):
    t = (y // 8) * ancho_t + x // 8
    b = g[t * 32 + (y % 8) * 4 + (x % 8) // 2]
    return (b >> 4) if x & 1 else b & 15

def poner(g, ancho_t, x, y, v):
    t = (y // 8) * ancho_t + x // 8; o = t * 32 + (y % 8) * 4 + (x % 8) // 2
    g[o] = (g[o] & 0x0F) | (v << 4) if x & 1 else (g[o] & 0xF0) | v

def copiar(hack, ven, ves, ancho_t, rect, origen=None):
    """rect = (col, fila, ancho, alto) en piezas del hack; origen = (col, fila) en la vanilla (por defecto el mismo)"""
    c0, f0, w, h = rect; oc, of = origen or (c0, f0)
    pares = defaultdict(Counter)
    for y in range(h * 8):
        for x in range(w * 8):
            pares[pix(ven, ancho_t, oc * 8 + x, of * 8 + y)][pix(hack, ancho_t, c0 * 8 + x, f0 * 8 + y)] += 1
    mapa = {e: c.most_common(1)[0][0] for e, c in pares.items()}
    fondo = Counter(pix(hack, ancho_t, c0 * 8 + x, f0 * 8 + y) for y in range(h * 8) for x in range(w * 8)).most_common(1)[0][0]
    for y in range(h * 8):
        for x in range(w * 8):
            v = pix(ves, ancho_t, oc * 8 + x, of * 8 + y)
            poner(hack, ancho_t, c0 * 8 + x, f0 * 8 + y, mapa.get(v, fondo))
    return mapa


def tira(g, ancho_t, c0, f0, w):
    """columnas (lista de 8 valores) de la tira de w piezas desde (c0, f0)"""
    return [[pix(g, ancho_t, c0 * 8 + x, f0 * 8 + y) for y in range(8)] for x in range(w * 8)]


def pegar(hack, ancho_t, destino, columnas, mapa, fondo_v, tinta):
    """destino: lista de piezas (col, fila) que forman la tira en pantalla; columnas: máscara de la ES (valores de la
    vanilla); mapa: color vanilla → color hack (tinta y sombra); fondo_v: color de fondo de la vanilla; tinta: colores
    del hack que son letra (se quitan y se rellena con el fondo de la columna más cercana)."""
    ancho = len(destino) * 8
    # fondo del hack por columna: el valor que no es letra en cada fila
    def en(x, y):
        c, f = destino[x // 8]; return c * 8 + x % 8, f * 8 + y
    fondo = []
    for x in range(ancho):
        col = []
        for y in range(8):
            v = pix(hack, ancho_t, *en(x, y)); col.append(None if v in tinta else v)
        fondo.append(col)
    for y in range(8):
        for x in range(ancho):
            if fondo[x][y] is None:
                for d in range(1, ancho):
                    for xx in (x - d, x + d):
                        if 0 <= xx < ancho and fondo[xx][y] is not None:
                            fondo[x][y] = fondo[xx][y]; break
                    if fondo[x][y] is not None: break
    for x in range(ancho):
        for y in range(8):
            v = columnas[x][y] if x < len(columnas) else fondo_v
            poner(hack, ancho_t, *en(x, y), mapa[v] if v != fondo_v and v in mapa else (fondo[x][y] if fondo[x][y] is not None else 0))


def quitar_huecos(columnas, fondo_v, ancho):
    """quita columnas de fondo puro (entre letras) empezando por el final hasta que quepa en «ancho»"""
    cols = list(columnas)
    while len(cols) > ancho and cols and all(v == fondo_v for v in cols[-1]):
        cols.pop()
    i = len(cols) - 2
    while len(cols) > ancho and i > 0:
        if all(v == fondo_v for v in cols[i]) and not all(v == fondo_v for v in cols[i - 1]):
            cols.pop(i)
        i -= 1
    return cols


def _tile(g, t):
    return bytes(g[t * 32:(t + 1) * 32])


def reescribir(hack, ven, ves, mapas, etiquetas, ancho_t=32, fondo_v=7, texto_v=(2, 6)):
    """Rótulos de una hoja con sus mapas (listas de u16 que se modifican). etiquetas: [(col, fila, ancho) del rótulo
    en la vanilla, pieza inicial del rótulo en el hack]. Las piezas del rótulo se sacan de los mapas (la tira que
    sigue a la pieza inicial hasta la primera de relleno, que se repite en la fila); si el castellano no cabe, se
    usan piezas libres de la hoja (de un solo color y sin usar en los mapas) y se ponen en lugar del relleno."""
    usadas = set(e & 0x3FF for m in mapas for e in m)
    veces = Counter(e & 0x3FF for m in mapas for e in m)
    inicios = Counter(e & 0x3FF for m in mapas for e in m)
    libres = [t for t in range(len(hack) // 32 - 1, -1, -1) if t not in usadas and len(set(_tile(hack, t))) == 1]
    informe = []
    for etiqueta in etiquetas:
        (vc, vf, vw), ini = etiqueta[:2]
        explicitas = etiqueta[2] if len(etiqueta) > 2 else None
        # tira del rótulo en los mapas: piezas consecutivas desde «ini» (o la lista dada si está partido)
        tiras = []
        for m in mapas:
            for i, e in enumerate(m):
                if e & 0x3FF != ini: continue
                fin_fila = i - i % 32 + 32
                if explicitas:
                    if [x & 0x3FF for x in m[i:i + len(explicitas)]] != explicitas: continue
                    j = i + len(explicitas)
                else:
                    j = i
                    # sin pasar a una pieza de relleno (sale en los mapas más veces que el propio rótulo)
                    while j < fin_fila and m[j] & 0x3FF == ini + (j - i) and veces[m[j] & 0x3FF] <= veces[ini]: j += 1
                tiras.append((m, i, j, fin_fila))
        if not tiras:
            informe.append('pieza %d: no está en los mapas' % ini); continue
        m0, i0, j0, _ = max(tiras, key=lambda t: t[2] - t[1])      # la tira más larga manda
        piezas = [m0[k] & 0x3FF for k in range(i0, j0)]
        # máscara española recortada
        cols = tira(ves, ancho_t, vc, vf, vw)
        while cols and not any(v in texto_v for v in cols[-1]): cols.pop()
        cols = [[v if v in texto_v else fondo_v for v in c] for c in cols] + [[fondo_v] * 8]
        hacen = (len(cols) + 7) // 8
        hueco = max(0, min(hacen, len(piezas) + 4) - len(piezas))   # como mucho 4 piezas más
        hueco = min(hueco, min(f - i for _, i, _, f in tiras) - len(piezas))
        nuevas = [libres.pop(0) for _ in range(hueco)]
        for k, t in enumerate(nuevas):          # fondo: el de la pieza de relleno a la que sustituye
            hack[t * 32:(t + 1) * 32] = _tile(hack, m0[j0 + k] & 0x3FF)
        destino = [(t % ancho_t, t // ancho_t) for t in piezas + nuevas]
        # colores: inglés de la vanilla frente al hack en las piezas del rótulo
        en = tira(ven, ancho_t, vc, vf, vw)
        pares = defaultdict(Counter)
        for x in range(min(len(en), len(destino) * 8)):
            c, f = destino[x // 8]
            for y in range(8):
                pares[en[x][y]][pix(hack, ancho_t, c * 8 + x % 8, f * 8 + y)] += 1
        mapa = {e: c.most_common(1)[0][0] for e, c in pares.items() if e in texto_v}
        pegar(hack, ancho_t, destino[:len(piezas)] + destino[len(piezas):], cols[:len(destino) * 8], mapa, fondo_v,
              tuple(set(mapa.values())))
        for m, i, j, fin in tiras:
            resto = piezas[j - i:] + nuevas          # lo que le falta a esta tira respecto a la más larga
            for k, t in enumerate(resto):
                if j + k < fin:
                    m[j + k] = (m[j + k] & 0xFC00) | t
        informe.append('pieza %d: %d piezas + %d nuevas, %d mapas, %d px' % (ini, len(piezas), len(nuevas), len(tiras), len(cols)))
    return informe


def centrar(hack, mapas, ini, n, ciclo, centro, ancho_t=32, mascara=None, izquierda=None):
    """Mueve un rótulo de n piezas (desde «ini») a otra x de su fila sin romper el fondo de la barra (SeCaVa 25-nov:
    «EXP.» centrado en la ficha). ciclo: piezas de relleno que se repiten en la fila (la barra ondulada); la letra es
    lo que difiere entre las piezas del rótulo y el relleno de su misma columna. Se pinta en copias del relleno
    (piezas libres de la hoja) centrada en «centro» (px de pantalla) y las columnas viejas vuelven a ser relleno.
    mascara: columnas de 8 valores (2 = letra, 6 = sombra, como la vanilla) que se pintan EN LUGAR de las letras del
    rótulo, con sus colores (SeCaVa 25-nov: «EXPERIENCIA» entero, que en la barra sí cabe)."""
    usadas = set(e & 0x3FF for m in mapas for e in m)
    libres = [t for t in range(len(hack) // 32 - 1, -1, -1) if t not in usadas and len(set(_tile(hack, t))) == 1]
    informe = []
    for m in mapas:
        for i, e in enumerate(m):
            if e & 0x3FF != ini or [x & 0x3FF for x in m[i:i + n]] != list(range(ini, ini + n)):
                continue
            fila, c0 = i - i % 32, i % 32
            # relleno que toca en cada columna de la fila (el ciclo sigue al que hay justo antes del rótulo)
            k0 = ciclo.index(m[i - 1] & 0x3FF)
            relleno = lambda c: ciclo[(k0 + c - (c0 - 1)) % len(ciclo)]
            # letra: píxeles distintos del relleno de su columna
            letra = {}
            for j in range(n):
                t, r = ini + j, relleno(c0 + j)
                for y in range(8):
                    for x in range(8):
                        v = pix(hack, ancho_t, (t % ancho_t) * 8 + x, (t // ancho_t) * 8 + y)
                        if v != pix(hack, ancho_t, (r % ancho_t) * 8 + x, (r // ancho_t) * 8 + y):
                            letra[(j * 8 + x, y)] = v
            if mascara:
                x_e = min(x for x, _ in letra)
                ys = sorted(y for x, y in letra if x == x_e)
                tinta, sombra = letra[(x_e, ys[0])], letra[(x_e, ys[-1])]
                letra = {(x, y): (tinta if v == 2 else sombra) for x, col in enumerate(mascara)
                         for y, v in enumerate(col) if v in (2, 6)}
            xs = [x for x, _ in letra]
            # izquierda: x de pantalla donde empieza la letra (alineado con otro rótulo; SeCaVa 25-nov: como CARACTER)
            x0 = (izquierda - min(xs) if izquierda is not None else centro - (min(xs) + max(xs) + 1) // 2) - c0 * 8
            nuevas = {}
            for (x, y), v in letra.items():
                X = c0 * 8 + x + x0; c = X // 8
                if c not in nuevas:
                    t = libres.pop(0); r = relleno(c)
                    hack[t * 32:(t + 1) * 32] = _tile(hack, r); nuevas[c] = t
                t = nuevas[c]
                poner(hack, ancho_t, (t % ancho_t) * 8 + X % 8, (t // ancho_t) * 8 + y, v)
            for j in range(n):
                m[fila + c0 + j] = (m[fila + c0 + j] & 0xFC00) | relleno(c0 + j)
            for c, t in nuevas.items():
                m[fila + c] = (m[fila + c] & 0xFC00) | t
            informe.append('rótulo %d movido %+d px (%s), %d piezas nuevas' % (ini, x0, 'x %d' % izquierda if izquierda is not None else 'centro %d' % centro, len(nuevas)))
    return informe
