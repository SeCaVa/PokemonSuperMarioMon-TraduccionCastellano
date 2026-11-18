"""Pase de términos de Mario: cambia en los lotes Haiku los nombres dejados en inglés por el oficial
de España (glosario.json, Super Mario Wiki SpaE/Spa) y ajusta el artículo de delante al género nuevo.

    python3 -X utf8 tools/terminos.py [lotes...]      (sin argumentos: todos los lote_*_es.json)
Luego hay que volver a pasar comprobar_lote.py.
"""
import glob, json, re, sys

# (patrón inglés en mayúsculas o forma provisional, oficial, género f/m o None)
T = [
    (r'PURPLE COINS|P\. COINS|MONEDAS PURPLE', 'MONEDAS MORADAS', 'fp'),
    (r'PURPLE COIN', 'MONEDA MORADA', 'f'),
    (r'POWER STARS', 'ESTRELLAS DE PODER', 'fp'),
    (r'POWER STAR', 'ESTRELLA DE PODER', 'f'),
    (r'SILVER STARS', 'ESTRELLAS DE PLATA', 'fp'),
    (r'SILVER STAR', 'ESTRELLA DE PLATA', 'f'),
    (r'LAUNCH STAR', 'ANILLO ESTELAR', 'm'),
    (r'MUSHROOM KINGDOM', 'REINO CHAMPIÑÓN', 'm'),
    (r'MUSHROOM HILL', 'COLINA DEL CHAMPIÑÓN', 'f'),
    (r'METRO KINGDOM', 'REINO URBANO', 'm'),
    (r'JUNGLE KINGDOM', 'REINO DE LA JUNGLA', 'm'),
    (r'SAND KINGDOM', 'REINO DE LAS ARENAS', 'm'),
    (r'DIAMOND CITY', 'CIUDAD DIAMANTE', 'f'),
    (r'NEW DONK CITY|NEW DONK', 'NUEVA DONK', 'f'),
    (r'TOAD TOWN', 'VILLA TOAD', 'f'),
    (r'TOSTARENAN', 'SOLTITLECO', None),
    (r'TOSTARENA', 'SOLTITLÁN', None),
    (r'SARASALAND', 'SARASALAND', None),     # SeCaVa 18-nov: la forma conocida, no «Sasaraland» del manual de SML
    (r'CLUB SUGAR', 'CLUB AZÚCAR', 'm'),
    (r'GLITZ PIT', 'ARENA DOJO', 'f'),
    (r'COMET OBSERVATORY', 'PLANETARIUM DEL COMETA', 'm'),
    (r'RAINBOW ROAD', 'SENDA ARCO IRIS', 'f'),
    (r'TUBERÍAS WARP|WARP PIPES', 'TUBERÍAS', 'fp'),
    (r'TUBERÍA WARP|WARP PIPE', 'TUBERÍA', 'f'),
    (r'ZONAS WARP|WARP ZONES', 'ZONAS DE TELETRANSPORTE', 'fp'),
    (r'ZONA WARP|WARP ZONE', 'ZONA DE TELETRANSPORTE', 'f'),
    (r'PROFESOR E\. ?GADD|PROFESSOR E\. ?GADD|PROF\. E\. ?GADD|E\. ?GADD', 'PROFESOR FESOR', 'm'),
    (r'TOADSWORTH', 'MAESTRO KINOPIO', 'm'),
    (r'TOAD CAPITÁN|CAPITÁN TOAD|CAPTAIN TOAD', 'CAPITÁN TOAD', 'm'),
    (r'CABO PARAPLONK|CORPORAL PARAPLONK|PARAPLONK', 'CABO PARATROOPI', 'm'),
    (r'SOLDADO GOOMP|RECLUTA GOOMP|PRIVATE GOOMP|GOOMP', 'RECLUTA GOOMBILÓN', 'm'),
    (r'BOWSER JR\.?', 'BOWSY', 'm'),
    (r'ROSALINA', 'ESTELA', 'f'),
    (r'TIPTRON', 'PAQUIBOT', 'm'),
    (r'JABBLE', 'PINCHITO', 'm'),
    (r'PIANTAS', 'FORESTANOS', 'mp'),
    (r'PIANTA', 'FORESTANO', 'm'),
    (r'RAWK HAWK', 'HAWK HOGAN', 'm'),
    (r'PIRANHA PLANTS', 'PLANTAS PIRAÑA', 'fp'),
    (r'PIRANHA PLANT', 'PLANTA PIRAÑA', 'f'),
    (r'HAMMER BROS\.?', 'HERMANOS MARTILLO', 'mp'),
    (r'HAMMER BRO', 'HERMANO MARTILLO', 'm'),
    (r'BULLET BILLS', 'BILLS BALA', 'mp'),
    (r'BULLET BILL', 'BILL BALA', 'm'),
    (r'KOOPATROL', 'KOOPATRULLERO', 'm'),
    (r'DUPLIGHOST', 'DUPLIFANT', 'm'),
    (r'PHANTO', 'FANTASMÁSCARA', 'f'),
    (r'LUMAS', 'DESTELLOS', 'mp'),
    (r'LUMA', 'DESTELLO', 'm'),
    (r'GOLDEN BANANAS|PLÁTANOS DE ORO', 'PLÁTANOS DE ORO', 'mp'),
    (r'GOLDEN BANANA|PLÁTANO DE ORO', 'PLÁTANO DE ORO', 'm'),
    (r'MAIRO', 'MARIO', None),
    (r'TOADETE', 'TOADETTE', None),
]
ART = {'f': [('el', 'la'), ('del', 'de la'), ('al', 'a la'), ('un', 'una'), ('este', 'esta'), ('ese', 'esa'), ('aquel', 'aquella'), ('nuestro', 'nuestra'), ('vuestro', 'vuestra')],
       'fp': [('los', 'las'), ('unos', 'unas'), ('estos', 'estas'), ('esos', 'esas'), ('nuestros', 'nuestras')],
       'm': [('la', 'el'), ('de la', 'del'), ('a la', 'al'), ('una', 'un'), ('esta', 'este'), ('esa', 'ese'), ('aquella', 'aquel'), ('nuestra', 'nuestro'), ('vuestra', 'vuestro')],
       'mp': [('las', 'los'), ('unas', 'unos'), ('estas', 'estos'), ('esas', 'esos'), ('nuestras', 'nuestros')]}
