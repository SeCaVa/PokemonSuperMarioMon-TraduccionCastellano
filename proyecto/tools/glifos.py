G = 0x40
def leer(d, base, c):
    """→ matriz 16x16 de valores 0-3 (x de izquierda a derecha)"""
    g = d[base + c * G: base + (c + 1) * G]; m = [[0] * 16 for _ in range(16)]
    for ty in range(2):
        for tx in range(2):
            t = g[(ty * 2 + tx) * 16:(ty * 2 + tx) * 16 + 16]
            for y in range(8):
                v = t[y * 2] | t[y * 2 + 1] << 8
                for x in range(8):
                    m[ty * 8 + y][tx * 8 + x] = (v >> (x * 2)) & 3
    return m
def escribir(m):
    out = bytearray(G)
    for ty in range(2):
        for tx in range(2):
            for y in range(8):
                v = 0
                for x in range(8): v |= m[ty * 8 + y][tx * 8 + x] << (x * 2)
                o = (ty * 2 + tx) * 16 + y * 2; out[o] = v & 255; out[o + 1] = v >> 8
    return bytes(out)
def ver(m, fondo):
    return '\n'.join(''.join('.' if v == fondo else '#o@x'[v] for v in fila) for fila in m)
def a_pantalla(m):
    return [[m[y][(x // 8) * 8 + 7 - x % 8] for x in range(16)] for y in range(16)]
def a_memoria(p):
    return [[p[y][(i // 8) * 8 + 7 - i % 8] for i in range(16)] for y in range(16)]
def componer(d, base, cs, huecos, plantilla):
    """glifo nuevo a partir de otros glifos de la misma fuente puestos en fila (pantalla); fondo como «plantilla»"""
    pl = a_pantalla(leer(d, base, plantilla))
    fondo = max(v for fila in pl for v in fila)
    filas = [y for y in range(16) if any(pl[y])]
    out = [[0] * 16 for _ in range(16)]
    x0 = 0; anchos = d[base + 0x8000: base + 0x8000 + 0x200]
    for c, h in zip(cs, huecos):
        g = a_pantalla(leer(d, base, c))
        for y in range(16):
            for x in range(16):
                if g[y][x] in (1, 2) and x0 + x < 16:
                    if g[y][x] == 1 or out[y][x0 + x] != 1: out[y][x0 + x] = g[y][x]
        x0 += anchos[c] - 1 + h
    ancho = x0 + 1
    for y in filas:
        for x in range(ancho):
            if out[y][x] == 0: out[y][x] = fondo
    return escribir(a_memoria(out)), ancho, out
