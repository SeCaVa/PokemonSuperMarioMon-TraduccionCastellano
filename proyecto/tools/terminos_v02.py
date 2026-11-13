"""v0.2 (capturas de SeCaVa 13-nov): términos del hack que se quedaron en inglés dentro de textos traducidos.
Genera entradas de traduccion/correcciones.json (motivo «terminos_v02») y corrige extra.json en su sitio.

    python -X utf8 tools/terminos_v02.py
Oficiales: Super Mario Wiki (SpaE) y Esmeralda ES; los inventados del hack, al estilo de zona.
"""
import json, re
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
S = r'(?: |\\[nl])'   # espacio o salto entre palabras
R = [
    # (regex sobre el «es», reemplazo)  — artículos primero
    (r'el MOLTEN' + S + 'KINGDOM', 'el REINO VOLCÁNICO'), (r'MOLTEN' + S + 'KINGDOM', 'REINO VOLCÁNICO'),
    (r'¿Tampoco hay SYRUPs', '¿Tampoco hay JARABES'), (r'SYRUPs', 'JARABES'),
    (r'los BIDDYBUDDYs', 'las MARCHIMOTAS'), (r'BIDDYBUDDYs', 'MARCHIMOTAS'),
    (r'GORRAS' + S + 'de PLUMBER', 'GORRAS DE FONTANERO'), (r'una Plumber Cap', 'una Gorra fontanero'),
    (r'desafío STAR' + S + 'LEADER', 'desafío de LÍDER ESTRELLA'), (r'STAR' + S + 'LEADER', 'LÍDER ESTRELLA'),
    # KOOPA TROOP (el ejército) ≠ KOOPA TROOPA (la especie): nunca tocar TROOPA
    (r'de la KOOPA' + S + 'TROOP(?!A)', 'del EJÉRCITO DE BOWSER'), (r'a la KOOPA' + S + 'TROOP(?!A)', 'al EJÉRCITO DE BOWSER'),
    (r'la KOOPA' + S + 'TROOP(?!A)', 'el EJÉRCITO DE BOWSER'), (r'de' + S + 'KOOPA' + S + 'TROOP(?!A)', 'del EJÉRCITO DE BOWSER'),
    (r'KOOPA' + S + 'TROOP(?!A)', 'EJÉRCITO DE BOWSER'), (r'es de la TROOP\b', 'es del EJÉRCITO'),
    (r'(?<![A-Za-zÁÉÍÓÚáéíóúñ])de el EJÉRCITO', 'del EJÉRCITO'), (r'(?<![A-Za-zÁÉÍÓÚáéíóúñ])a el EJÉRCITO', 'al EJÉRCITO'),
    (r'(?:en|En) MAIN' + S + 'STREET', 'en la CALLE PRINCIPAL'), (r'de MAIN' + S + 'STREET', 'de la CALLE PRINCIPAL'),
    (r'MAIN' + S + 'STREET', 'CALLE PRINCIPAL'),
    (r'CLOUD' + S + 'CAP', 'SETANUBE'),
    (r'un EXPLORER' + S + 'PACK', 'un PACK EXPLORADOR'), (r'EXPLORER' + S + 'PACK', 'PACK EXPLORADOR'),
    (r'GORRAS? EXPLORER', lambda m: m.group(0).replace('EXPLORER', 'de EXPLORADOR')),
    (r'muy PURPLE', 'muy MORADO'), (r'zonas PURPLE', 'zonas MORADAS'),
    (r'KONG' + S + 'KAPITAL', 'KAPITAL KONG'),
    (r'en DIAMOND' + S + 'ACADEMY', 'en la ACADEMIA DIAMANTE'), (r'DIAMOND' + S + 'ACADEMY', 'ACADEMIA DIAMANTE'),
    (r'SHINY' + S + 'GALAXY', 'GALAXIA VARIOCOLOR'),
    (r'hablar de GLITTERING' + S + 'CAVE', 'hablar de la CUEVA RELUCIENTE'), (r'GLITTERING' + S + 'CAVE', 'CUEVA RELUCIENTE'),
    (r'SMILE' + S + 'SQUARE', 'PLAZA SONRISA'),
    (r'de CASINO' + S + 'KINGDOM', 'del REINO CASINO'), (r'CASINO' + S + 'KINGDOM', 'REINO CASINO'),
    (r'BOTTLE' + S + 'CAPs', 'CHAPAS'), (r'BANDITs', 'BANDIDOS'), (r'LUMAs', 'DESTELLOS'),
    (r'(\d+) COINS', r'\1 MONEDAS'),
    (r'MOCHILAS? de CAPTAIN', lambda m: m.group(0).replace('CAPTAIN', 'CAPITÁN')), (r'ayuda de CAPTAIN\.', 'ayuda de CAPITÁN TOAD.'),
    (r'MUSHROOM' + S + 'HILL', 'COLINA DEL CHAMPIÑÓN'),
    (r'BATTLE PIT', 'FOSO BATALLA'), (r'\bPIT\b', 'FOSO'),   # el PIT del hack (7 plantas): no es el de las Cien Mazmorras
    (r'del BATTLE PIKE', 'de la SIERPE BATALLA'), (r'BATTLE PIKE', 'SIERPE BATALLA'),
    (r'una nueva BATTLE' + S + 'FACTORY', 'una nueva FÁBRICA BATALLA'), (r'de BATTLE FACTORY', 'de la FÁBRICA BATALLA'),
    (r'llamada BATTLE SALON', 'llamada SALÓN BATALLA'), (r'El BATTLE SALON', 'El SALÓN BATALLA'),
    (r'El DOME ACE', 'El ASTRO de la CÚPULA'),
    (r', GRUNT\.', ', RECLUTA.'),
    (r'el WARP al', 'el acceso al'), (r'POLVO WARP', 'POLVO TELETRANSPORTADOR'),
    (r'LIGHTNING' + S + 'LORD', 'SEÑOR DEL RAYO'),
    (r'BULLET KEY', 'LLAVE BALA'), (r'BURBUJA KEY', 'LLAVE BURBUJA'), (r'BUBBLE KEY', 'LLAVE BURBUJA'), (r'BOWSER KEY', 'LLAVE BOWSER'),
    (r'de BOXES', 'de las CAJAS'), (r'en BOXES', 'en las CAJAS'),
    (r'EVOs', 'EVOS'), (r'MINION shiny', 'MINION variocolor'),
    # «apodo» → «mote» (oficial: INSPECTOR de los MOTES)
    (r'un apodo', 'un mote'), (r'apodos', 'motes'), (r'Apodos', 'Motes'),
    (r'y lo ha' + S + 'apodado', 'y le ha puesto de mote'), (r'y la ha' + S + 'apodado', 'y le ha puesto de mote'),
    # plurales ingleses en mayúsculas: GOOMBAs → GOOMBAS
    (r'\b(GOOMBA|KOOPA|YOSHI|TOAD|KONG|FRANK|KART|BOO|SHY GUY|LAKITU|BOB-OMB|BLOOPER|HERMANO MARTILLO)s\b', r'\1S'),
]
d = json.load(open(P + 'textos_build.json', encoding='utf-8'))   # «es» final de los lotes (antes de este script)
cor = [c for c in json.load(open(P + 'correcciones.json', encoding='utf-8')) if c.get('motivo') != 'terminos_v02']
ext = json.load(open(P + 'extra.json', encoding='utf-8'))
n = 0


