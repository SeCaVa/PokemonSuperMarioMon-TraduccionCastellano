"""Inserta las traducciones en una copia de la ROM inglesa.

    python -X utf8 tools/insertar.py ROM_EN.gba textos.json inventario.json SALIDA.gba [--fijas fijas.json] [--libre 0x1500000]

- Texto con puntero: se escribe en espacio libre y se reapuntan todos sus sitios; el inglés no se borra.
- Texto sin puntero: en su sitio, solo si cabe en el largo del inglés (con su FF).
- fijas.json: {"tabla": [base, paso, largo_max, {indice: "texto"}]} para nombres de celda fija.
Cada sitio se comprueba antes de escribir (debe apuntar al texto inglés).
"""
import json, re, struct, sys
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones')
from gba import CHARS, CAMPO, FC, decode

BYTE = {v: k for k, v in CHARS.items()}
CAMPO_INV = {v: k for k, v in CAMPO.items()}
FC_INV = {v[0]: (k, v[1]) for k, v in FC.items()}
TOK = re.compile(r'\{[^}]*\}|\\[nlp]|.', re.S)


def encode(texto):
    out = bytearray()
    for t in TOK.findall(texto):
        if t == '\\n': out.append(0xFE)
        elif t == '\\l': out.append(0xFA)
        elif t == '\\p': out.append(0xFB)
        elif t in BYTE: out.append(BYTE[t])
        elif t.startswith('{'):
            body = t[1:-1]
            name, *args = body.split(' ')
            if name in CAMPO_INV: out += bytes([0xFD, CAMPO_INV[name]])
            elif re.fullmatch(r'PH_[0-9A-F]{2}', name): out += bytes([0xFD, int(name[3:], 16)])
            elif re.fullmatch(r'(DYN|KEY|EXTRA)_[0-9A-F]{2}', name):
                out += bytes([{'DYN': 0xF7, 'KEY': 0xF8, 'EXTRA': 0xF9}[name.split('_')[0]], int(name[-2:], 16)])
            elif name in FC_INV:
                code, n = FC_INV[name]
                if len(args) != n: raise ValueError('argumentos de %s: %r' % (name, t))
                out += bytes([0xFC, code] + [int(a, 16) for a in args])
            elif re.fullmatch(r'FC_[0-9A-F]{2}', name): out += bytes([0xFC, int(name[3:], 16)])
            elif re.fullmatch(r'[0-9A-F]{2}', name): out.append(int(name, 16))
            else: raise ValueError('código desconocido %r' % t)
        else:
            raise ValueError('carácter sin glifo %r en %r' % (t, texto))
    return bytes(out) + b'\xff'


def main():
    a = sys.argv[1:]
    rom_en, textos, inv, salida = a[:4]
    libre = int(a[a.index('--libre') + 1], 16) if '--libre' in a else 0x1500000
    d = bytearray(open(rom_en, 'rb').read())
    sitios = {e['id']: e['sitios'] for e in json.load(open(inv, encoding='utf-8'))}
    # traduccion/sitios_extra.json (13-nov): sitios de guion que el inventario no vio; se suman
    import os
    se = os.path.join(os.path.dirname(os.path.abspath(textos)), 'sitios_extra.json')
    if os.path.exists(se):
        for k, v in json.load(open(se, encoding='utf-8')).items():
            if not k.startswith('_'): sitios[k] = list(dict.fromkeys(sitios.get(k, []) + v))
    pos = libre
    n_reub = n_sitio = 0
    errores = []
    for e in json.load(open(textos, encoding='utf-8')):
        if not e.get('es') or e['es'] == e['en']:
            continue          # sin traducir o igual que el inglés (basura, nombres): no se copia
        off = int(e['id'], 16)
        orig, largo = decode(d, off)
        if orig != e['en']:
            errores.append('%s: el inglés de la ROM no coincide' % e['id']); continue
        try:
            b = encode(e['es'])
        except ValueError as x:
            errores.append('%s: %s' % (e['id'], x)); continue
        ss = [int(s, 16) for s in (sitios.get(e['id']) or e.get('sitios', []))]
        ss = [s for s in ss if struct.unpack_from('<I', d, s)[0] == 0x08000000 + off]
        if ss:
            if d[pos:pos + len(b)] != b'\xff' * len(b):
                errores.append('espacio libre ocupado en %X' % pos); break
            d[pos:pos + len(b)] = b
            for s in ss: struct.pack_into('<I', d, s, 0x08000000 + pos)
            pos += len(b); n_reub += 1
        elif len(b) <= largo:
            d[off:off + len(b)] = b; n_sitio += 1
        else:
            errores.append('%s: sin puntero y no cabe (%d > %d)' % (e['id'], len(b), largo))
    if '--fijas' in a:
        for tabla, (base, paso, mx, ents) in ((k, v) for k, v in json.load(open(a[a.index('--fijas') + 1], encoding='utf-8')).items() if not k.startswith('_')):
            for i, t in ents.items():
                b = encode(t)
                if len(b) > mx: errores.append('%s[%s] %r: %d > %d' % (tabla, i, t, len(b), mx)); continue
                o = base + int(i) * paso
                d[o:o + mx] = b + b'\x00' * (mx - len(b))
        # "sitio": {"0xDIR": "texto"}: nombres sueltos en datos (sin puntero), solo si caben en el inglés
        for o, t in json.load(open(a[a.index('--fijas') + 1], encoding='utf-8')).get('_sitio', {}).items():
            o = int(o, 16); b = encode(t); _, largo = decode(d, o)
            if len(b) > largo: errores.append('sitio %X %r: %d > %d' % (o, t, len(b), largo)); continue
            d[o:o + len(b)] = b
    if '--anclas' in a:
        # traduccion/anclas.json (barrido 11-nov): "_vetar" = sitios que NO son punteros a texto (datos LZ77, sonido…)
        # o literales que el código usa de base de tabla: vuelven al inglés. "_ancla" = {"0xTEXTO": ["es", max_bytes]}:
        # esos textos de base de tabla se traducen en su sitio, sin pasar del hueco de la celda.
        an = json.load(open(a[a.index('--anclas') + 1], encoding='utf-8'))
        en = open(rom_en, 'rb').read()
        for s in an.get('_vetar', []):
            s = int(s, 16); d[s:s + 4] = en[s:s + 4]
        for o, (t, mx) in an.get('_ancla', {}).items():
            o = int(o, 16); b = encode(t)
            if len(b) > mx: errores.append('ancla %X %r: %d > %d' % (o, t, len(b), mx)); continue
            d[o:o + len(b)] = b
    open(salida, 'wb').write(d)
    print('reubicados %d, en su sitio %d, espacio usado %X-%X (%d KB)' % (n_reub, n_sitio, libre, pos, (pos - libre) // 1024))
    for x in errores[:50]: print('ERROR', x)
    print(len(errores), 'errores')
    sys.exit(1 if errores else 0)


if __name__ == '__main__':
    main()
