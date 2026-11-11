"""Junta capturas de juego/ en una hoja: python3 tools/ver.py p006 p007 … → juego/v.png"""
import sys, os
from PIL import Image
J = os.environ.get('JUEGO', 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/../../juego/')
ims = [Image.open(J + p + '.png') for p in sys.argv[1:]]
n = len(ims); cols = min(3, n); filas = (n + cols - 1) // cols
c = Image.new('RGB', (480 * cols, 320 * filas))
for i, im in enumerate(ims): c.paste(im, (480 * (i % cols), 320 * (i // cols)))
c.save(J + 'v.png')