def aplicar(es):
    cambios = []
    for rx, rep in R:
        for m in list(re.finditer(rx, es)):
            de = m.group(0)
            a = rep(m) if callable(rep) else m.expand(rep)
            br = re.search(r'\\[nl]', de)
            if br and ' ' in a:   # conserva el salto de línea donde estaba
                a = a.replace(' ', br.group(0), 1)
            elif br and (' ' + de) in es:   # término de una palabra: el salto pasa delante
                de, a = ' ' + de, br.group(0) + a
            if de != a and de in es:
                es = es.replace(de, a); cambios.append((de, a))
    return es, cambios


EXT = {e['id'] for e in json.load(open(P + 'extra.json', encoding='utf-8'))}
# textos que ya tienen «es» entero en correcciones (menus_v02, objetos_v02…): la sustitución ya no aplicaría
ENTERAS = {c['id'] for c in cor if 'es' in c}
for e in d:
    if e['id'] in EXT or e['id'] in ENTERAS: continue
    if not e.get('es') or e['es'] == e['en'] or e.get('fuente', '').startswith('oficial'):
        continue
    nuevo, cs = aplicar(e['es'])
    for de, a in cs:
        cor.append({'id': e['id'], 'de': de, 'a': a, 'motivo': 'terminos_v02'}); n += 1
for e in ext:
    nuevo, cs = aplicar(e['es'])
    if cs: e['es'] = nuevo; n += len(cs); print('extra', e['id'], cs)
json.dump(cor, open(P + 'correcciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ext, open(P + 'extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cambios', n)
