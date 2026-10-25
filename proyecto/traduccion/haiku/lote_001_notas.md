# Lote 001: notas

Términos dejados en inglés (glosario.json todavía no existe; artículo = el que pegaría con el castellano probable).

## Personajes sin glosario (dejados en inglés)
- SCOTT (el), PENNY (la), ROXANNE (la), BRAWLY (el), NORMAN (el), KIRA (la; sin sugerencia, nombre sin traducir), GREAT GONZALES (el)
- DEVON (empresa; «de DEVON»), Jerry (sin artículo, apodo), LUIGI (el), MARIO (el), ROSALINA (la), LUMA (el)
- Nota: BRAWLY, ROXANNE, NORMAN, SCOTT, PENNY y DEVON son nombres de la Esmeralda; si el oficial ES los traduce, cambiar.

## Lugares sin glosario (dejados en inglés)
- CYCLING ROAD (el), DIAMOND ACADEMY (la), GLITZ PIT (el), NEW DONK CITY (la), NEW DONK CITY PITS (las), TOAD TOWN (el), TOAD TOWN UNDERGROUND (el)
- MUSHROOM KINGDOM (el), MUSHROOM HILL (la), COMET OBSERVATORY (el), GLITTERING CAVE (la)
- BATTLE SALON (el): sin glosario; posible SALÓN BATALLA (encaja con SALA BATALLA y FRENTE BATALLA).

## Objetos, sistema y títulos de juego sin glosario (dejados en inglés)
- BATTLE FACTORY (la), BATTLE PIKE (el), DOME ACE (el), REEL TIME (el), Vs. Recorder (el), EXPLORER PACK (el)
- BATTLE PIT y PIT (el): dejados en inglés; PYRAMID se traduce como PIRÁMIDE. Puede que PIT sea otro nombre de la pirámide: revisar (en 148-149, 186-187 y 188-196 aparece PIT).
- POWER STAR (la / las): dejado en inglés, según lote_002.

## Traducciones decididas (dudosas)
- CAPTURE(S) → CAPTURA(S). En este lote el inglés alterna CAPTURE y POKéMON en las mismas cajas: cada uno se tradujo como aparece (CAPTURA / POKéMON). Revisar si debe unificarse a CAPTURA.
- POKéDEX: el inglés dice POKéDEX (no TATTLEDEX) en 11, 12 y 44. Se traduce POKéDEX tal cual. Revisar frente a la guía (la Pokédex es la TATTLEDEX).
- TEAM AQUA → EQUIPO AQUA: sin glosario ni sugerencia (nombre de Rubí/Zafiro en castellano, de memoria). Confirmar.
- STRUGGLE → COMBATE (oficial de movimiento; en 166 queda raro, pero es el oficial).
- REST (menú) → DESCANSO (oficial de movimiento, 144).
- POKéCENTER → CENTRO POKéMON (34, 85, 222). Oficial «center=CENTRO».
- FACTORY HEAD → JEFA DE LA FÁBRICA (209-211). Dudoso.
- BATTLE QUEST → MISIÓN BATALLA (144), por QUEST → MISIÓN de lote_002.
- SINGLE BATTLE / DOUBLE BATTLE / MULTI BATTLE → COMBATE INDIVIDUAL / COMBATE DOBLE / COMBATE MÚLTIPLE; LINK MULTI BATTLE → COMBATE MÚLTIPLE POR ENLACE (98-112). Dudoso, sin glosario.
- BATTLE TOWER → TORRE BATALLA; BATTLE PYRAMID → PIRÁMIDE BATALLA; BATTLE FRONTIER → FRENTE BATALLA (oficial de lugar); BATTLE ROOM → SALA BATALLA (oficial).
- RUNNING SHOES → ZAPATILLAS DE CORRER (16-17). Dudoso, sin glosario.
- BIKE → BICI; MACH BIKE → BICI CARRERA (oficial). «+ Control Pad» → «Control +» (49). Dudoso.
- SLOTS → TRAGAPERRAS; ANTIDOTES → ANTÍDOTOS; ASHES → CENIZAS; snack → tentempié. Sin glosario.
- POKé DOLL → POKé MUÑECO (oficial), y «CYNDAQUIL DOLL» → MUÑECO CYNDAQUIL (217). POKéMUÑECOS en el cartel de la planta (57): viene de la sugerencia.
- GREAT BALL → SUPERBALL (74), oficial de objeto.
- EGGS{STR_VAR_1} ineligible → «Los HUEVOS{STR_VAR_1} participar.» (94-97, 146-147). Es el patrón oficial de textos.json: {STR_VAR_1} aporta la forma «no pueden».
- SKITTY (62): la sugerencia pone DELCATTY («¿Delmiau?»), pero el inglés dice SKITTY y el oficial es SKITTY. Se usa SKITTY y «¿Miaau?».
- Personajes con sugerencia (oficial de vanilla ES): WALLY → BLASCO (7, 8, 80), WATTSON → ERICO (9), BRENDAN → BRUNO (11, 13), MAY → AURA (42), STEVEN → MÁXIMO (24), PROF. BIRCH → PROF. ABEDUL, MR. BRINEY → SR. ARENQUE, DAD → PAPÁ (46). MOM → MAMÁ (sin sugerencia).
- Género del jugador: se evita marcarlo en 16, 33, 154 y 210, y en las frases con «explorador» (146-147). En 98 y 100 «quedará descalificado» pasa a «tu desafío quedará descalificado».
- Género de {STR_VAR_1}/{STR_VAR_2}: se asume masculino (objeto o POKéMON). 59, 60 y 249 usan «un {STR_VAR_1}»; 41 y 43 usan «Nuestro/ese {STR_VAR_1}»; en 118-143 «un {STR_VAR_2}». Si {STR_VAR_1} es femenino (p. ej. POWER STAR), corregir.
- 40: «MARIO ha examinado más de cerca el mapa del MUSHROOM KINGDOM» (el mapa del MUSHROOM KINGDOM, por lote_002).

## Textos de página fija (fija: true)
- 57 cartel de pisos de la tienda. Mismas líneas y espacios que el inglés (la sugerencia usa 5 espacios).
- 116 cartel «BATTLE FRONTIER RANKING HALL». Línea 1 reducida a «HALL del FRENTE BATALLA» para que quepa.
- 223 tabla de intercambio. Los códigos {CLEAR_TO} son los del inglés (no se cambian valores); las etiquetas se ajustan a esas columnas: «Objeto deseado», «Objeto cambiado», P. AMARILLA, PARTE AZUL, PIEDRA AGUA, etc.

## Entradas no lingüísticas o con prefijo de códigos
- 0, 1, 2, 3, 4, 5 (símbolos y basura): es idéntico a en.
- 230 LUIGI y 248 Jerry: nombres; es idéntico a en.
- 81 y 83: el prefijo de códigos corrupto (« Ô (FúËÌÁÁ» y «(     ñpúË{KEY_E4}úËÔ {SUPER_ER}qúËÌÉÁ») se copia tal cual antes del texto.

## AVISO que queda
- «SaveBlock2» (224): aviso «palabras pegadas». Es el nombre técnico igual que en el inglés; no se traduce.
