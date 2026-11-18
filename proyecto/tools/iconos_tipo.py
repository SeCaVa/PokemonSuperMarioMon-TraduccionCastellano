"""Iconos de tipo del resumen (captura y savestate de SeCaVa 18-nov: «GRS», «FAI» en la ficha de CAPTURA). Hoja LZ77
propia del hack en 0x1333F3C: 24 iconos de 32x16 (8 teselas en orden 4x2): 19 tipos con rótulo de 3 letras + dibujo
(NML FHT FLY PSN GRD RCK BUG GHO STL ??? FIR WTR GRS ELC PSY ICE DGN DRK FAI) y 5 de concurso (COOL BEAUTY CUTE
SMART TOUGH). Letras de los tipos: 3x6 con tinta 0xF y sombra abajo/derecha (color propio de cada icono), en x=4, 8,
12, filas 5-10. Letras 3x6 del mismo trazo (tabla T6). Abreviaturas como en Hyper Emerald (NOR LUC VOL…).
Concursos: oficiales de la Esmeralda ES (CARISMA BELLEZA DULZURA INGENIO DUREZA) con letra 3x7 y sombra 0xE.
"""
import struct
from lz77 import descomprimir, comprimir

HOJA = 0x1333F3C
TIPOS = {0: ('NML', 'NOR'), 1: ('FHT', 'LUC'), 2: ('FLY', 'VOL'), 3: ('PSN', 'VEN'), 4: ('GRD', 'TIE'),
         5: ('RCK', 'ROC'), 6: ('BUG', 'BIC'), 7: ('GHO', 'FAN'), 8: ('STL', 'ACE'), 10: ('FIR', 'FUE'),
         11: ('WTR', 'AGU'), 12: ('GRS', 'PLA'), 13: ('ELC', 'ELE'), 14: ('PSY', 'PSI'), 15: ('ICE', 'HIE'),
         16: ('DGN', 'DRA'), 17: ('DRK', 'SIN'), 18: ('FAI', 'HAD')}
CONCURSO = {19: 'CARISMA', 20: 'BELLEZA', 21: 'DULZURA', 22: 'INGENIO', 23: 'DUREZA'}
T7 = {
    'A': ['.f.', 'f.f', 'f.f', 'fff', 'f.f', 'f.f', 'f.f'], 'B': ['ff.', 'f.f', 'f.f', 'ff.', 'f.f', 'f.f', 'ff.'],
    'C': ['.ff', 'f..', 'f..', 'f..', 'f..', 'f..', '.ff'], 'D': ['ff.', 'f.f', 'f.f', 'f.f', 'f.f', 'f.f', 'ff.'],
    'E': ['fff', 'f..', 'f..', 'ff.', 'f..', 'f..', 'fff'], 'G': ['.ff', 'f..', 'f..', 'f.f', 'f.f', 'f.f', '.ff'],
    'I': ['fff', '.f.', '.f.', '.f.', '.f.', '.f.', 'fff'], 'L': ['f..', 'f..', 'f..', 'f..', 'f..', 'f..', 'fff'],
    'M': ['f.f', 'fff', 'fff', 'f.f', 'f.f', 'f.f', 'f.f'], 'N': ['f.f', 'fff', 'fff', 'fff', 'f.f', 'f.f', 'f.f'],
    'O': ['.f.', 'f.f', 'f.f', 'f.f', 'f.f', 'f.f', '.f.'], 'R': ['ff.', 'f.f', 'f.f', 'ff.', 'f.f', 'f.f', 'f.f'],
    'S': ['.ff', 'f..', 'f..', '.f.', '..f', '..f', 'ff.'], 'U': ['f.f', 'f.f', 'f.f', 'f.f', 'f.f', 'f.f', '.f.'],
    'Z': ['fff', '..f', '..f', '.f.', 'f..', 'f..', 'fff'],
}
# letra de los tipos: 3x6 como la del hack (F, I, R de «FIR»; la N del hack es de 4 y no cabe)
T6 = {
    'A': ['.f.', 'f.f', 'f.f', 'fff', 'f.f', 'f.f'], 'B': ['ff.', 'f.f', 'ff.', 'f.f', 'f.f', 'ff.'],
    'C': ['.ff', 'f..', 'f..', 'f..', 'f..', '.ff'], 'D': ['ff.', 'f.f', 'f.f', 'f.f', 'f.f', 'ff.'],
    'E': ['fff', 'f..', 'ff.', 'f..', 'f..', 'fff'], 'F': ['fff', 'f..', 'ff.', 'f..', 'f..', 'f..'],
    'G': ['.ff', 'f..', 'f..', 'f.f', 'f.f', '.ff'], 'H': ['f.f', 'f.f', 'fff', 'f.f', 'f.f', 'f.f'],
    'I': ['fff', '.f.', '.f.', '.f.', '.f.', 'fff'], 'L': ['f..', 'f..', 'f..', 'f..', 'f..', 'fff'],
    'N': ['f.f', 'fff', 'fff', 'f.f', 'f.f', 'f.f'], 'O': ['.f.', 'f.f', 'f.f', 'f.f', 'f.f', '.f.'],
    'P': ['ff.', 'f.f', 'f.f', 'ff.', 'f..', 'f..'], 'R': ['ff.', 'f.f', 'f.f', 'ff.', 'f.f', 'f.f'],
    'S': ['.ff', 'f..', '.f.', '..f', '..f', 'ff.'], 'T': ['fff', '.f.', '.f.', '.f.', '.f.', '.f.'],
    'U': ['f.f', 'f.f', 'f.f', 'f.f', 'f.f', '.f.'], 'V': ['f.f', 'f.f', 'f.f', 'f.f', '.f.', '.f.'],
}


