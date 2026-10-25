#!/bin/bash
# avanzar.sh PASO N_PULSACIONES [TECLA] [INTERVALO]: pulsa TECLA (A) N veces cada INTERVALO (60) fotogramas y hace hoja de capturas
P=$1; N=$2; K=${3:-A}; I=${4:-60}
G=""; for i in $(seq 0 $((N-1))); do s=$((I+i*I)); G="$G \"$s $((s+3)) $K\""; done
cd /home/user/supermariomon && eval python3 tools/jugar.py $P $(( (N+1)*I )) $G --cada $I > /dev/null
python3 - "$P" <<'PY'
import glob,sys,os
from PIL import Image
J=os.environ.get('JUEGO','/home/user/supermariomon/juego/')
fs=sorted(glob.glob(J+'h/%s_*.png'%sys.argv[1]))
ims=[Image.open(f).resize((240,160)) for f in fs]; c=Image.new('RGB',(240*4,160*((len(ims)+3)//4)))
for i,im in enumerate(ims): c.paste(im,(240*(i%4),160*(i//4)))
c.save(J+'v.png'); print(len(fs),'capturas')
PY
