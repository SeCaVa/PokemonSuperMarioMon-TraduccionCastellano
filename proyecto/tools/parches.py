"""Parches fijos sobre la ROM ya insertada (se aplican en cada build).

    python3 -X utf8 tools/parches.py ROM_ES.gba

1. Glifos localizados de la vanilla ES («Lv» → «Nv» 0x34, 0x57-0x59 y los símbolos extra 0x105 {LV_2} y 0x108) en todas las fuentes del hack
   que tienen el glifo inglés. La fuente ES equivalente se busca por la imagen de la «A».
2. Gráficos LZ77 del hack idénticos a la vanilla inglesa y localizados en la vanilla ES (build/graf_pares.json,
   emparejados por orden y tamaño y revisados en mosaico): se copia el comprimido ES a espacio libre
   (desde 0x1F00000) y se reapuntan todos los punteros alineados. Solo si el tamaño descomprimido es igual.
"""
import json, struct
import sys
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones')
from gba import Rom, BYTE
VEN = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/roms/Pokemon - Emerald Version (USA, Europe).gba'
VES = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/roms/Pokemon - Edicion Esmeralda (Spain).gba'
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
            for c in (0x34, 0x57, 0x58, 0x59, 0x105, 0x108):
                g_en = glifo(ven.d, vb, c)
                if glifo(d, hb, c) == g_en and glifo(ves.d, eb, c) != g_en:
                    d[hb + c * G: hb + (c + 1) * G] = glifo(ves.d, eb, c)
                    d[hw + c] = ves.d[ew + c]
                    hechos += 1
                    print('fuente %X: glifo %02X de la ES %X (ancho %d)' % (hb, c, eb, ves.d[ew + c]))
    print(hechos, 'glifos')
    # 1b. Fuentes propias de la expansión (sin equivalente en la vanilla ES) y la estrecha: «Lv» → «Nv» compuesto con
    #     la N y la v de la misma fuente (glifos 0x34 {LV} y 0x105 {LV_2}; ancho en la tabla de +0x8000).
    #     Tablas sacadas del código de DecompressGlyph_* (0x80066E8, 0x80067D0, 0x80068B8): el recuadro de PS, el
    #     equipo y la ficha usan la fuente 0 (0x8F0708).
    sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools')
    from glifos import componer
    for base in (0x8E8508, 0x8F0708, 0x8F8908, 0x929308):
        for c in (0x34, 0x105):
            g, ancho, _ = componer(d, base, [BYTE['N'], BYTE['v']], [1, 0], c)
            d[base + c * G: base + (c + 1) * G] = g
            d[base + 0x8000 + c] = ancho
    print('Nv compuesto en 4 fuentes')
    pos = 0x1F00000
    n = 0
    for p in json.load(open('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/graf_pares.json')):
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
    # 3. Gráficos del hack que son la vanilla inglesa retocada (build/graf_mezcla.json, revisados en mosaico): pieza a
    #    pieza, la que sigue igual que una pieza de texto de la inglesa (en su sitio o movida) se cambia por la
    #    española de esa posición; las piezas propias del hack se quedan.
    sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/github/barrido-traducciones/plantilla_gen3')
    from lz77 import descomprimir, comprimir
    for p in json.load(open('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/graf_mezcla.json')):
        h, e, s = p['hack'], p['ven'], p['ves']
        gh, _ = descomprimir(d, h); ge, _ = descomprimir(ven.d, e); gs, _ = descomprimir(ves.d, s)
        th = [bytes(gh[k:k + 32]) for k in range(0, len(gh), 32)]
        te = [bytes(ge[k:k + 32]) for k in range(0, len(ge), 32)]
        ts = [bytes(gs[k:k + 32]) for k in range(0, len(gs), 32)]
        cuenta = {}
        for t in te: cuenta[t] = cuenta.get(t, 0) + 1
        idx = {t: j for j, t in enumerate(te) if cuenta[t] == 1}
        def pix(t):
            return [(t[i // 2] >> (4 * (i & 1))) & 15 for i in range(64)]

        def junta(p):
            return bytes(p[2 * i] | p[2 * i + 1] << 4 for i in range(32))
        out, cambiadas = [], 0
        for k, t in enumerate(th):
            j = k if k < len(te) and te[k] == t else idx.get(t)
            if j is not None and te[j] != ts[j] and len(set(t)) > 1:
                out.append(ts[j]); cambiadas += 1
            elif k < len(te) and te[k] != ts[k]:
                # pieza retocada por el hack (p. ej. «HP» del equipo con otra columna de borde): píxel a píxel, si
                # coincide con la inglesa en ≥ 75 % se toma la española donde el hack no tocó nada
                ph, pe, ps = pix(t), pix(te[k]), pix(ts[k])
                if sum(a == b for a, b in zip(ph, pe)) >= 48:
                    out.append(junta([c if a == b else a for a, b, c in zip(ph, pe, ps)])); cambiadas += 1
                else:
                    out.append(t)
            else:
                out.append(t)
        blo = comprimir(b''.join(out))
        assert d[pos:pos + len(blo)] == b'\xff' * len(blo), 'espacio libre ocupado'
        d[pos:pos + len(blo)] = blo
        viejo = struct.pack('<I', 0x08000000 + h); nuevo = struct.pack('<I', 0x08000000 + pos)
        sit = 0; k = 0
        while True:
            k = d.find(viejo, k)
            if k == -1: break
            if k % 4 == 0:
                d[k:k + 4] = nuevo; sit += 1
            k += 1
        print('mezcla %X (%s): %d piezas ES → %X (%d punteros)' % (h, p['que'], cambiadas, pos, sit))
        pos = (pos + len(blo) + 3) & ~3
    # 3b. Gráficos (y su mapa) iguales a la vanilla inglesa cuya versión ES tiene otro tamaño u otro mapa: se copian
    #     enteros desde la ES (barrido 11-nov, comprobados en mosaico; sus mapas ya van en graf_pares.json).
    for h, s, que in [(0x1339324, 0xD9BBE4, 'etiqueta de baya: sabores'),
                      (0x1389378, 0xDC8358, 'PokéNav: PERFIL'),
                      (0x3E6FC8, 0xDE47E8, 'rótulos ACEPTABLE/BIEN… +50')]:
        largo = largo_lz(ves.d, s)
        blo = ves.d[s:s + largo]
        assert d[pos:pos + largo] == b'\xff' * largo, 'espacio libre ocupado'
        d[pos:pos + largo] = blo
        viejo = struct.pack('<I', 0x08000000 + h); nuevo = struct.pack('<I', 0x08000000 + pos)
        sit = 0; k = 0
        while True:
            k = d.find(viejo, k)
            if k == -1: break
            if k % 4 == 0:
                d[k:k + 4] = nuevo; sit += 1
            k += 1
        assert sit, 'sin punteros a %X' % h
        print('entero ES %s %X → %X (%d punteros)' % (que, h, pos, sit))
        pos = (pos + largo + 3) & ~3
    # 3c. Gráficos SIN comprimir iguales byte a byte a la vanilla inglesa (capturas 13-nov): teclado de nombres
    #     (botones «lower/UPPER/OTHERS», «BACK», «OK»): hack 0x1390FF8 = EN 0xDD3A04 = ES 0xDD3BBC, mismo orden y
    #     tamaño; solo cambia el tramo +0x280..+0x800. Se copia en su sitio desde la ES.
    for h, e, s, a, b, que in [(0x1390FF8, 0xDD3A04, 0xDD3BBC, 0x280, 0x800, 'teclado de nombres')]:
        assert d[h + a:h + b] == ven.d[e + a:e + b], '%s: el hack ya no es la vanilla inglesa' % que
        d[h + a:h + b] = ves.d[s + a:s + b]
        print('crudo ES %s %X (+%X..+%X)' % (que, h, a, b))
    # 4. Hojas que el hack redibujó con otros colores (tools/rotulos.py): rótulo a rótulo desde la vanilla ES; si el
    #    castellano es más largo, piezas libres de la hoja en lugar del relleno de la barra (se tocan los mapas).
    from rotulos import reescribir, centrar

    def meter(datos, viejo_dir, que):
        nonlocal pos
        blo = comprimir(bytes(datos))
        assert d[pos:pos + len(blo)] == b'\xff' * len(blo), 'espacio libre ocupado'
        d[pos:pos + len(blo)] = blo
        viejo = struct.pack('<I', 0x08000000 + viejo_dir); nuevo = struct.pack('<I', 0x08000000 + pos)
        sit = 0; k = 0
        while True:
            k = d.find(viejo, k)
            if k == -1: break
            if k % 4 == 0:
                d[k:k + 4] = nuevo; sit += 1
            k += 1
        print('  %s %X → %X (%d punteros)' % (que, viejo_dir, pos, sit))
        pos = (pos + len(blo) + 3) & ~3

    for hoja in ROTULOS:
        g = bytearray(descomprimir(d, hoja['hack'])[0])
        ge, gs = descomprimir(ven.d, hoja['ven'])[0], descomprimir(ves.d, hoja['ves'])[0]
        mapas = []
        for a in hoja['mapas']:
            m = descomprimir(d, a)[0]
            mapas.append(list(struct.unpack('<%dH' % (len(m) // 2), m)))
        antes = [list(m) for m in mapas]
        print('rótulos (%s):' % hoja['que'])
        for linea in reescribir(g, ge, gs, mapas, hoja['etiquetas']):
            print('  ' + linea)
        for ini, n, ciclo, centro, trozos in hoja.get('centrar', []):
            # máscara armada con trozos de columnas de rótulos de la vanilla ES: (col, fila, ancho en piezas, x0, x1)
            from rotulos import tira
            mascara = [c for (vc, vf, vw, x0, x1) in trozos for c in tira(gs, 32, vc, vf, vw)[x0:x1]] if trozos else None
            izq = centro[1] if isinstance(centro, tuple) else None
            for linea in centrar(g, mapas, ini, n, ciclo, None if izq is not None else centro, mascara=mascara, izquierda=izq):
                print('  ' + linea)
        meter(g, hoja['hack'], 'hoja')
        for a, m, m0 in zip(hoja['mapas'], mapas, antes):
            if m != m0:
                meter(struct.pack('<%dH' % len(m), *m), a, 'mapa')
    # 5. Pokédex del hack: botones del buscador (hoja propia) y lista («Seen/Own», SELECT/START…), barrido 11-nov
    import dex_botones, dex_lista, dex_pestanas, tattledex, dex_stats, pc_caja, menu_info, estados_combate, iconos_tipo
    pos = dex_botones.aplicar(d, pos)
    pos = dex_lista.aplicar(d, ven.d, ves.d, pos)
    # 6. Ficha de la Pokédex del hack: barra de pestañas (INFO ÁREA CARAC. EVO GRIT. TAM.), capturas 13-nov
    pos = dex_pestanas.aplicar(d, pos)
    # 7. Lista del Tattledex: MENÚ / BUSCAR y el menú de START (VER LA LISTA, IR AL INICIO, IR AL FINAL, CERRAR)
    pos = tattledex.aplicar(d, pos)
    pos = dex_stats.aplicar(d, pos)
    # 8. PC de cajas: pestaña EQUIPO y botón CERRAR CAJA (capturas 13-nov)
    pos = pc_caja.aplicar(d, ven.d, ves.d, pos)
    # 9. menu_info (tipos y TIPO/POTENCIA/PRECISIÓN del estuche de MT), regla menu_info_ingles 13-nov
    pos = menu_info.aplicar(d, ven.d, ves.d, pos)
    # 10. estados de las cajas de combate (BRN → QUE…), captura de SeCaVa 18-nov
    pos = estados_combate.aplicar(d, pos)
    # 11. iconos de tipo y de concurso del resumen (GRS → PLA…), captura y savestate de SeCaVa 18-nov
    pos = iconos_tipo.aplicar(d, pos)
    open(ruta, 'wb').write(d)


# Rótulos redibujados: hoja, su vanilla EN/ES, los mapas que la usan y [(col, fila, ancho) del rótulo en la vanilla,
# primera pieza del rótulo en el hack]. Textos: los de la vanilla ES.
ROTULOS = [
    {'que': 'ficha de CAPTURA', 'hack': 0x1334E0C, 'ven': 0xD97D0C, 'ves': 0xD97CF0,
     'mapas': [0x1335F28, 0x1336534, 0x13360B0, 0x133622C, 0x1336394],
     # PERFIL, HABILIDAD, OBJETO, CINTAS, CARACTER, ESTADO, MOVIMIENTOS, EFECTO, DESCRIPCIÓN. El rótulo 185 (EXP.):
     # la vanilla ES lo corta en «EXPERIENC»; en la barra cabe entero (SeCaVa 25-nov): «EXPERIEN» + C y A de CARACTER
     # + I de EXPERIENC, alineado a la izquierda como CARACTER (x 96) sin romper la onda del fondo
     'centrar': [(185, 3, [188, 189, 190, 191], ('izquierda', 96),
                  [(25, 5, 7, 0, 44), (9, 5, 7, 0, 6), (25, 5, 7, 30, 32), (9, 5, 7, 6, 12)])],
     'etiquetas': [((0, 4, 9), 122), ((16, 4, 9), 149, [149, 150, 151, 152, 224, 225]), ((9, 4, 7), 137), ((25, 4, 7), 153), ((9, 5, 7), 169),
                   ((16, 5, 9), 176), ((0, 6, 9), 192), ((10, 6, 6), 202), ((16, 6, 9), 208)]},
]


if __name__ == '__main__':
    main()
