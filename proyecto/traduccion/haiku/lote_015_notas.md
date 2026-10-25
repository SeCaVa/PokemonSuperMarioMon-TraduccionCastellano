# Lote 015: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO.

Términos dejados en inglés (glosario de Mario todavía no existe; artículo = el que pegaría en castellano).

## Personajes (nombres propios de Mario)
- MARIO, LUIGI, BOWSER JR., JUNIOR, PEACH (sin artículo cuando va suelto: «MARIO», «PEACH»)
- KAMEK (el), WARIO, WALUIGI, DRY BONES (el), TOAD (el; «el primer TOAD de 1-2»), GOOMBA (una; «una GOOMBA»)
- PARAPLONK (el; «CABO PARAPLONK»), GOOMP («SOLDADO GOOMP»), SARGENTO GUY (el)
- E. GADD («PROFESOR E. GADD»), MR. L → «SR. L» (convención de lote_008), MORTON (la errata MORTN se corrige)
- La PRINCESA PEACH: «PRINCESS» → PRINCESA (guía), PEACH en inglés.
- Rangos y títulos traducidos como en lotes anteriores: CORPORAL → CABO, PRIVATE → SOLDADO, SERGEANT → SARGENTO, CHAMPION → CAMPEÓN, MASTER → MAESTRO.
- «GREEN LIGHTNING» (apodo) → RELÁMPAGO VERDE. Dudoso: no está en ningún glosario.

## Lugares
- MUSHROOM HILL, MUSHROOM KINGDOM (el), TOAD TOWN, RAINBOW ROAD (sin artículo, según la preposición: «a/en/de»; «del MUSHROOM KINGDOM»).
- Arenas del MUSHROOM HILL (GROUND, CASTLE, CITY, LAVA, CHAMPION): traducidas como ARENA TIERRA / ARENA CASTILLO / ARENA CIUDAD / ARENA LAVA / ARENA CAMPEÓN; «CHAMPION’S ROOM» → SALA del CAMPEÓN. Dudoso: nombres propios del hack, no en glosario. La etiqueta de castillo del menú se escribe «MUSHROOM HILL-ARENA CASTILLO» sin espacios para no pasar del búfer de 31 bytes.
- BUBBLES (la cerradura tiene forma de BUBBLES): dejado en inglés.
- ROOM → SALA; PIPE → TUBERÍA; DOOR → PUERTA (solo en los paneles CURRENT ROOM y en «Cuatro salas te esperan»).

## Objetos y sistema de juego
- POWER STAR(S) (las): dejado en inglés.
- BOTTLE CAP(s) y GOLD BOTTLE CAP: dejados en inglés (nombre de objeto no en glosario). Única excepción: «sus GORRAS» en 0x371834, por la decisión común CAP(S) → GORRA(S). Revisar si debe unificarse.
- LAVA DROP (la), BULLET KEY (la), BUBBLE KEY (la), EMERGENCY PIZZA STASH, HAMMER (tu HAMMER): dejados en inglés.
- BULLET BILL(S) (los), BLASTER(S) (los), BULLET BILL BLASTERS: dejados en inglés.
- GOOD ROD → CAÑA BUENA (oficial de objeto).
- IV, PC, C.A.P.: siglas en inglés.

## Traducciones decididas (dudosas, para revisar)
- LURE(S) → CEBO(S) (como en lote_005; no está en oficial.json). MAX LURES → «CEBOS MÁX.» (abreviatura de oficial: MAX → MÁX.).
- INDIVIDUAL VALUES → VALORES INDIVIDUALES (no está en oficial.json). IV se deja como sigla.
- ESCAPE («puedes ESCAPAR de vuelta a esta zona de descanso») → ESCAPAR en mayúsculas, sin nombre oficial. Revisar si es un comando con nombre propio.
- FORTUNE TELLER → VIDENTE (rótulo y frase). El texto inglés usa «he»: se mantiene masculino.
- HALL OF FAME → HALL de la FAMA; ELITE FOUR → ALTO MANDO (oficiales).
- MUSHROOM MUNCHING (insulto de Junior, «este MUSHROOM MUNCHING-») → COMESETAS (juego de palabras con MUSHROOM; dudoso).
- battle shop → tienda de combate. TM shop → tienda de MT (TM → MT según la guía). snack shop → tienda de tentempiés (snack → tentempié, lote_001).
- NERD → FRIKI. Tag → pilla-pilla. «’it’» → «el pilla».
- Onomatopeyas: WAHAHAHA → ¡WAJAJAJAJÁ! (un tramo más que WAHAHA, según el ejemplo de la guía); WAHAHAHAHA → ¡WAJAJAJAJAJÁ!; HAHAHAHAHA → ¡JAJAJAJAJÁ!; BAHAHA → ¡BUAJAJAJÁ! (guía); Gahahaha → ¡Gajajajá!; Kehehe → ¡Jejejé! (lote_005); Womp womp → Bu, bu; WAHOO → ¡YUJÚ!.
- Cifras y datos: «10 CEBOS MÁX.», «20 horas», «las 8 POWER STARS», «7 POWER STARS».
- Género del jugador: no se marca (p. ej. «Me han derrotado», «Pase lo que pase»).
- Pronombre plural: «vosotros/habéis» en los diálogos dirigidos a MARIO y LUIGI juntos (tuteo de plural, España).

## Erratas del inglés y texto intencionado
- LORD BEWSR → SEÑOR BOWSER; MORTN → MORTON (corregido, guía).
- POWER STARs (0x36D3F7) → POWER STARS.
- Evri1 arownd me is a posr… (0x36C202): el personaje escribe mal a propósito. Se imitan las faltas en castellano («Tod0s», «farsant3s», «nadi3», «tont0»). Revisar si hace falta.
- MAAAAAAAAAARIO (0x3716C4) y WAHOO se respetan en la forma (estiramientos y grito).

## Páginas fijas (fija: true, 27 textos)
- 24 paneles «SALA ACTUAL: … / PUERTA A: … / TUBERÍA A: …» (dos líneas, mismos \n que el inglés).
- 0x36BCA7 «POR SUPUESTO / MI FRANK» (dos líneas).
- 0x36D1C2 (cartel «MUSHROOM HILL - donde se reúnen los fuertes») y 0x36D1EB (nota de la VIDENTE): mismas líneas que el inglés.
- Los textos con {FONT 00}/{FONT 01} conservan su \n porque el comprobador no reparte líneas en ellos.
