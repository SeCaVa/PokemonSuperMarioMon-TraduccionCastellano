"""Siglas de estadísticas del panel del Tattledex (HP AT DE SA SD SP), capturas 13-nov.

Son un sprite de 64x64 sin comprimir (0x1412FF8, 64 piezas de 4bpp, mapeo 1D) junto a las barras, que empiezan
11 px a la derecha: solo caben dos letras. Castellano: PS AT DF AE DE VE (PS, ATAQUE, DEFENSA, AT. ESP., DEF. ESP.,
VELOCIDAD). Letras sacadas del propio sprite (trazo 0xE, sombra 0xF abajo y a la derecha); F = E sin el trazo de
abajo; V a mano con el mismo trazo de 4 px.
"""
HOJA = 0x1412FF8
EN = ['HP', 'AT', 'DE', 'SA', 'SD', 'SP']
ES = ['PS', 'AT', 'DF', 'AE', 'DE', 'VE']
TRAZO, SOMBRA, ALTO = 0xE, 0xF, 7


def _get(d, x, y):
    t = (y // 8) * 8 + x // 8
    b = d[HOJA + t * 32 + (y % 8) * 4 + (x % 8) // 2]
    return (b >> (4 * (x & 1))) & 15


def _set(d, x, y, v):
    t = (y // 8) * 8 + x // 8
    i = HOJA + t * 32 + (y % 8) * 4 + (x % 8) // 2
    d[i] = (d[i] & (0xF0 if x & 1 == 0 else 0x0F)) | (v << (4 * (x & 1)))


def _letra(d, x0, y0):
    return [[_get(d, x0 + x, y0 + y) == TRAZO for x in range(4)] for y in range(ALTO)]


def aplicar(d, pos):
    # comprobar que sigue el sprite inglés (fila de arriba de la H de HP)
    assert bytes(d[HOJA:HOJA + 8]) == bytes.fromhex('00000000fee0efee'), 'sprite de estadísticas movido'
    F = {}
    for i, en in enumerate(EN):
        for j, c in enumerate(en):
            F.setdefault(c, _letra(d, 5 * j, 1 + 10 * i))
    F['F'] = [f[:] for f in F['E']]
    F['F'][ALTO - 1] = [True, False, False, False]
    F['V'] = [[c == '#' for c in f] for f in ('#..#', '#..#', '#..#', '#..#', '#..#', '.##.', '.##.')]
    for i, es in enumerate(ES):
        y0 = 1 + 10 * i
        for y in range(y0 - 1, y0 + ALTO + 2):
            for x in range(0, 11):
                _set(d, x, y, 0)
        pts = {(5 * j + x, y0 + y) for j, c in enumerate(es) for y in range(ALTO) for x in range(4) if F[c][y][x]}
        for a, b in pts:
            for da, db in ((1, 0), (0, 1), (1, 1)):
                if (a + da, b + db) not in pts: _set(d, a + da, b + db, SOMBRA)
        for a, b in pts:
            _set(d, a, b, TRAZO)
    print('Tattledex: siglas de estadísticas', ' '.join(ES))
    return pos
