"""Junta textos.json (oficial) + lotes Haiku finales con 0 ERROR → traduccion/textos_build.json."""
import glob, json, os
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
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
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones'); sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones/plantilla_gen3')
from gba import Rom
from repartir import repartir
_rom = Rom('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/supermariomon_en.gba'); _tab = _rom.tabla_normal()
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
# correcciones vistas jugando (traduccion/correcciones.json): «es» entero o «de» → «a» dentro del texto
idx = {e['id']: e for e in t}
nc = 0
for c in json.load(open(P + 'correcciones.json', encoding='utf-8')):
    e = idx[c['id']]
    if 'es' in c:
        e['es'] = c['es']; nc += 1
    elif c['de'] in e['es']:
        e['es'] = e['es'].replace(c['de'], c['a']); nc += 1
    else:
        print('AVISO corrección sin aplicar', c['id'], c['de'])
# ortografía: «sólo» → «solo» (tilde diacrítica ya no se usa) y ¡ tantos como ! («¡Espera!!!» → «¡¡¡Espera!!!»)
def _excl(m):
    a, cuerpo, c = m.group(1), m.group(2), m.group(3)
    return ('¡' * len(c) if len(c) > len(a) else a) + cuerpo + c
FIJA = {e['id'] for f in glob.glob(P + 'haiku/lote_*_es.json') for e in json.load(open(f, encoding='utf-8')) if e.get('fija')}
for c in json.load(open(P + 'correcciones.json', encoding='utf-8')):
    e = idx[c['id']]
    if 'de' in c and e['clase'] in ('dialogo', 'combate') and e['id'] not in FIJA and len(c['a']) > len(c['de']) \
            and not re.search(r'CLEAR_TO|SKIP|SHIFT|FONT', e['es']):
        try:
            e['es'] = repartir(e['es'].replace('\\n', ' ').replace('\\l', ' '), _tab, _rom.familia, e['clase'] == 'combate')
        except ValueError:
            print('AVISO no se pudo repartir', c['id'])
for e in t:
    if e['es'] and not 0x82D000 <= int(e['id'], 16) < 0x833000 and not e.get('fuente', '').startswith('oficial'):
        x = re.sub(r'\b(s)ólo\b', r'\1olo', e['es'])
        x = re.sub(r'\b(S)ólo\b', r'\1olo', x); x = re.sub(r'\bSÓLO\b', 'SOLO', x)
        x = re.sub(r'(¡+)([^¡!?¿{}]*?)(!+)', _excl, x)
        if x != e['es']:
            if e['clase'] in ('dialogo', 'combate') and e['id'] not in FIJA and not re.search(r'CLEAR_TO|SKIP|SHIFT|FONT', x):
                try:
                    x = repartir(x.replace('\\n', ' ').replace('\\l', ' '), _tab, _rom.familia, e['clase'] == 'combate')
                except ValueError:
                    print('AVISO no se pudo repartir', e['id'])
            e['es'] = x; nc += 1
print('correcciones', nc)
# textos que el inventario no vio (punteros de script sin alinear a mitad de otro «texto»)
if os.path.exists(P + 'extra.json'):
    t += json.load(open(P + 'extra.json', encoding='utf-8'))
# saltos recolocados (herramientas/recolocar_saltos.py, v0.45): mismas palabras, otro reparto; al final de todo para que
# ningún repartir() de arriba los deshaga. Solo se aplica si el texto sigue siendo exactamente el de «antes».
if os.path.exists(P + 'saltos.json'):
    ns = 0
    sal = {c['antes']: c['despues'] for c in json.load(open(P + 'saltos.json', encoding='utf-8'))}
    for e in t:
        if e.get('es') in sal:
            e['es'] = sal[e['es']]; ns += 1
    print('saltos recolocados', ns)
json.dump(t, open(P + 'textos_build.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('oficial %d + lotes %d' % (sum(1 for e in t if e['es']) - n, n))

# tablas fijas: fijas.json (oficial que cabe) + haiku/fijas_es.json (abreviados e inventados)
import os
fj = json.load(open(P + 'fijas.json', encoding='utf-8'))
if os.path.exists(P + 'haiku/fijas_es.json'):
    for e in json.load(open(P + 'haiku/fijas_es.json', encoding='utf-8')):
        if e.get('es') and e['es'] != e['en']:
            fj[e['tabla']][3][str(e['i'])] = e['es']
# nombres que no caben en su ventana (menú de movimientos ~75 px): ancho_05.json (es_nuevo)
for e in json.load(open(P + 'ancho/ancho_05.json', encoding='utf-8')):
    if e.get('es_nuevo'):
        fj[e['tabla']][3][str(e['i'])] = e['es_nuevo']
if os.path.exists(P + 'haiku/fijas2_es.json'):
    fj['categoria'] = [0x7EA0DC, 36, 13, {str(e['i']): e['es'] for e in json.load(open(P + 'haiku/fijas2_es.json', encoding='utf-8')) if e.get('es') and e['es'] != e['en']}]
if os.path.exists(P + 'sitio.json'):
    fj['_sitio'] = json.load(open(P + 'sitio.json', encoding='utf-8'))
json.dump(fj, open(P + 'fijas_build.json', 'w', encoding='utf-8'), ensure_ascii=False)
# un «texto» dentro del campo de nombre de una tabla fija no se reubica: sus punteros son la base de la tabla o
# entran por índice (0x7EA0DC «Unknown» = categoría 0: al reapuntarlo, la ficha de la TATTLEDEX se colgaba)
_rangos = [(v[0], v[1], v[2], max(int(i) for i in v[3]) + 1) for k, v in fj.items() if not k.startswith('_') and v[3]]
_fuera = 0
for e in t:
    a = int(e['id'], 16)
    if e['es'] and any(b <= a < b + paso * n and (a - b) % paso < mx for b, paso, mx, n in _rangos):
        e['es'] = ''; _fuera += 1
json.dump(t, open(P + 'textos_build.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('textos dentro de tablas fijas (no se reubican)', _fuera)
print('fijas', {k: len(v[3]) if k[0] != '_' else len(v) for k, v in fj.items()})
