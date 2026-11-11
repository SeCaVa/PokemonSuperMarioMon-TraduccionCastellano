"""Comprueba un lote traducido: reparte las líneas de los diálogos y pasa el barrido por lote.

    python3 -X utf8 C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools/comprobar_lote.py NNN

Lee traduccion/haiku/lote_NNN_es.json ([{id, clase, en, es, fija?}]), escribe traduccion/haiku/lote_NNN_final.json
y imprime los ERROR y AVISO del barrido. Código 0 = 0 ERROR.
"""
import json, os, re, subprocess, sys
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones'); sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones/plantilla_gen3')
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools')
from gba import Rom
from repartir import repartir
from insertar import encode

P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto'; R = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/roms'
n = sys.argv[1].zfill(3)
src = '%s/traduccion/haiku/lote_%s_es.json' % (P, n); dst = '%s/traduccion/haiku/lote_%s_final.json' % (P, n)
lote = json.load(open(src, encoding='utf-8'))
rom = Rom(P + '/build/supermariomon_en.gba'); tabla = rom.tabla_normal()
mal = []
for e in lote:
    es = e.get('es', '')
    if not es:
        mal.append('%s: falta «es»' % e['id']); continue
    try:
        encode(es)
    except ValueError as x:
        mal.append('%s: %s' % (e['id'], x))
    en = e['en']
    # diálogo normal: se reparte solo (no si el inglés usa columnas, posiciones o es página fija)
    if e['clase'] in ('dialogo', 'combate') and not e.get('fija') and not re.search(r'CLEAR_TO|SKIP|SHIFT|FONT', en):
        e['es'] = repartir(es.replace('\\n', ' ').replace('\\l', ' '), tabla, rom.familia, e['clase'] == 'combate')
json.dump([{'id': e['id'], 'clase': e['clase'], 'en': e['en'], 'es': e.get('es', '')} for e in lote],
          open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for m in mal: print('ERROR formato', m)
sal = '%s/build/barrido_lotes/%s' % (P, n)
cmd = [sys.executable, '-X', 'utf8', 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones/barrido.py', '--textos', dst, '--en', P + '/build/supermariomon_en.gba',
       '--vanilla-en', R + '/Pokemon - Emerald Version (USA, Europe).gba', '--vanilla-es', R + '/Pokemon - Edicion Esmeralda (Spain).gba',
       '--otra-vanilla-en', R + '/Pokemon - FireRed Version (USA).gba', '--otra-vanilla-es', R + '/Pokemon - Edicion Rojo Fuego (Spain).gba',
       '--config', P + '/barrido_supermariomon.json', '--salida', sal]
subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
res = json.load(open(sal + '/barrido.json', encoding='utf-8'))
err = [r for r in res if r['nivel'] == 'ERROR']; av = [r for r in res if r['nivel'] == 'AVISO']
for r in err + av:
    print('%s %s %s | %s\n   ES: %s\n   EN: %s' % (r['nivel'], r['regla'], r['dir'], r['detalle'], r['es'], r['en']))
print('== lote %s: %d ERROR, %d AVISO, %d textos' % (n, len(err) + len(mal), len(av), len(lote)))
sys.exit(1 if err or mal else 0)
