"""v0.4 (SeCaVa 18-nov: «varios textos siguen en inglés»). Textos con puntero real (código, guion, tabla) que el
inventario no recogió: pegados tras datos (evolución), con {DYN_xx} (F7) o sufijos que el código añade tras un nombre
(«is selected», frases de moda, licuabayas). Oficial de la Esmeralda ES siempre que existe. Van a extra.json con sus
sitios (insertar los recoloca y repunta). El «en» se lee de la ROM inglesa: si el hack cambia, falla.

    python -X utf8 tools/textos_v04.py
"""
import json
import sys

sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones')
import gba

P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/'
EN = open(P + 'build/supermariomon_en.gba', 'rb').read()

TUTOR = {'FIRE PLEDGE': 'VOTO FUEGO', 'GRASS PLEDGE': 'VOTO PLANTA', 'WATER PLEDGE': 'VOTO AGUA',
         'HELPING HAND': 'REFUERZO', 'PROTECT': 'PROTECCIÓN', 'COACHING': 'MOTIVACIÓN',
         'EXPANDING FORCE': 'VASTA FUERZA', 'RISING VOLTAGE': 'ALTO VOLTAJE', 'TAILWIND': 'VIENTO AFÍN',
         'AFTER YOU': 'CEDE PASO', 'TRICK': 'TRUCO', 'GRAVITY': 'GRAVEDAD', 'ALLY SWITCH': 'CAMBIO DE BANDA',
         'POLLEN PUFF': 'BOLA DE POLEN', 'LIFE DEW': 'GOTA VITAL', 'ICE SPINNER': 'PIRUETA HELADA',
         'DRAGON CHEER': 'BRAMIDO DRAGÓN', 'FRENZY PLANT': 'PLANTA FEROZ', 'HYDRO CANNON': 'HIDROCAÑÓN',
         'BLAST BURN': 'ANILLO ÍGNEO', 'DRACO METEOR': 'COMETA DRACO'}

