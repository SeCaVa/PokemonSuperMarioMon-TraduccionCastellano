#!/bin/bash
# Build completa: junta lotes → inserta → parches → barrido completo.
set -e
P=/home/user/supermariomon; R=/home/user/roms
python3 -X utf8 -I $P/tools/juntar.py
python3 -X utf8 -I $P/tools/insertar.py $P/build/supermariomon_en.gba $P/traduccion/textos_build.json $P/build/inventario.json $P/build/supermariomon_es.gba --fijas $P/traduccion/fijas_build.json
python3 -X utf8 -I $P/tools/parches.py $P/build/supermariomon_es.gba | grep -v "^gráfico\|^fuente"
python3 -X utf8 $P/tools/codigo.py $P/build/supermariomon_es.gba
cd /home/user/barrido-traducciones
python3 -X utf8 barrido.py --es $P/build/supermariomon_es.gba --en $P/build/supermariomon_en.gba \
  --vanilla-en "$R/Pokemon - Emerald Version (USA, Europe).gba" --vanilla-es "$R/Pokemon - Edicion Esmeralda (Spain).gba" \
  --otra-vanilla-en "$R/Pokemon - FireRed Version (USA).gba" --otra-vanilla-es "$R/Pokemon - Edicion Rojo Fuego (Spain).gba" \
  --config $P/barrido_supermariomon.json --salida $P/build/barrido >/dev/null 2>&1 || true
sed -n '/^\*\*/p' $P/build/barrido/barrido.md
python3 -c "import zlib;print('CRC32 %08X' % zlib.crc32(open('$P/build/supermariomon_es.gba','rb').read()))"
