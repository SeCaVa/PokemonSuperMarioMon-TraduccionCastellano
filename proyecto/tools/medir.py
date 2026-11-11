"""Mide en píxeles (fuente de la ROM) cada línea de los "es" de traduccion/ancho/ancho_NN.json
y dice cuáles pasan de su "max_px" o de "max_lineas".

    python3 -X utf8 C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools/medir.py NN
"""
import json, re, sys
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones'); sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools')
from gba import Rom
from anchos import ancho_linea
from insertar import encode
tabla = Rom('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/supermariomon_en.gba').tabla_normal()
f = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/ancho/ancho_%s.json' % sys.argv[1].zfill(2)
mal = 0
for e in json.load(open(f, encoding='utf-8')):
    es = e.get('es_nuevo') or ''
    if not es:
        print('FALTA', e['id']); mal += 1; continue
    try:
        encode(es)
    except ValueError as x:
        print('CÓDIGO', e['id'], x); mal += 1; continue
    ls = re.split(r'\\[nlp]', es)
    ws = [ancho_linea(l, tabla) for l in ls]
    if max(ws) > e['max_px'] or len(ls) > e['max_lineas'] or es.count('{') != e['es'].count('{'):
        mal += 1
        print('MAL', e['id'], ws, 'max', e['max_px'], 'líneas', len(ls), '/', e['max_lineas'], '|', es)
print('== %d mal de %d' % (mal, len(json.load(open(f, encoding='utf-8')))))
sys.exit(1 if mal else 0)