# (id, castellano, sitios)
T = [
    # evolución (pegado tras datos, 0x02 delante): oficial
    ('0x866F80', '¡Anda!\\n¡{STR_VAR_1} está evolucionando!', ['0x17E534', '0x17F0A8']),
    # estuche de MT: el código copia el nombre y añade este sufijo («No76 Puntapié is selected.»)
    ('0x8854DA', '\\nseleccionada.', ['0x216538']),     # la MT / la MO; caja de 2 líneas estrecha
    # PC (tabla de mensajes 0x7F0D38): oficiales de la Esmeralda ES
    ('0x8881CF', 'Seleccionado:{CLEAR 01}{DYN_00}', ['0x7F0D38', '0x7F0DD0']),
    ('0x888208', '{DYN_00} guardado.', ['0x7F0D50']),
    ('0x888241', 'Has soltado a {DYN_00}.', ['0x7F0D68']),
    ('0x888305', '{DYN_00} regresó.', ['0x7F0DB0']),
    ('0x8883A5', 'Lleva: {DYN_00}', ['0x7F0DF8']),
    # concursos / sala unión / registro: oficiales
    ('0x8890AA', 'Pregunta hecha por {DYN_00}', ['0x14D564']),
    ('0x889D3D', '¡{DYN_00} se une al grupo!', ['0x1F86C']),
    ('0x889D51', '{DYN_00} se ha salido\\ndel chat.', ['0x1F8D0']),
    ('0x889E59', '{DYN_00} guardó la partida.', ['0x3DC720']),
    ('0x88B8A2', '{DYN_00} JUGAD.', ['0x88B8D0']),
    ('0x88B8AD', '{DYN_01} JUGAD.', ['0x88B8D4']),
    ('0x88B8B8', '{DYN_02} JUGAD.', ['0x88B8D8']),
    ('0x88B8C3', '{DYN_03} JUGAD.', ['0x88B8DC']),
    # frases de moda (sufijos tras la frase): oficiales
    ('0x311029', ' dulzura.', ['0x834A8C']),
    ('0x311036', ' serenidad.', ['0x834A90']),
    ('0x311043', ' alegría.', ['0x834A94']),
    ('0x31104E', ' atractivo.', ['0x834A98']),
    ('0x31105D', ' emoción.', ['0x834A9C']),
    ('0x31106B', ' diversión.', ['0x834AA0']),
    ('0x311078', ' magia.', ['0x834AA4']),
    ('0x311085', ' sugiere', ['0x151FD0']),
    ('0x311089', '\\n¿No crees?', ['0x151FD8']),
    # licuabayas: el código pone el nombre delante (la ES oficial usa {STR_VAR_1}: mismo texto como sufijo)
    ('0x49D3C8', ' no tiene BAYAS para echar\\nen la LICUABAYAS.', ['0xA6660']),
    ('0x49D2B5', ' creado.', ['0xA785C']),
    # del hack
    ('0x8174CF', 'No tienes bastantes MONEDAS MORADAS.{PAUSE_UNTIL_PRESS}', ['0x10AB38']),
    ('0x82268E', '¡No puedes lanzar una GORRA!\\n¡Hay dos CAPTURAS en combate!\\p', ['0x129CB8', '0x129CC0', '0x12A084']),
    ('0x30F425', '¡{PLAYER} usó la LINTERNA!', ['0x30F418']),
    ('0x42F760', 'Restaura estadísticas bajadas', ['0x5F234']),
    ('0x817554', 'Florece con bellas y delicadas flores.', ['0x8187F0']),     # oficial (ZREZA)
    ('0x309F43', '¡Saludos a nuestros telespectadores!\\nEs la hora de las NOTICIAS POKéMON.\\pEl chico más famoso '
                 'de CIUDAD\\nPORTUAL, el gran CURRO,\\lvuelve a estar en portada.\\pAseguró que “se le irá la '
                 'olla\\ndentro de estos días: ¡{STR_VAR_1}!”.\\pLo que ya no dijo es la razón, pero\\nnos aconsejó '
                 'que ahorráramos bastante\\ldinero “por si acaso”.\\pSe diría que valdría la pena viajar\\na CIUDAD '
                 'PORTUAL ese día.\\pY esto es lo último de las NOTICIAS\\nPOKéMON.', ['0x81D404']),
    ('0x34539E', '¡Ja, ja, ja, ja, ja!\\n¡Quédate en el suelo, acerico!', ['0x8C6768']),
    ('0x27D43A', 'La puerta está cerrada.', ['0x27D433']),
    ('0x2C1176', 'CLUB de FANS de SUPER MARIO BROS. 3', ['0x2C1137']),
    ('0x2BD438', 'MUNDO 3', ['0x2BC8D2', '0x2BC9C1', '0x2BCC8B', '0x2BCC43']),
    ('0x379A10', 'MUNDO 4', ['0x378B35', '0x378B55', '0x378DCB', '0x378EC3']),
    ('0x379A18', 'MUNDO 3', ['0x378B45', '0x378DD1', '0x378EBD', '0x378AFD']),
    # v0.42 (revisión de calidad 22-nov): carteles de la ZONA DE TELETRANSPORTE de VILLA TOAD y otros sin inventariar
    ('0x2BD643', '{LEFT_ARROW} MUNDO 2 {EXTRA_D1} MUNDO 3 {RIGHT_ARROW}', ['0x2BCA7F']),
    ('0x2BD65A', '{LEFT_ARROW} MUNDO 3 {EXTRA_D1} MUNDO 4 {RIGHT_ARROW}', ['0x2BCA8B']),
    ('0x2BD671', '{LEFT_ARROW} MUNDO 4 {EXTRA_D1} MUNDO 5 {RIGHT_ARROW}', ['0x2BCA97']),
    ('0x2BD688', '{LEFT_ARROW} MUNDO 5 {EXTRA_D1} MUNDO 6 {RIGHT_ARROW}', ['0x2BCAA3']),
    ('0x379EA6', '{LEFT_ARROW} MUNDOS 1 y 2 {EXTRA_D1}', ['0x378F2D']),
    ('0x379EB7', '{EXTRA_D1} MUNDOS 3 y 4 {RIGHT_ARROW}', ['0x378F39']),
    ('0x379EC8', '{LEFT_ARROW} MUNDOS 5 y 6 {EXTRA_D1}', ['0x378F45']),
    ('0x379ED9', '{EXTRA_D1} MUNDOS 7 y 8 {RIGHT_ARROW}', ['0x378F51']),
    ('0x37B2CE', '¡Has conseguido 10.000 MONEDAS!', ['0x37A6A7']),     # llamada del príncipe de SOLTITLÁN
    ('0x2F8D37', 'Transmitiendo…', ['0x25E9FB', '0x25EBAA']),          # oficial (concursos)
]
TUTORES = [('0x360FCD', '0x360CED'), ('0x360FD9', '0x360CFD'), ('0x360FE6', '0x360D0D'), ('0x360FF3', '0x360D1D'),
           ('0x361000', '0x360D2D'), ('0x361008', '0x360D3D'), ('0x361011', '0x360D4D'), ('0x361021', '0x360D5D'),
           ('0x361030', '0x360D6D'), ('0x361039', '0x360D7D'), ('0x361043', '0x360D8D'), ('0x361049', '0x360D9D'),
           ('0x361051', '0x360DAD'), ('0x36105D', '0x360DBD'), ('0x361069', '0x360DCD'), ('0x361072', '0x360DDD'),
           ('0x36107E', '0x360DED'), ('0x37EA17', '0x37DFB3'), ('0x37EA24', '0x37DFC3'), ('0x37EA31', '0x37DFD3'),
           ('0x37EA3C', '0x37DFE3')]
for a, s in TUTORES:
    T.append((a, TUTOR[gba.decode(EN, int(a, 16))[0]], [s]))

EXTRA = []
for a, es, sitios in T:
    en = gba.decode(EN, int(a, 16))[0]
    for s in sitios:
        x = int(s, 16)
        assert int.from_bytes(EN[x:x + 4], 'little') == int(a, 16) + 0x08000000, (a, s)
    EXTRA.append({'id': a, 'en': en, 'es': es, 'clase': 'suelto', 'sitios': sitios, 'fuente': 'textos_v04'})
ext = [e for e in json.load(open(P + 'traduccion/extra.json', encoding='utf-8')) if e['id'] not in {x['id'] for x in EXTRA}]
json.dump(ext + EXTRA, open(P + 'traduccion/extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(EXTRA))
