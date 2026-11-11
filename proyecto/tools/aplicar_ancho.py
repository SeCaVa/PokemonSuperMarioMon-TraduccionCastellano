"""Aplica traduccion/ancho/ancho_NN.json (es_nuevo) a los lotes Haiku y los marca fija (líneas a mano)."""
import glob, json, collections
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
cambios = collections.defaultdict(dict)
for f in sorted(glob.glob(P + 'ancho/ancho_*.json')):
    for e in json.load(open(f, encoding='utf-8')):
        if e.get('es_nuevo'):
            cambios[e['lote']][e['id']] = e['es_nuevo']
for lote, c in sorted(cambios.items()):
    f = P + 'haiku/lote_%s_es.json' % lote
    L = json.load(open(f, encoding='utf-8')); n = 0
    for x in L:
        if x['id'] in c and x.get('es') != c[x['id']]:
            x['es'] = c[x['id']]; x['fija'] = True; n += 1
    json.dump(L, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(lote, n)
