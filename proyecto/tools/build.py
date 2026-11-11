"""Build completa en el PC: junta lotes, inserta, parches, código y barrido completo.

    python -X utf8 tools/build.py [--sin-barrido]

ROM EN = Esmeralda USA + super-mariomon-v1.5.2-Anniversary.bps (CRC32 6B1D4A0F), en build/.
ROMs base en Proyectos/supermariomon/roms/.
"""
import os, subprocess, sys, zlib

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.abspath(os.path.join(P, '..', '..', 'roms'))
B = os.path.abspath(os.path.join(P, '..', '..', '..', 'github', 'barrido-traducciones'))
PY = [sys.executable, '-X', 'utf8']
EN = os.path.join(P, 'build', 'supermariomon_en.gba')
ES = os.path.join(P, 'build', 'supermariomon_es.gba')


def run(args, **kw):
    r = subprocess.run(args, **kw)
    if r.returncode:
        sys.exit('falló: %s' % ' '.join(args))


if not os.path.exists(EN):
    run(PY + [os.path.join(B, 'plantilla_gen3', 'bps.py'), 'aplicar',
              os.path.join(R, 'Pokemon - Emerald Version (USA, Europe).gba'),
              os.path.join(P, '..', 'super-mariomon-v1.5.2-Anniversary.bps'), EN])
assert '%08X' % zlib.crc32(open(EN, 'rb').read()) == '6B1D4A0F', 'ROM EN distinta'
T = os.path.join(P, 'tools')
run(PY + ['-I', os.path.join(T, 'juntar.py')])
run(PY + ['-I', os.path.join(T, 'insertar.py'), EN, os.path.join(P, 'traduccion', 'textos_build.json'),
          os.path.join(P, 'build', 'inventario.json'), ES, '--fijas', os.path.join(P, 'traduccion', 'fijas_build.json'),
          '--anclas', os.path.join(P, 'traduccion', 'anclas.json')])
out = subprocess.run(PY + ['-I', os.path.join(T, 'parches.py'), ES], capture_output=True, text=True, encoding='utf-8')
print('\n'.join(l for l in out.stdout.splitlines() if not l.startswith(('gráfico', 'fuente'))))
if out.returncode:
    print(out.stderr); sys.exit('falló parches.py')
run(PY + [os.path.join(T, 'codigo.py'), ES])
FINAL = os.path.abspath(os.path.join(P, '..', '..', 'privado', 'final.py'))
if os.path.exists(FINAL):
    run(PY + [FINAL, ES])
print('CRC32 %08X' % zlib.crc32(open(ES, 'rb').read()))
if '--sin-barrido' not in sys.argv:
    sal = os.path.join(P, 'build', 'barrido')
    subprocess.run(PY + [os.path.join(B, 'barrido.py'), '--es', ES, '--en', EN,
                         '--vanilla-en', os.path.join(R, 'Pokemon - Emerald Version (USA, Europe).gba'),
                         '--vanilla-es', os.path.join(R, 'Pokemon - Edicion Esmeralda (Spain).gba'),
                         '--otra-vanilla-en', os.path.join(R, 'Pokemon - FireRed Version (USA).gba'),
                         '--otra-vanilla-es', os.path.join(R, 'Pokemon - Edicion Rojo Fuego (Spain).gba'),
                         '--config', os.path.join(P, 'barrido_supermariomon.json'), '--salida', sal],
                   cwd=B, capture_output=True)
    for l in open(os.path.join(sal, 'barrido.md'), encoding='utf-8'):
        if l.startswith('**'):
            print(l.rstrip())
