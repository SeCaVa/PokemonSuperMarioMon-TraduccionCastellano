# Decisiones de SeCaVa (25-oct)
- CAPTURE(S) → CAPTURA(S): aprobado.
- CAP(S) → GORRA(S): aprobado.
- TATTLEDEX: PENDIENTE (juego de palabras; de momento se deja en inglés).
- ON/OFF en opciones: PENDIENTE (de momento ON/OFF).
- Nombres sin forma oficial: buscar en más fuentes (probablemente existen).
- Cambios de características: «subió mucho» / «bajó mucho» / «subió muchísimo» / «bajó muchísimo». El código pega intensidad + verbo;
  la cadena de intensidad lleva la frase entera y oculta el verbo que añade el código (color 0). Comprobado en emulador.
- Parches de código (tools/codigo.py, tras parches.py; zona 0x1F70000):
  1. Ficha TATTLEDEX sin sufijo « CAPTURA» tras la categoría («Marchador»).
  2. Teclado de mote: «¿Mote de HORMIGOIDE?» (DrawMonTextEntryHeader).
  3. Combate: sufijo tras el nombre: «¡HORMIGOIDE salvaje…!», «¡Bitey enemigo…!», «DEFENSA de HORMIGOIDE salvaje».
  4. Altura y peso en métrico: «1,0 m», «2,2 kg».
  Probados en emulador; anticuelgues con partida en hierba: 0 ERROR.
- Gráficos (tools/parches.py):
  - Mezcla con la vanilla ES pieza a pieza (y píxel a píxel si el hack retocó la pieza): casino, iconos de estado,
    caja PC (parcial), PULSA START, PS del equipo (build/graf_mezcla.json).
  - «Nv» compuesto con la N y la v de cada fuente propia de la expansión (0x8E8508, 0x8F0708, 0x8F8908, 0x929308):
    recuadro de PS, equipo, ficha.
  - Ficha de CAPTURA redibujada por rótulos (tools/rotulos.py) con los textos de la vanilla ES: PERFIL, HABILIDAD,
    OBJETO, CINTAS, CARACTER, ESTADO, EXPERIENC, MOVIMIENTOS, EFECTO, DESCRIPCIÓN; piezas libres nuevas y mapas
    tocados donde el castellano es más largo.
  - Pendiente (arte propio del hack, sin versión oficial): iconos de tipo (NML, FIR, ELC, BUG…), pestañas de la
    TATTLEDEX (INFO AREA STATS EVO CRY SIZE), botones del teclado (lower, BACK, OK), CLOSE BOX, menús del POKéNAV.
