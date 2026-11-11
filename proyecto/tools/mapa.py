"""Mapa de colisiones del mapa actual (juego/estado.ss): '#' bloqueado, '.' libre, 'P' jugador, '~' otra altura.
SuperMarioMon: gBackupMapLayout 0x03004C00 (ancho, alto, puntero; borde de 7), gSaveBlock1Ptr 0x03004BCC."""
import struct, os, sys
J = os.environ.get('JUEGO', 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/../../juego/')
s = open(J + 'estado.ss', 'rb').read(); IW, EW = 0x19000, 0x21000
w, h, p = struct.unpack_from('<iiI', s, IW + 0x4C00)
m = struct.unpack_from('<%dH' % (w * h), s, EW + p - 0x02000000)
sb = struct.unpack_from('<I', s, IW + 0x4BCC)[0] - 0x02000000
x, y = struct.unpack_from('<hh', s, EW + sb); g, n = s[EW + sb + 4], s[EW + sb + 5]
print('mapa %d.%d  jugador x=%d y=%d  (tamaño %dx%d)' % (g, n, x, y, w - 15, h - 15))
print('    ' + ''.join(str(i % 10) for i in range(w - 14)))
for j in range(6, h - 6):
    fila = ''
    for i in range(6, w - 7):
        v = m[j * w + i]
        c = '#' if (v >> 10) & 3 else '.'
        if (i - 7, j - 7) == (x, y): c = 'P'
        fila += c
    print('%3d %s' % (j - 7, fila))
