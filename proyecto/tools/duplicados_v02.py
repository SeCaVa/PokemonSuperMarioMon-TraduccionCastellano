"""v0.2 (barrido 13-nov): copias inglesas repetidas de un texto ya traducido a las que apunta un guion que el
inventario no vio (loadword 0F 00 + puntero). Cada copia entra en extra.json con el castellano de su gemela y sus
sitios, para que insertar la reubique y repunte esos guiones.

    python -X utf8 tools/duplicados_v02.py
"""
import json
P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
# copia inglesa → (gemela traducida, sitios de guion de la copia)
COPIAS = {
    '0x23D4BA': ('0x23CDE4', ['0x23D2EE', '0x23D31D', '0x23D34C', '0x23D374']),   # AURA al conocerla
    '0x250E3C': ('0x26265D', ['0x250B1A']),                                       # el ferry no funciona
    '0x372F4D': ('0x36AAD5', ['0x372F32']),                                       # ladrillo y MARTILLO
}
d = {e['id']: e for e in json.load(open(P + 'textos_build.json', encoding='utf-8'))}
ext = [e for e in json.load(open(P + 'extra.json', encoding='utf-8')) if e['id'] not in COPIAS]
for k, (g, ss) in COPIAS.items():
    e = d[g]
    ext.append({'id': k, 'en': e['en'], 'es': e['es'], 'sitios': ss, 'clase': e['clase']})
json.dump(ext, open(P + 'extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('copias', len(COPIAS))
