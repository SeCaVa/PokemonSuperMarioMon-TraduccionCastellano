"""Posición del jugador en juego/estado.ss: mapa (grupo.número), x, y. Esmeralda/expansion: gSaveBlock1Ptr 0x03004BCC en SuperMarioMon."""
import struct, os, sys
J = os.environ.get('JUEGO', 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/../../juego/')
s = open(sys.argv[1] if len(sys.argv) > 1 else J + 'estado.ss', 'rb').read()
IW, EW = 0x19000, 0x21000
p = struct.unpack_from('<I', s, IW + 0x4BCC)[0]
o = EW + (p - 0x02000000)
x, y = struct.unpack_from('<hh', s, o)
grupo, num = s[o + 4], s[o + 5]
print('sb1 %08X  mapa %d.%d  x %d  y %d' % (p, grupo, num, x, y))
