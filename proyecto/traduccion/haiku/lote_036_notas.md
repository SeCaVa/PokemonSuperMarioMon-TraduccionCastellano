# Lote 036: notas de traducción

Resultado del comprobador: 55 textos, 0 ERROR, 0 AVISO.
Sin campo `sugerencia` en este lote. `id`, `clase`, `en` y el orden no se han tocado.
Comprobado por script: los códigos `{...}` y los `\p` de cada entrada coinciden con el inglés.
Ninguna entrada lleva `"fija": true`: no hay columnas (`{CLEAR_TO}`) ni páginas fijas.

No hay textos con «UNION ROOM» en este lote, así que no se ha usado el término de la Sala Unión. «WIRELESS COMMUNICATION» sí aparece y se trata abajo.

## Términos oficiales usados (de los archivos)

- BATTLE → COMBATE; CHALLENGE → DESAFÍO; BACK → ATRÁS (`{KEY_02}ATRÁS`, como en la vanilla); «The other TRAINER» → «el otro ENTRENADOR»; «Check TRAINER CARD» → «Ver la FICHA de ENTRENADOR».
- WIRELESS COMMUNICATION → COMUNICACIÓN INALÁMBRICA (oficial, 3 veces).
- ROSALINA → ESTELA; CAPTAIN TOAD → CAPITÁN TOAD; TYPE → TIPO; STATIC CAPTURES → CAPTURAS FIJAS (lote_033).
- SUPER MARIO BROS. 3 se queda igual (como en lote_003).
- Decisiones de lotes anteriores: FIRST → PRIMERO (lote_028), MIRROR MODE → MODO ESPEJO (lote_033), DIFFICULTY → DIFICULTAD y NUZLOCKE (lote_034), CHALLENGES → DESAFÍOS (lote_034).
- Tabla «was too dry!» → «demasiado seca!» (vanilla): de ahí «demasiado picante!» (ver dudosos).

## Términos dejados en inglés (no están en ningún archivo)

- Hardy (0x8D8E20): es el nombre de una naturaleza (primera de la tabla, antes de Lonely). Las demás naturalezas se tradujeron en lote_033, pero Hardy no aparece en ningún archivo. No se ha traducido de memoria. Pendiente: poner la forma oficial si se confirma.

## Traducciones sin fuente (genéricas, revisar)

- Hold Effect → EFECTO (0x430AC4): rótulo de objeto; sin término en los archivos. «Efecto al portar» sería demasiado largo para un rótulo.
- Begun → EN CURSO (0xE9865C): estado del desafío; el contexto no es claro. Si es otro estado, cambiarlo.
- EVO LIMIT → LÍMITE EVO (0xE96580): sin término en los archivos. «EVO» se mantiene como en lote_030 («EVOs»).
- 2003 REGIONAL TOURNEY → TORNEO REGIONAL 2003 (0x8E038C): TOURNEY → TORNEO, como en terminos_vanilla (NATIONAL TOURNEY → TORNEO NACIONAL). REGIONAL no está en el glosario.
- WIRELESS COMMUNICATION SYSTEM → SISTEMA de COMUNICACIÓN INALÁMBRICA (0x3D7228, 0x3D8F2C): la forma exacta «SISTEMA de» no aparece en lote_oficial; solo «COMUNICACIÓN INALÁMBRICA» (3 veces). Se usa la forma literal del inglés con el término oficial.
- «1 player needed.» → «Falta 1 jugador.» (0x3D6E44): dos líneas como el inglés. El contexto (partida multijugador) se supone.

## Decisiones dudosas (para revisar)

- TARJETA o FICHA: el lote pide «tarjeta de entrenador». En lote_oficial, la forma mayoritaria es «FICHA de ENTRENADOR» (6 veces, en diálogos). «TARJETA de ENTRENADOR» aparece una sola vez (0x889A5A, «Waiting for the other TRAINER to finish reading your TRAINER CARD»). Se ha usado FICHA. Si se prefiere TARJETA, cambiar en todo el lote (aparece en 0x3D76E4, 0x3D7DD4, 0x3D8394, 0x3DBED8).
- was too spicy! → «demasiado picante!» (0x862504): fragmento que el juego une a un nombre (una baya o un POKéMON). Sigue el patrón de los oficiales «was too dry!» → «demasiado seca!». Sin ¡ inicial porque la apertura no está en este texto. El comprobador no lo marca.
- Feature unavailable! (0x2B5BC1): texto de depuración del código (`include/config/battle.h`), probablemente no visible para el jugador. Se ha traducido «flag» como «indicador». La ruta se mantiene.
- Mirror Mode → MODO ESPEJO en «Solo válido con MODO ESPEJO» y «Solo válido con NUZLOCKE»: se usa «válido» para usable (como en lote_034, «Solo válido con inicial aleatorio»).
- NUZLOCKE en mayúsculas dentro de frases de menú (0xE96C0C, 0xE97A50), como en lote_034. En diálogos, «Nuzlocke» con minúscula (como en lote_028).
- «Challenge mode! Based on challenge romhacks (B. Black, I. Emerald, etc.)»: «romhacks» → «hacks de desafío». Los nombres de los hacks (B. Black, I. Emerald) se mantienen tal cual.
- «Only active if xyz.» (0x141496C, 0x14149A8): «xyz» es un marcador del hack; se mantiene.

## AVISO del comprobador

- Ninguno.
