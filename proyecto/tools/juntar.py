"""Junta textos.json (oficial) + lotes Haiku finales con 0 ERROR → traduccion/textos_build.json."""
import glob, json, os
P = '/home/user/supermariomon/traduccion/'
t = json.load(open(P + 'textos.json', encoding='utf-8'))
idx = {e['id']: e for e in t}
n = 0
for f in sorted(glob.glob(P + 'haiku/lote_*_final.json')):
    for e in json.load(open(f, encoding='utf-8')):
        if e.get('es') and e['id'] in idx and not idx[e['id']]['es']:
            idx[e['id']]['es'] = e['es']; n += 1
# nombres Gen 3 del Esmeralda ES → oficial moderno (WikiDex), como la tabla del hack (expansion: nombres recientes)
import re
MOD = json.load(open(P + 'modernos.json', encoding='utf-8'))
RX = re.compile(r'(?<![A-ZÁÉÍÓÚÑé])(' + '|'.join(re.escape(k) for k in sorted(MOD, key=len, reverse=True)) + r')(?![A-ZÁÉÍÓÚÑé])')
import sys
sys.path.insert(0, '/home/user/barrido-traducciones'); sys.path.insert(0, '/home/user/barrido-traducciones/plantilla_gen3')
from gba import Rom
from repartir import repartir
_rom = Rom('/home/user/supermariomon/build/supermariomon_en.gba'); _tab = _rom.tabla_normal()
nm = 0
for e in t:
    if e['es'] and e['clase'] in ('dialogo', 'combate') and e.get('fuente') != 'oficial_easychat' and not 0x82D000 <= int(e['id'], 16) < 0x833000:  # Easy Chat: oficial por puesto
        e['es'], k = RX.subn(lambda x: MOD[x.group(1)], e['es']); nm += k
        # el nombre moderno es más largo: se vuelve a repartir el diálogo (no columnas ni fuentes especiales)
        if k and e['clase'] in ('dialogo', 'combate') and not re.search(r'CLEAR_TO|SKIP|SHIFT|FONT', e['es']):
            try:
                e['es'] = repartir(e['es'].replace('\\n', ' ').replace('\\l', ' '), _tab, _rom.familia, e['clase'] == 'combate')
            except ValueError:
                pass
print('nombres modernizados', nm)
# textos que el inventario no vio (punteros de script sin alinear a mitad de otro «texto»)
if os.path.exists(P + 'extra.json'):
    t += json.load(open(P + 'extra.json', encoding='utf-8'))
json.dump(t, open(P + 'textos_build.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('oficial %d + lotes %d' % (sum(1 for e in t if e['es']) - n, n))

# tablas fijas: fijas.json (oficial que cabe) + haiku/fijas_es.json (abreviados e inventados)
import os
fj = json.load(open(P + 'fijas.json', encoding='utf-8'))
if os.path.exists(P + 'haiku/fijas_es.json'):
    for e in json.load(open(P + 'haiku/fijas_es.json', encoding='utf-8')):
        if e.get('es') and e['es'] != e['en']:
            fj[e['tabla']][3][str(e['i'])] = e['es']
if os.path.exists(P + 'haiku/fijas2_es.json'):
    fj['categoria'] = [0x7EA0DC, 36, 13, {str(e['i']): e['es'] for e in json.load(open(P + 'haiku/fijas2_es.json', encoding='utf-8')) if e.get('es') and e['es'] != e['en']}]
if os.path.exists(P + 'sitio.json'):
    fj['_sitio'] = json.load(open(P + 'sitio.json', encoding='utf-8'))
json.dump(fj, open(P + 'fijas_build.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('fijas', {k: len(v[3]) if k[0] != '_' else len(v) for k, v in fj.items()})
