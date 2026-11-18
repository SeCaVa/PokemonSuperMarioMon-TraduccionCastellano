"""Estados en las cajas de combate (captura de SeCaVa 18-nov: «BRN» en inglés). Gráfico propio del hack SIN comprimir
(0xFFEE18, 6 píldoras de 3 piezas = 24x8: PSN PAR SLP FRZ BRN FSB), localizado volcando la VRAM de objetos en un
combate con el BOB-OMB quemado. Siglas oficiales de la Esmeralda ES: ENV PAR DOR CON QUE. Letras de 4x6 del propio
gráfico (tinta 5 sobre C); las que no están (E V D O C U Q) a mano con el mismo trazo. FSB (congelación) no se usa en
el juego (expansion sin B_USE_FROSTBITE): se queda.
"""
HOJA = 0xFFEE18
EN = ['PSN', 'PAR', 'SLP', 'FRZ', 'BRN', 'FSB']
ES = ['ENV', 'PAR', 'DOR', 'CON', 'QUE', 'FSB']
TINTA, FONDO = 0x5, 0xC
X0, Y0, ALTO = 3, 1, 6


def _m(*f):
    return [[c == '#' for c in x] for x in f]


A_MANO = {
    'E': _m('####', '#...', '#...', '###.', '#...', '####'),
    'V': _m('#..#', '#..#', '#..#', '#..#', '.##.', '.##.'),
    'D': _m('###.', '#..#', '#..#', '#..#', '#..#', '###.'),
    'O': _m('.##.', '#..#', '#..#', '#..#', '#..#', '.##.'),
    'C': _m('.##.', '#..#', '#...', '#...', '#..#', '.##.'),
    'U': _m('#..#', '#..#', '#..#', '#..#', '#..#', '.##.'),
    'Q': _m('.##.', '#..#', '#..#', '#..#', '#.#.', '.#.#'),
}


def _px(d, t, x, y):
    return (d[HOJA + t * 32 + y * 4 + x // 2] >> (4 * (x & 1))) & 15


def _pon(d, t, x, y, v):
    i = HOJA + t * 32 + y * 4 + x // 2
    d[i] = (d[i] & (0xF0 if x & 1 == 0 else 0x0F)) | (v << (4 * (x & 1)))


def aplicar(d, pos):
    g = lambda i, x, y: _px(d, 3 * i + x // 8, x % 8, y)
    s = lambda i, x, y, v: _pon(d, 3 * i + x // 8, x % 8, y, v)
    # letras del propio gráfico (y comprobación de que sigue el inglés)
    F = {}
    for i, en in enumerate(EN):
        for j, c in enumerate(en):
            F.setdefault(c, [[g(i, X0 + 5 * j + x, Y0 + y) == TINTA for x in range(4)] for y in range(ALTO)])
    assert F['P'] == _m('###.', '#..#', '#..#', '###.', '#...', '#...'), 'estados de combate movidos'
    F.update(A_MANO)
    for i, (en, es) in enumerate(zip(EN, ES)):
        if en == es:
            continue
        for y in range(Y0, Y0 + ALTO):
            for x in range(X0, X0 + 15):
                assert g(i, x, y) in (TINTA, FONDO), (en, x, y)
                s(i, x, y, FONDO)
        for j, c in enumerate(es):
            for y in range(ALTO):
                for x in range(4):
                    if F[c][y][x]:
                        s(i, X0 + 5 * j + x, Y0 + y, TINTA)
    print('estados de combate:', ' '.join(ES))
    return pos
