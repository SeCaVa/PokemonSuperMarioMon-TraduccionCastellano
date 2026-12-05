"""Parches de código y punteros sueltos sobre la ROM castellana (tras insertar.py y parches.py).

    python3 tools/codigo.py build/supermariomon_es.gba

Zona propia: 0x1F70000-0x1F7FFFF (libre en la inglesa). Cada parche comprueba que los bytes originales son los
esperados antes de tocarlos, para no romper nada si cambia la versión del hack.
"""
import struct, sys
from keystone import Ks, KS_ARCH_ARM, KS_MODE_THUMB
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
sys.path.insert(0, 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools')
from insertar import encode

ZONA = 0x1F70000
ks = Ks(KS_ARCH_ARM, KS_MODE_THUMB)


def asm(codigo, dir_):
    b, _ = ks.asm(codigo, 0x08000000 + dir_)
    b = bytes(b)
    # la GBA es ARMv4T: solo Thumb-1. keystone mete Thumb-2 (add.w…) sin avisar: se rechaza todo lo de 32 bits
    # salvo bl (los literales del final no son instrucciones: se para en el primer «bx» de salida no seguido de código)
    for i in Cs(CS_ARCH_ARM, CS_MODE_THUMB).disasm(b, 0x08000000 + dir_):
        if i.size == 4 and i.mnemonic != 'bl':
            raise ValueError('instrucción Thumb-2 en %X: %s %s' % (i.address, i.mnemonic, i.op_str))
    return b


def main():
    ruta = sys.argv[1]
    d = bytearray(open(ruta, 'rb').read())
    pos = [ZONA]

    def poner(b, alinear=4):
        p = (pos[0] + alinear - 1) // alinear * alinear
        assert d[p:p + len(b)] == b'\xff' * len(b), 'zona de código ocupada en %X' % p
        d[p:p + len(b)] = b
        pos[0] = p + len(b)
        return p

    def esperar(dir_, hexa):
        assert d[dir_:dir_ + len(hexa) // 2].hex() == hexa, 'bytes inesperados en %X: %s' % (dir_, d[dir_:dir_ + len(hexa) // 2].hex())

    # 1. Ficha de la TATTLEDEX: el código pega « CAPTURE» tras la categoría («Marchador CAPTURA»): sin sufijo.
    #    (El mismo texto se usa en otra pantalla por 0x191DA0: solo se cambia este puntero.)
    vacio = poner(b'\xff')
    struct.pack_into('<I', d, 0x212FA0, 0x08000000 + vacio)
    # 1b. El hack usa como cadena vacía (puntero en 0x8C2E68) el byte bajo FF del puntero 0x08326EFF guardado en
    #     0x8C2874; al reapuntar ese texto el byte cambia (barrido cadena_vacia). Se le da su propia cadena vacía.
    assert struct.unpack_from('<I', d, 0x8C2E68)[0] == 0x088C2874
    struct.pack_into('<I', d, 0x8C2E68, 0x08000000 + vacio)

    # 2. Teclado de mote (DrawMonTextEntryHeader, 0x10F044): el motor copia la especie y pega detrás el título
    #    («HORMIGOIDE: ¿qué mote?»). Ahora: «¿Mote de » + especie + «?».
    #    0x10F056-0x10F06F: adds r1,r0,#0 / add r0,sp,#0xc / bl StringCopy / … / bl StringAppendN(buf, título, 15)
    esperar(0x10F056, '011c03a8f9f655ff2868144940180068816803a80f22f9f680ff')
    pre = poner(encode('¿Mote de '), 1)
    post = poner(encode('?'), 1)
    func = (pos[0] + 3) // 4 * 4
    rutina = asm('''
        push {r4, r5, lr}
        mov r4, r0
        mov r5, r1
        ldr r1, =0x%08X
        ldr r3, =0x08008F09
        bl llamar
        mov r0, r4
        mov r1, r5
        movs r2, #15
        ldr r3, =0x08008F71
        bl llamar
        mov r0, r4
        ldr r1, =0x%08X
        movs r2, #15
        ldr r3, =0x08008F71
        bl llamar
        pop {r4, r5}
        pop {r0}
        bx r0
    llamar:
        bx r3
    ''' % (0x08000000 + pre, 0x08000000 + post), func)
    assert poner(rutina) == func
    # llamada: bl a un «bx r3» que ya existe en la ROM (0x3C7EF4) con r3 = rutina
    assert d[0x3C7EF4:0x3C7EF6] == b'\x18\x47'
    nuevo = asm('adds r1, r0, #0; add r0, sp, #0xc; ldr r3, [pc, #12]; bl 0x083C7EF4; b 0x0810F070', 0x10F056)
    nuevo += b'\x00\x46' * ((0x10F068 - 0x10F056 - len(nuevo)) // 2)          # nop (mov r0, r0)
    nuevo += struct.pack('<I', 0x08000000 + func + 1) + b'\x00\x46\x00\x46'
    assert len(nuevo) == 0x10F070 - 0x10F056
    d[0x10F056:0x10F070] = nuevo

    # 3. Combate: el código pone «Wild »/«Foe » DELANTE del nombre («¡Salvaje HORMIGOIDE…!»). En castellano va
    #    detrás: «¡HORMIGOIDE salvaje…!». Los prefijos pasan a ser un marcador de un byte que el castellano no usa
    #    (Œ = salvaje, Ï = enemigo) y tres ganchos lo quitan y añaden el sufijo tras el nombre:
    #    T: cola común de 4 casos en BattleStringExpandPlaceholders (0x18C8F8: GetBattlerNick → copia de sp)
    #    A: otro caso (0x18CC58: StringGetEnd10(sp) → copia de sp)
    #    B: ExpandBattleTextBuffPlaceholders (0x18D1B6: StringAppend(r5, sp))
    #    En T y A el destino es r8 + r6 (índice): el marcador queda en dst[r6 - 1].
    MW, MF = 0x10, 0x0C
    m_w = poner(bytes([MW, 0xFF]), 1)
    m_f = poner(bytes([MF, 0xFF]), 1)
    s_w = poner(encode(' salvaje'), 1)
    s_f = poner(encode(' enemigo'), 1)
    for lit, viejo, nuevo_ in [(0x18C7E4, 0x08862467, m_w), (0x18C834, 0x08862467, m_w), (0x18C88C, 0x08862467, m_w),
                              (0x18C8DC, 0x08862467, m_w), (0x18CC30, 0x08862467, m_w), (0x18D1C0, 0x08862467, m_w),
                              (0x18C7E8, 0x0886246D, m_f), (0x18C838, 0x0886246D, m_f), (0x18C890, 0x0886246D, m_f),
                              (0x18C8E0, 0x0886246D, m_f), (0x18CC34, 0x0886246D, m_f), (0x18D190, 0x0886246D, m_f)]:
        # insertar.py ya los reapuntó a «Salvaje »/«Enemigo »: se comprueba en la inglesa
        assert struct.unpack_from('<I', open('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/supermariomon_en.gba', 'rb').read(lit + 4)[lit:], 0)[0] == viejo
        struct.pack_into('<I', d, lit, 0x08000000 + nuevo_)
    arreglo = '''
        cmp r6, #0
        beq fin
        mov r0, r8
        adds r0, r0, r6
        subs r0, #1
        ldrb r1, [r0]
        ldr r2, =0x%08X
        cmp r1, #0x%02X
        beq quitar
        ldr r2, =0x%08X
        cmp r1, #0x%02X
        bne fin
    quitar:
        subs r6, #1
        mov r0, sp
        adds r1, r2, #0
        movs r2, #12
        ldr r3, =0x08008F71
        bl llamar
    fin:
        mov r4, sp
        ldr r0, =0x0818CEFF
        bx r0
    llamar:
        bx r3
    ''' % (0x08000000 + s_w, MW, 0x08000000 + s_f, MF)
    ganchos = {}
    # T
    esperar(0x18C8F8, '6946fff753fc6c46')
    f = (pos[0] + 3) // 4 * 4
    assert poner(asm('mov r1, sp\nldr r3, =0x0818C1A5\nbl llamar\n' + arreglo, f)) == f
    ganchos[0x18C8F8] = f
    # A
    esperar(0x18CC58, '68467cf627f96c46')
    f = (pos[0] + 3) // 4 * 4
    assert poner(asm('mov r0, sp\nldr r3, =0x08008EAD\nbl llamar\n' + arreglo, f)) == f
    ganchos[0x18CC58] = f
    for sitio, f in ganchos.items():        # ldr r3, [pc, #0] / bx r3 / .word f|1 (sitio alineado a 4)
        assert sitio % 4 == 0
        d[sitio:sitio + 8] = bytes.fromhex('004b1847') + struct.pack('<I', 0x08000000 + f + 1)
    # B
    esperar(0x18D1B6, '281c69467bf6b5febae0')
    f = (pos[0] + 3) // 4 * 4
    assert poner(asm('''
        adds r0, r5, #0
    buscar:
        ldrb r1, [r0]
        cmp r1, #0xff
        beq final
        adds r0, #1
        b buscar
    final:
        cmp r0, r5
        beq normal
        subs r0, #1
        ldrb r1, [r0]
        ldr r2, =0x%08X
        cmp r1, #0x%02X
        beq quitar
        ldr r2, =0x%08X
        cmp r1, #0x%02X
        bne normal
    quitar:
        movs r1, #0xff
        strb r1, [r0]
        push {r2}
        adds r0, r5, #0
        add r1, sp, #4
        ldr r3, =0x08008F29
        bl llamar
        pop {r1}
        adds r0, r5, #0
        ldr r3, =0x08008F29
        bl llamar
        b salir
    normal:
        adds r0, r5, #0
        mov r1, sp
        ldr r3, =0x08008F29
        bl llamar
    salir:
        ldr r0, =0x0818D337
        bx r0
    llamar:
        bx r3
    ''' % (0x08000000 + s_w, MW, 0x08000000 + s_f, MF), f)) == f
    # 0x18D1B6: ldr r3, [pc, #4] / bx r3 / nop / .word f|1 (en 0x18D1BC)
    d[0x18D1B6:0x18D1C0] = bytes.fromhex('014b18470046') + struct.pack('<I', 0x08000000 + f + 1)

    # 4. Ficha de la TATTLEDEX: altura y peso en métrico («0,7 m», «6,9 kg») en vez de pies y libras.
    #    PrintMonHeight 0x1404B4C(dm, x, y) y PrintMonWeight 0x1404C58(hg, x, y): salto en la entrada a una rutina
    #    nueva. Funciones del hack: __udivsi3 0x140E680, __umodsi3 0x140E760, ConvertIntToDecimalStringN 0x140E450,
    #    imprimir en la ficha 0x140468C(texto, x, y). Alineado a la derecha con CLEAR_TO como el original
    #    (borde derecho a 45 px: «{CLEAR_TO 0C}10’03”»). Cifras 6 px, coma 3, espacio 3, m/k/g 6.
    def metrico(unidad, borde):
        uni = list(encode(' ' + unidad)[:-1])
        ancho_fijo = 3 + 6 + sum(3 if c == 0 else 6 for c in uni)
        guardar = ''.join('movs r1, #0x%02X\nstrb r1, [r0, #%d]\n' % (c, 2 + i) for i, c in enumerate(uni))
        f = (pos[0] + 3) // 4 * 4
        codigo = '''
            push {r4, r5, r6, r7, lr}
            sub sp, #20
            mov r4, r1
            mov r5, r2
            mov r6, r0
            ldr r0, =0x0940E681
            mov ip, r0
            mov r0, r6
            movs r1, #10
            bl llamar
            mov r7, r0
            ldr r0, =0x0940E761
            mov ip, r0
            mov r0, r6
            movs r1, #10
            bl llamar
            mov r6, r0
            ldr r0, =0x0940E451
            mov ip, r0
            mov r0, sp
            adds r0, #3
            mov r1, r7
            movs r2, #0
            movs r3, #4
            bl llamar
            movs r1, #0xB8
            strb r1, [r0]
            adds r1, r6, #0
            adds r1, #0xA1
            strb r1, [r0, #1]
            %s
            movs r1, #0xFF
            strb r1, [r0, #%d]
            mov r1, sp
            adds r1, #3
            subs r0, r0, r1
            movs r1, #6
            muls r0, r1, r0
            movs r1, #%d
            subs r0, r1, r0
            subs r0, #%d
            mov r1, sp
            strb r0, [r1, #2]
            movs r0, #0xFC
            strb r0, [r1]
            movs r0, #0x13
            strb r0, [r1, #1]
            ldr r0, =0x0940468D
            mov ip, r0
            mov r0, sp
            mov r1, r4
            mov r2, r5
            bl llamar
            add sp, #20
            pop {r4, r5, r6, r7}
            pop {r0}
            bx r0
        llamar:
            bx ip
        ''' % (guardar, 2 + len(uni), borde, ancho_fijo)
        assert poner(asm(codigo, f)) == f
        return f
    esperar(0x1404B4C, 'f0b54f464646c0b4')
    esperar(0x1404C58, 'f0b557464e464546')
    for entrada, f in ((0x1404B4C, metrico('m', 45)), (0x1404C58, metrico('kg', 48))):
        d[entrada:entrada + 8] = bytes.fromhex('004b1847') + struct.pack('<I', 0x08000000 + f + 1)

    # 5. Cartel de habilidad (expansion, 0x982F4): el código pega «’s» a mano tras el nombre
    #    («Pidgeotto’s Vista Lince»). Ahora solo cierra la cadena: movs r0,#0xFF / strb r0,[r1] / b 0x0809830C.
    esperar(0x982F4, 'b42008700131cd2a04d0e72a02d0e72008700131')
    d[0x982F4:0x982FA] = bytes.fromhex('ff20087008e0')

    # 6. Cambio de estadística (ChangeStatBuffs): el motor escribe en gBattleTextBuff2 [adverbio][verbo]
    #    («sharply » 0xD1/0xD3 o «drastically »/«severely » 0x1F8/0x1F9 + «rose!»/«fell!» 0xD2/0xD4). En castellano
    #    el verbo va delante: las ramas de dos y tres niveles escriben UNA pieza («subió mucho», «bajó muchísimo»)
    #    y cierran el búfer (FF en el byte 4), como Esmeralda ES; el «¡…!» lo ponen las plantillas 0x861A43…
    #    Antes la pieza llevaba «!» y un color 0 para tapar el verbo repetido (barrido stat_concatenado, 30-nov).
    #    Bajada: el «cmp r5,sb(-3)» de 5 instrucciones pasa a «cmp r5,r2(-2)» (r5 ≠ -2 ahí: equivale) y deja sitio
    #    a «movs r4,#3; b» hacia el cierre «adds r4,#1; … strb FF» de 0x72ED4. Subida: el «cmp r2,#2» de 0x72F98
    #    sobra (los flags del de 0x72F86 siguen valiendo tras el bne) y deja el mismo sitio; cierre en 0x72FBA.
    esperar(0x72EA6, '0ae0')
    esperar(0x72EAC, '494608060016854204dc5f70f9209870dc700424')
    d[0x72EA6:0x72EA8] = asm('b 0x08072EB8', 0x72EA6)
    b = asm('cmp r5, r2; bgt 0x08072EC0; strb r7, [r3, #1]; movs r0, #0xf9; strb r0, [r3, #2]; strb r4, [r3, #3];'
            'movs r4, #3; b 0x08072ED4', 0x72EAC) + b'\xc0\x46\xc0\x46'
    assert len(b) == 20
    d[0x72EAC:0x72EC0] = b
    esperar(0x72ED4, '0134e118ff200870')
    esperar(0x72F92, '07e0')
    esperar(0x72F98, '022a04dd5d70f8209870dc700424')
    d[0x72F92:0x72F94] = asm('b 0x08072FA2', 0x72F92)
    b = asm('ble 0x08072FA6; strb r5, [r3, #1]; movs r0, #0xf8; strb r0, [r3, #2]; strb r4, [r3, #3];'
            'movs r4, #3; b 0x08072FBA', 0x72F98)
    assert len(b) == 14
    d[0x72F98:0x72FA6] = b
    esperar(0x72FBA, '0134e118ff200870')

    # 7. GetBerryCountString (0x100150): pega nombre + espacio + «BAYAS»/«BAYA» («2 Aranja BAYAS», barrido
    #    orden_baya, como Monomyth v0.2). Ahora «BAYA(S)» + espacio + nombre: mismos literales (0x100170 plural,
    #    0x100174 singular), misma regla (cuenta > 1), StringCopy 0x08008F08; r5 guarda el nombre.
    esperar(0x100150, '10b5074c012a00d8064c08f7d5fe002101700130211c08f7cffe10bc01bc0047')
    b = asm('push {r4, r5, lr}; adds r5, r1, #0; ldr r4, [pc, #0x18]; cmp r2, #1; bhi 0x0810015C;'
            'ldr r4, [pc, #0x18]; adds r1, r4, #0; bl 0x08008F08; movs r1, #0; strb r1, [r0]; adds r0, #1;'
            'adds r1, r5, #0; bl 0x08008F08; pop {r4, r5, pc}', 0x100150)
    assert b[:14].hex() == '30b50d1c064c012a00d8064c211c' and len(b) == 32, b.hex()
    d[0x100150:0x100170] = b

    # 8. Ventana de guardar (0xC7374): el hack pinta el lugar en x=0 y «v1.5.2» alineado a la derecha en 112 px
    #    (x = 82). 38 lugares en castellano pasan de 82 px y se pisan («CRUCERO de DAIS», jugadores 5-dic). Si el
    #    nombre no cabe, se pinta con la fuente estrecha (7, la de los carteles de lugar). GetStringWidth 0x0800613C,
    #    AddTextPrinterParameterized 0x08004730; el gancho deja r0-r3, sb, r8 y la pila como el original.
    esperar(0xC7374, '38780095ff21894601910021884602910121321c00233df7d1f9')
    func = (pos[0] + 3) // 4 * 4
    rutina = asm('''
        mov r4, lr
        movs r0, #1
        adds r1, r6, #0
        movs r2, #0
        ldr r3, =0x0800613D
        bl llamar
        movs r1, #1
        cmp r0, #82
        ble cabe
        movs r1, #7
    cabe:
        str r5, [sp]
        movs r2, #0xff
        mov sb, r2
        str r2, [sp, #4]
        movs r2, #0
        mov r8, r2
        str r2, [sp, #8]
        ldrb r0, [r7]
        adds r2, r6, #0
        movs r3, #0
        bx r4
    llamar:
        bx r3
    ''', func)
    assert poner(rutina) == func
    nuevo = asm('ldr r3, [pc, #4]; bl 0x083C7EF4; b 0x080C738A', 0xC7374)
    assert len(nuevo) == 8
    nuevo += struct.pack('<I', 0x08000000 + func + 1)
    nuevo += b'\x00\x46' * ((0xC738A - 0xC7374 - len(nuevo)) // 2)
    assert len(nuevo) == 0xC738A - 0xC7374
    d[0xC7374:0xC738A] = nuevo

    open(ruta, 'wb').write(d)
    print('código: parches aplicados, zona %X-%X' % (ZONA, pos[0]))


if __name__ == '__main__':
    main()
