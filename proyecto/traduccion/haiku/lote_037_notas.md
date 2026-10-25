# Lote 037: notas

Comprobación final: `python3 -X utf8 /home/user/supermariomon/tools/comprobar_lote.py 37` → 0 ERROR, 0 AVISO (19 textos).

## Términos oficiales usados
- DIAMOND CITY → CIUDAD DIAMANTE (terminos_mario.md, glosario.json).
- TOADSWORTH → MAESTRO KINOPIO; TOSTARENA → SOLTITLÁN (terminos_mario.md, glosario.json).
- BULLET BILL → BILL BALA (terminos_mario.md). Ojo: glosario.json lo da como «Bill Bala»; se sigue la forma en mayúsculas de terminos_mario.md.
- PURPLE COINS → MONEDAS MORADAS (terminos_mario.md). glosario.json dice «Moneda morada», pero terminos_mario.md es obligatorio.
- DEPARTMENT STORE → CENTRO COMERCIAL (forma oficial de vanilla: «CENTRO COMERCIAL de CALAGUA», en oficial/lote_oficial.json).
- WONDER CARDS (suelto) → TARJETAS MIST. (forma oficial de tabla en oficial/lote_oficial.json, id 0x3D9164). La forma larga TARJETAS MISTERIOSAS no cabe en el rótulo de 12 caracteres.
- PYORO, DAISY, YOSHI, BOWSER, MARIO: se quedan igual.
- GOLDEN BANANA → «Plátano de oro» (glosario.json), por eso BANANA → plátano.

## Términos dejados en inglés
- KART («un KART»): glosario.json lo tiene con es = null. Sin forma oficial.

## Traducciones dudosas (sin glosario)
- NATURE RESERVE → RESERVA NATURAL: glosario.json lo tiene con es = null. Es un nombre común, no propio.
- gems → gemas: sin entrada de «gems»; se sigue el patrón de «Gema …» en glosario.json.
- match (combate contra la princesa DAISY) → «combate»: interpretación del contexto de batalla.
- princess DAISY → «la princesa DAISY»: en el inglés «princess» va en minúscula, se mantiene así.
- suite → «suite»: préstamo sin traducir.

## Decisiones de forma
- Textos de diálogo (dialogo): escritos como frases seguidas, sin `\n` ni `\l`. Se conservan los `\p` del inglés.
- 0x2C7E0C («I. LOVE. FISHING. SO. MUCH.», 4 `\p`): se mantiene el staccato de cinco cajas («Yo. ADORO. LA / PESCA. MUCHÍSIMO.»).
- 0x2B5B64 (mensaje de depuración): «flag» → «indicador». La ruta ’include/config/overworld.h’ se conserva tal cual.
- 0x35BA41 «Aaaeee. Eee A A!» es una vocalización, no lenguaje: se deja idéntico al inglés.
- 0x2D2D67: «northen» (errata del inglés) → «norte».
- Códigos {COLOR 08} y {COLOR 02} copiados exactos, en el mismo número y orden.

## Fuera de este lote (para revisar)
- En lote_011_es.json (línea 1388) y lote_012_es.json («la PLÁTANO DE ORO», varias líneas): plátano es masculino, debería ser «el PLÁTANO DE ORO». No se ha tocado.
