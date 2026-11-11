"""Juega la ROM por tramos en el emulador sin pantalla (vigía de barrido-traducciones, libmgba) y crea partidas.

    python3 tools/jugar.py PASO FOTOGRAMAS "D H TECLAS" ["D H TECLAS" ...] [--cada N] [--rom es|en]

Cada tramo carga el estado y la partida del tramo anterior (juego/estado.ss, juego/partida.sav), pulsa las teclas
(D y H relativos al tramo, 1 = primer fotograma) y deja juego/PASO.png (última pantalla, ×2) y, con --cada,
juego/PASO_NNNNNNN.png. Siempre sobre copias de la ROM (juego/rom_es.gba, juego/rom_en.gba).
«--rehacer» vuelve al estado de antes de este tramo si se repite el mismo PASO.
"""
import os, shutil, subprocess, sys, glob
from PIL import Image
J = os.environ.get('JUEGO', 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/../../juego/')
VIGIA = os.path.expanduser('~/gbarun2/vigia')
a = sys.argv[1:]
cada = a[a.index('--cada') + 1] if '--cada' in a else None
rom = a[a.index('--rom') + 1] if '--rom' in a else 'es'
args = [x for i, x in enumerate(a) if x not in ('--cada', '--rom') and (i == 0 or a[i - 1] not in ('--cada', '--rom'))]
paso, total, ordenes = args[0], int(args[1]), args[2:]
r = J + 'rom_%s.gba' % rom
if not os.path.exists(r):
    shutil.copy('C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/build/supermariomon_%s.gba' % rom, r)
pre = J + 'h/' + paso
os.makedirs(J + 'h', exist_ok=True)
# historial: guarda el estado de antes del tramo para poder rehacerlo
if os.path.exists(J + 'estado.ss'):
    shutil.copy(J + 'estado.ss', pre + '.antes.ss')
    if os.path.exists(J + 'partida.sav'): shutil.copy(J + 'partida.sav', pre + '.antes.sav')
open(pre + '.guion', 'w').write('\n'.join(ordenes) + '\n')
env = dict(os.environ, GBA_GUARDAR=J + 'nuevo.ss', GBA_SAV_SALIDA=J + 'nuevo.sav', GBA_FOTOS='0', GBA_QUIETA='999999')
if os.path.exists(J + 'estado.ss'): env['GBA_CARGAR'] = J + 'estado.ss'
if os.path.exists(J + 'partida.sav') and os.path.getsize(J + 'partida.sav'): env['GBA_PARTIDA'] = J + 'partida.sav'
if cada: env['GBA_CADA'] = cada
for f in glob.glob(pre + '_*.ppm') + glob.glob(pre + '_*.png'): os.remove(f)
p = subprocess.run([VIGIA, r, pre, str(total), pre + '.guion'], env=env, capture_output=True, text=True)
lineas = [l for l in p.stdout.splitlines() if l.split(' ')[0] in ('CB', 'COMBATE', 'PC', 'CORTE', 'FIN', 'SAV', 'LOG', 'VIG')]
print('\n'.join(lineas[-12:] if not os.environ.get('GBA_VIGILAR') else lineas)); print(p.stderr[-500:])
shutil.move(J + 'nuevo.ss', J + 'estado.ss')
if os.path.exists(J + 'nuevo.sav'): shutil.move(J + 'nuevo.sav', J + 'partida.sav')
for f in sorted(glob.glob(pre + '_*.ppm')):
    im = Image.open(f); im = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
    im.save(f[:-4] + '.png'); os.remove(f)
fin = sorted(glob.glob(pre + '_*.png'))[-1]
shutil.copy(fin, J + paso + '.png'); print('captura', J + paso + '.png')
