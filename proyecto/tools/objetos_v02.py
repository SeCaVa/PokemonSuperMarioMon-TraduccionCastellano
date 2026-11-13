"""v0.2 (capturas 13-nov): descripciones de objetos que se salían de la caja (3 líneas de 104 px).
Textos en traduccion/objetos_v02.json (oficial Esmeralda ES cuando el inglés es el vanilla; si no, reajustados
o acortados a mano). Entradas «es» enteras en correcciones.json, motivo «objetos_v02».

    python -X utf8 tools/objetos_v02.py
"""
import json, re, sys
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones')
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
OBJ = json.load(open(P + 'objetos_v02.json', encoding='utf-8'))
d = {e['id']: e for e in json.load(open(P + 'textos_build.json', encoding='utf-8'))}
cor = [c for c in json.load(open(P + 'correcciones.json', encoding='utf-8')) if c.get('motivo') != 'objetos_v02']
for k, v in OBJ.items():
    assert k in d, k
    assert len(re.split(r'\[nlp]', v)) <= 3, k
    cor.append({'id': k, 'es': v, 'motivo': 'objetos_v02'})
json.dump(cor, open(P + 'correcciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(OBJ))
