"""v0.2 (capturas 13-nov): opciones, Nuzlocke y ficha de la Pokédex. Entradas «es» enteras en correcciones.json
(motivo «menus_v02»). Anchos medidos contra el inglés (tools: ancho_linea).

    python -X utf8 tools/menus_v02.py
"""
import json
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
ES = {
    # opciones: SÍ/NO como el Esmeralda ES (ANIM. COMBATE SÍ/NO); veloc. de texto en femenino (oficial LENTA/MEDIA/RÁPIDA)
    '0x88B0DC': 'NO', '0xE97B43': 'SÍ', '0xE97B7E': 'SÍ', '0xE97BC3': 'SÍ',
    '0x88B0CB': 'LENTA', '0x88B0D0': 'MEDIA', '0x88B0D4': 'RÁP.',
    # (se ven de tres en tres en 94 px, la del medio centrada: LENTA MEDIA RÁPIDA / MEDIA RÁPIDA TURBO salían pegadas)
    '0x1414A54': 'VEL.',            # «VELOCID.1x» se pisaba con el 1x (inglés SPEED, 30 px)
    '0x14149DC': '{KEY_03}SIGUIENTE',   # «PÁG. SIGUIEN» se salía de la pantalla
    '0x14149EF': '{KEY_02}ANTERIOR',
    '0xE97B66': 'TUMBA',            # CEMENTERIO pisaba a LIBERAR
    '0xE9648F': 'MOTES', '0xE96DB5': 'Los motes son opcionales.',
    # ficha de la Pokédex (los anchos no pasan del inglés más largo de cada columna)
    '0x88C8EE': 'PASOS HUEVO:', '0x88C908': 'CREC.:', '0x88C90F': 'AMISTAD:',
    '0x88C927': 'MEDIO', '0x88C931': 'ERRÁTICO', '0x88C939': 'FLUCTUANTE', '0x88C945': 'PARABÓLICO', '0x88C954': 'LENTO',
    '0x88C96B': 'MONSTRUO', '0x88C987': 'CAMPO', '0x88C98D': 'HADA', '0x88C999': 'HUMANOIDE', '0x88C9B1': 'AMORFO',
    '0x88C9FE': '{KEY_0A}EVOS  {KEY_00}VER  {KEY_04}FORMAS',
    # TATTLEDEX entero, como el inglés (menú START y demás); 0x88B183 ya es TATTLDEX en el inglés (pantalla CONTINUAR)
    '0x82DE33': 'TATTLEDEX', '0x887BE9': 'TATTLEDEX', '0x8899A0': 'TATTLEDEX', '0x88A758': 'TATTLEDEX',
    '0x88B824': 'TATTLEDEX',
    # PC: nombres de caja por defecto (StringCopy + número; la 14.ª se llama «CPT BOX»), oficial «CAJA »; ≤ 8
    '0x8886B9': 'CAJA ', '0x8886BD': 'CAJA CPT',
    # «PC de PROFESOR / FESOR»: nombre partido y sin artículo
    '0x2ED226': 'La CAJA “{STR_VAR_3}” del PC del\\nPROF. FESOR estaba llena.\\p{STR_VAR_2} fue enviado a la CAJA\\n“{STR_VAR_1}”.',
    # descripciones de opciones/Nuzlocke: caja de 2 líneas sin desplazamiento (\l sacaba la flecha), ≤ 200 px
    '0x14146D4': 'Elige la velocidad de los combates.\\nMantén {KEY_02} para ir a velocidad normal.',
    '0xE967AC': 'CAPTURAS sustituidas por similares,\\nsegún su BST y etapa evolutiva.',
    '0x1414301': 'Muestra las animaciones de\\nlas CAPTURAS en combate.',
    '0x1414325': 'Omite las animaciones de\\nlas CAPTURAS en combate.',
    '0x1414589': 'Mantener {KEY_00}/{KEY_01} y {KEY_07} ABAJO\\nacelera los cuadros de texto.',
    '0x14145D6': 'Guarda la partida automáticamente\\ntras eventos importantes.',
    '0x14148D3': 'Elige no recibir aviso para enseñar\\nmovimientos al subir de nivel.',
    '0xE9795C': 'Solo con CAPTURAS iniciales al azar,\\nde ENTRENADOR, salvajes o fijas.',
}
d = {e['id']: e for e in json.load(open(P + 'textos_build.json', encoding='utf-8'))}
cor = [c for c in json.load(open(P + 'correcciones.json', encoding='utf-8')) if c.get('motivo') != 'menus_v02']
for k, v in ES.items():
    assert k in d, k
    cor.append({'id': k, 'es': v, 'motivo': 'menus_v02'})
# «friendship» sin traducir en los métodos de evolución
for k, e in d.items():
    if 'friendship' in (e['es'] or '') and 0x88C000 <= int(k, 16) < 0x88D000:
        cor.append({'id': k, 'de': 'friendship', 'a': 'amistad', 'motivo': 'menus_v02'})
json.dump(cor, open(P + 'correcciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# «OFF» de las opciones de partida nueva (AUTOGUARDADO, NIVEL MÁX.…): no estaba en el inventario (va pegado a los
# códigos de color de la tabla); 14 punteros de código y de las listas de valores
EXTRA = [{'id': '0xE97B3F', 'en': 'OFF', 'es': 'NO', 'clase': 'suelto',
          'sitios': ['0x219AE8', '0x219B4C', '0x219C5C', '0x219CE0', '0x219D98', '0x21A0E4', '0x21A160', '0x21A1D8',
                     '0x21A37C', '0x21A3B4', '0x21A4C0', '0x21A530', '0xE97B98', '0xE97C08']}]
ext = [e for e in json.load(open(P + 'extra.json', encoding='utf-8')) if e['id'] not in {x['id'] for x in EXTRA}]
json.dump(ext + EXTRA, open(P + 'extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(ES), '+', len(EXTRA))
