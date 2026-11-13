"""v0.2 (capturas 13-nov): nombres de zona que seguían en inglés (cartel de zona, mapa, diario de misiones).
Los nombres son los mismos que usan los diálogos (terminos_v02). Entradas «es» enteras en correcciones.json
(motivo «lugares_v02») para los textos que salieron iguales al inglés, y la entrada de VILLA TOAD del cartel de zona
(0x83674E, pegada tras otra cadena: el inventario no la vio) va en extra.json con su sitio en la tabla de zonas.

    python -X utf8 tools/lugares_v02.py
"""
import json
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
LUGAR = {
    'TOAD TOWN': 'VILLA TOAD', 'CLOUD CAP': 'SETANUBE', 'KONG KAPITAL': 'KAPITAL KONG',
    'MAIN STREET': 'CALLE PRINCIPAL', 'JUNGLE VILLAGE': 'ALDEA DE LA JUNGLA', 'NATURE RESERVE': 'RESERVA NATURAL',
    'SHINY GALAXY': 'GALAXIA VARIOCOLOR', 'BANANA TEMPLE': 'TEMPLO BANANA', 'GLITTERING CAVE': 'CUEVA RELUCIENTE',
    'DIAMOND ACADEMY': 'ACADEMIA DIAMANTE', 'THE PIT': 'EL FOSO', 'BULLET KEY': 'LLAVE BALA', 'BOWSER KEY': 'LLAVE BOWSER',
    'Bonetail': 'Zombaba', 'Rosa defeated': 'Rosa derrotada',
    # GREEN HILL ZONE y S.S. ANNE se quedan (nombres oficiales sin traducir)
}
# tabla de zonas: recuadro del mapa de 96 px y mapSecName u8[20] (GALAXIA VARIOCOLOR mide 105)
POR_ID = {'0x836BE6': 'GAL. VARIOCOLOR'}
# en diálogos: mismas zonas dentro de frase (artículo femenino: la ALDEA / la RESERVA)
FRASE = [('la JUNGLE VILLAGE', 'la ALDEA DE LA JUNGLA'), ('la NATURE RESERVE', 'la RESERVA NATURAL'),
         ('la\\lNATURE RESERVE', 'la\\lRESERVA NATURAL'), ('JUNGLE VILLAGE', 'ALDEA DE LA JUNGLA'),
         ('NATURE RESERVE', 'RESERVA NATURAL'), ('BANANA TEMPLE', 'TEMPLO BANANA'),
         ('de la FOSO', 'del FOSO')]
d = json.load(open(P + 'textos_build.json', encoding='utf-8'))
cor = [c for c in json.load(open(P + 'correcciones.json', encoding='utf-8')) if c.get('motivo') != 'lugares_v02']
n = 0
for e in d:
    if e['en'] in LUGAR and e['es'] == e['en']:
        cor.append({'id': e['id'], 'es': POR_ID.get(e['id'], LUGAR[e['en']]), 'motivo': 'lugares_v02'}); n += 1
    elif e['es'] != e['en']:
        es = e['es']
        for de, a in FRASE:
            if de in es:
                cor.append({'id': e['id'], 'de': de, 'a': a, 'motivo': 'lugares_v02'}); n += 1
                es = es.replace(de, a)
json.dump(cor, open(P + 'correcciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
ext = [e for e in json.load(open(P + 'extra.json', encoding='utf-8')) if e['id'] != '0x83674E']
ext.append({'id': '0x83674E', 'en': 'TOAD TOWN', 'es': 'VILLA TOAD', 'sitios': ['0x837064'], 'clase': 'tabla'})
json.dump(ext, open(P + 'extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('correcciones', n)