def leer(h, k):
    p = [[0] * 32 for _ in range(16)]
    for t in range(8):
        for y in range(8):
            for x in range(8):
                p[(t // 4) * 8 + y][(t % 4) * 8 + x] = (h[k * 256 + t * 32 + y * 4 + x // 2] >> (4 * (x & 1))) & 15
    return p


def escribir(h, k, p):
    for t in range(8):
        for y in range(8):
            for x in range(0, 8, 2):
                h[k * 256 + t * 32 + y * 4 + x // 2] = p[(t // 4) * 8 + y][(t % 4) * 8 + x] | \
                    p[(t // 4) * 8 + y][(t % 4) * 8 + x + 1] << 4


def _pinta(p, x0, y0, glifos, tinta, sombra, fondo):
    for i, g in enumerate(glifos):
        for dy, fila in enumerate(g):
            for dx, c in enumerate(fila):
                if c == 'f':
                    for sx, sy in ((1, 0), (0, 1), (1, 1)):
                        if p[y0 + dy + sy][x0 + i * 4 + dx + sx] == fondo:
                            p[y0 + dy + sy][x0 + i * 4 + dx + sx] = sombra
        for dy, fila in enumerate(g):
            for dx, c in enumerate(fila):
                if c == 'f':
                    p[y0 + dy][x0 + i * 4 + dx] = tinta


def aplicar(d, pos):
    h = bytearray(descomprimir(d, HOJA)[0])
    assert len(h) == 24 * 256, 'hoja de tipos movida'
    F = T6
    for k, (en, es) in TIPOS.items():
        p = leer(h, k)
        fondo = p[4][5]
        cuenta = {}
        for y in range(4, 12):
            for x in range(3, 16):
                if p[y][x] not in (fondo, 0xF):
                    cuenta[p[y][x]] = cuenta.get(p[y][x], 0) + 1
        sombra = max(cuenta, key=cuenta.get)
        for y in range(4, 12):
            for x in range(3, 16):
                if p[y][x] in (0xF, sombra):
                    p[y][x] = fondo
        _pinta(p, 4, 5, [F[c] for c in es], 0xF, sombra, fondo)
        escribir(h, k, p)
    for k, es in CONCURSO.items():
        p = leer(h, k)
        fondo = p[3][3]
        for y in range(3, 13):
            for x in range(2, 30):
                if p[y][x] in (0xF, 0xE):
                    p[y][x] = fondo
        ancho = 4 * len(es)
        assert ancho <= 28, es
        _pinta(p, 2 + (28 - ancho) // 2, 4, [T7[c] for c in es], 0xF, 0xE, fondo)
        escribir(h, k, p)
    blo = comprimir(bytes(h))
    assert d[pos:pos + len(blo)] == b'\xff' * len(blo), 'espacio libre ocupado'
    d[pos:pos + len(blo)] = blo
    viejo, nuevo = struct.pack('<I', 0x08000000 + HOJA), struct.pack('<I', 0x08000000 + pos)
    sit, i = 0, 0
    while (i := d.find(viejo, i)) != -1:
        if i % 4 == 0:
            d[i:i + 4] = nuevo; sit += 1
        i += 1
    assert sit, 'hoja de tipos sin punteros'
    print('iconos de tipo: %s + concursos → %X (%d punteros)' % (' '.join(e for _, e in TIPOS.values()), pos, sit))
    return (pos + len(blo) + 3) & ~3