NO = r'(?<![A-Za-zÁÉÍÓÚÑáéíóúñé])'; NOF = r'(?![A-Za-zÁÉÍÓÚÑáéíóúñé])'


def _glosario():
    """Movimientos, habilidades y objetos de WikiDex (es-ES) y especies/términos de Mario del glosario:
    su forma inglesa en MAYÚSCULAS dentro de un texto castellano es un nombre sin traducir."""
    g = json.load(open('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/glosario.json', encoding='utf-8'))
    out = {}
    for cat in ('movimiento', 'habilidad', 'objeto', 'especie', 'termino'):
        for en, v in g[cat].items():
            es = v if isinstance(v, str) else (v.get('es') or '')
            if isinstance(v, dict) and v.get('tipo') == 'comun':
                continue
            en = (v.get('completo_en') or en) if isinstance(v, dict) and cat == 'especie' else en
            E, S = en.upper(), es.upper()
            if not es or not en or E == S or re.search(r'(^|\s)' + re.escape(E) + r'(\s|$)', S):
                continue
            if cat == 'termino' and v.get('tipo') == 'otro':
                continue
            if ' ' not in en and len(en) < 6:
                continue          # palabras cortas sueltas: ambiguas (WISH, REST…)
            out.setdefault(en.upper(), es.upper())
    # segunda búsqueda (glosario_extra.json: Super Mario Wiki SpaE/Spa y títulos europeos)
    import os
    f = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/glosario_extra.json'
    if os.path.exists(f):
        for en, v in json.load(open(f, encoding='utf-8')).items():
            es = v.get('es') or ''
            E, S = en.upper(), es.upper()
            if es and E != S and not re.search(r'(^|\s)' + re.escape(E) + r'(\s|$)', S) and (' ' in en or len(en) >= 6):
                out.setdefault(E, S)
    return out


G = _glosario()
# formas corregidas a mano (plural del inglés, título que ya lleva «Gran», puntos)
G.update({'GONZALES': 'GONZÁLEZ', 'GREAT GONZALES': 'GRAN GONZÁLEZ', 'ITEM BLOCKS': 'BLOQUES DE INTERROGACIÓN', 'YOSHI COOKIES': 'GALLETAS YOSHI',
          'SNIFITS': 'OLFITIS', 'STAR BITS': 'TROZOS DE ESTRELLA'})
for _k in ('SUPER MARIO BROS', 'MARIO BROS', 'WARIO WARE INC'):
    G.pop(_k, None)
GRX = re.compile(NO + '(' + '|'.join(re.escape(k) for k in sorted(G, key=len, reverse=True)) + ')' + NOF)


def cambiar(s):
    n = 0
    for pat, es, gen in T:
        pat = pat + '|' + re.escape(es)        # también la forma ya castellana: ajusta su artículo
        rx = re.compile(NO + '(' + pat + ')' + NOF)
        if not rx.search(s):
            continue
        s, k = rx.subn('\x00' + es.replace('\\', '\\\\') + '\x01', s); n += k
        if gen:
            for a, b in ART[gen]:
                for A, B in ((a, b), (a.capitalize(), b.capitalize())):
                    s = re.sub(NO + re.escape(A) + r'((?: |\\n|\\l)+)\x00' + re.escape(es), lambda m: B + m.group(1) + '\x00' + es, s)
    s = s.replace('\x00', '').replace('\x01', '')
    s = re.sub(r'(?i)\bcabo (CABO PARATROOPI)', r'\1', s)
    s, k = GRX.subn(lambda m: G[m.group(1)], s)
    return s, n + k


def main():
    fs = sys.argv[1:] or sorted(glob.glob('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/haiku/lote_*_es.json'))
    tot = 0
    for f in fs:
        L = json.load(open(f, encoding='utf-8')); n = 0
        for e in L:
            if e.get('es') and e['es'] != e['en']:     # igual que el inglés a propósito (basura, falsos textos): no se toca
                e['es'], k = cambiar(e['es']); n += k
        json.dump(L, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f.split('/')[-1], n, 'cambios'); tot += n
    print('total', tot)


if __name__ == '__main__':
    main()
