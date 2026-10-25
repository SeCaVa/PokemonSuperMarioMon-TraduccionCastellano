"""Parches fijos sobre la ROM ya insertada (se aplican en cada build).

    python3 -X utf8 tools/parches.py ROM_ES.gba

1. Glifos localizados de la vanilla ES («Lv» → «Nv» 0x34 y 0x57-0x59) en todas las fuentes del hack
   que tienen el glifo inglés. La fuente ES equivalente se busca por la imagen de la «A».
2. Gráficos LZ77 del hack idénticos a la vanilla inglesa y localizados en la vanilla ES (build/graf_pares.json,
   emparejados por orden y tamaño y revisados en mosaico): se copia el comprimido ES a espacio libre
   (desde 0x1F00000) y se reapuntan todos los punteros alineados. Solo si el tamaño descomprimido es igual.
"""
import json, struct
import sys
sys.path.insert(0, '/home/user/barrido-traducciones')
from gba import Rom, BYTE
VEN = '/home/user/roms/Pokemon - Emerald Version (USA, Europe).gba'
VES = '/home/user/roms/Pokemon - Edicion Esmeralda (Spain).gba'
G = 0x40


def glifo(d, base, c):
    return bytes(d[base + c * G: base + (c + 1) * G])


def largo_lz(d, off):
    tam = d[off + 1] | d[off + 2] << 8 | d[off + 3] << 16
    i, n = off + 4, 0
    while n < tam:
        f = d[i]; i += 1
        for b in range(8):
            if n >= tam: break
            if f & (0x80 >> b):
                x = d[i] << 8 | d[i + 1]; i += 2; n += (x >> 12) + 3
            else:
                i += 1; n += 1
    return i - off


def main():
    ruta = sys.argv[1]
    es = Rom(ruta); d = bytearray(es.d)
    ven, ves = Rom(VEN), Rom(VES)
    hechos = 0
    for vb, vw in ven.fuentes():
        a = glifo(ven.d, vb, BYTE['A'])
        k = ves.d.find(a)
        while k != -1 and (k - BYTE['A'] * G) % 4:
            k = ves.d.find(a, k + 1)
        if k == -1:
            continue
        eb = k - BYTE['A'] * G
        ew = eb + (vw - vb)
        for hb, hw in es.fuentes():
            for c in (0x34, 0x57, 0x58, 0x59):
                g_en = glifo(ven.d, vb, c)
                if glifo(d, hb, c) == g_en and glifo(ves.d, eb, c) != g_en:
                    d[hb + c * G: hb + (c + 1) * G] = glifo(ves.d, eb, c)
                    d[hw + c] = ves.d[ew + c]
                    hechos += 1
                    print('fuente %X: glifo %02X de la ES %X (ancho %d)' % (hb, c, eb, ves.d[ew + c]))
    print(hechos, 'glifos')
    pos = 0x1F00000
    n = 0
    for p in json.load(open('/home/user/supermariomon/build/graf_pares.json')):
        h, e = p['hack'], p['ves']
        th = d[h + 1] | d[h + 2] << 8 | d[h + 3] << 16
        te = ves.d[e + 1] | ves.d[e + 2] << 8 | ves.d[e + 3] << 16
        if th != te:
            print('gráfico %X: tamaño %d en el hack y %d en la ES: a mano' % (h, th, te)); continue
        largo = largo_lz(ves.d, e)
        blo = ves.d[e:e + largo]
        assert d[pos:pos + largo] == b'\xff' * largo, 'espacio libre ocupado'
        d[pos:pos + largo] = blo
        viejo = struct.pack('<I', 0x08000000 + h); nuevo = struct.pack('<I', 0x08000000 + pos)
        k = 0; sit = 0
        while True:
            k = d.find(viejo, k)
            if k == -1: break
            if k % 4 == 0:
                d[k:k + 4] = nuevo; sit += 1
            k += 1
        print('gráfico %X → %X (%d B, %d punteros)' % (h, pos, largo, sit))
        pos = (pos + largo + 3) & ~3; n += 1
    print(n, 'gráficos')
    open(ruta, 'wb').write(d)


if __name__ == '__main__':
    main()
