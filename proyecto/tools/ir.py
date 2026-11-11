"""Mueve al jugador tile a tile: python3 tools/ir.py R3 D1 L2 U4 … (R/L/U/D + número). Para si se bloquea."""
import subprocess, sys, os, struct
T = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/tools/'
J = os.environ.get('JUEGO', 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/../../juego/')
D = {'R': 'RIGHT', 'L': 'LEFT', 'U': 'UP', 'D': 'DOWN'}
def pos():
    s = open(J + 'estado.ss', 'rb').read(); IW, EW = 0x19000, 0x21000
    sb = struct.unpack_from('<I', s, IW + 0x4BCC)[0] - 0x02000000
    x, y = struct.unpack_from('<hh', s, EW + sb); return x, y, s[EW + sb + 4], s[EW + sb + 5]
for paso in sys.argv[1:]:
    d, n = paso[0], int(paso[1:])
    for _ in range(n):
        x0 = pos()
        ok = False
        for intento in range(3):
            subprocess.run([sys.executable, T + 'jugar.py', 'mov', '24', '1 16 %s' % D[d]], capture_output=True)
            p = pos()
            if p[:2] != x0[:2] or p[2:] != x0[2:]:
                ok = True; break
        if not ok:
            print('bloqueado en', p); sys.exit(1)
        if p[2:] != x0[2:]:
            print('cambio de mapa', p); sys.exit(0)
print('posición', pos())
