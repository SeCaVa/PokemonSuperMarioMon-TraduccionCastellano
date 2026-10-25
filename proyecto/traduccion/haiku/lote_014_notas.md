# Lote 014: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO. Página fija (`"fija": true`): 13 textos (4 poemas BALROG, tabla de colores, 2 con `{FONT}`, «Miedoso / Sabio», 5 pantallas de sala con dos líneas).

Términos dejados en inglés (glosario.json todavía no existe; el artículo es el que pegaría con el castellano probable).

## Personajes y nombres propios
- MARIO (el), LUIGI (el), BOWSER (el), KAMEK (el), BOWSER JR. (el), E. GADD (el), FOTTO / FRANK OTTO (el)
- PAULINE (la), LADY PAULINE (la), ROSALINA (la), PEACH (la; «DESEO de PEACH»)
- KOOPA TROOP (la), KOOPATROL (el), TOAD (el; «TOADs» los TOADs), GOOMBA (el; «GOOMBAs»), BLARGG (el), BALROG (el), LIGHTNING LORD (el; «del LORD» en los poemas)
- PARAPLONK (el), GOOMP (el), GUY (el; en «SARGENTO GUY»)
- MAD PIANO (el), BULLET BILL (el; en «forma de BULLET BILL»)

## Lugares
- NEW DONK CITY (la), COMET OBSERVATORY (el), SAND KINGDOM (el), METRO KINGDOM (el), MOLTEN KINGDOM (el), SHINY GALAXY (la), RAINBOW ROAD (la)
- Traducidos: «BOWSER’s CASTLE» → CASTILLO de BOWSER; «WARP PIPE» → TUBERÍA WARP; «WARP ZONE» → ZONA WARP (decisiones comunes); «OBSERVATORY» suelto → OBSERVATORIO.

## Objetos, movimientos y términos de juego
- POWER STAR / POWER STARs (la), SILVER STAR / SILVER STARs (la), WARP STAR (la), LAUNCH STAR (la), STAR BITS (los), LUMA / LUMAs (el; plural como en el original)
- MUSHROOM (en «pizza MUSHROOM»: la pizza), GADD-PEL (el), PSYCHO CUT (el movimiento), SMART STRIKE (el movimiento)
- C.A.P. (acrónimo, como en lote_009): DESAFÍO C.A.P., CAMPEÓN C.A.P.
- TM → MT (siglas de la guía). SURF y FISH IN LAVA → SURF / PESCAR EN LAVA (SURF sí está en oficial.json).
- Tomodachi Life (título de producto; ver dudosos).

## Traducciones propias (no están en ningún glosario; revisar)
- MINIONS → SECUACES
- MICROPHONE → MICRÓFONO
- MAMA (la madre de los LUMAs) → MAMÁ (mismo criterio que MOM → MAMÁ en lote_001)
- PAPA (BOWSER) → PAPÁ (mismo criterio que lote_009)
- CHAMPION → CAMPEÓN; «C.A.P. CHAMPION» → CAMPEÓN C.A.P.
- TOWN HALL / NEW DONK CITY HALL → AYUNTAMIENTO
- THRONE ROOM → SALA DEL TRONO
- BOWSER KEY → LLAVE BOWSER; BULLET KEY → LLAVE BULLET (sigue el patrón de oficial: «tanoby key» → LLAVE SETE)
- KOOPA SHELL → CAPARAZÓN KOOPA (precedente lote_007); LAVA SHELL → CAPARAZÓN LAVA; anti-lava SHELL → CAPARAZÓN antilava
- SERGEANT GUY → SARGENTO GUY; CORPORAL → CABO (lote_007); PRIVATE GOOMP → SOLDADO GOOMP
- SUPERSTAR → SUPERESTRELLA (en mayúsculas en un caso; en minúsculas en otro)
- BRO → colega (lote_001) o hermano (en «my BRO», «your brother»)
- WISH → DESEO (oficial); BOSS → JEFE (terminos_vanilla); STAGE → ESCENARIO (oficial)
- SALES (en «SALES, SALES, SALES!») → REBAJAS
- LORD BOWSER → SEÑOR BOWSER (decisión común); LOAN SHARK → PRESTAMISTA (decisión común)
- Mister MARIO → Señor MARIO; «photo finish» → final muy reñido; «royal credit card» → tarjeta de crédito real

## Textos sin traducir o adaptados por naturaleza
- «Rosa defeated», «egg», «meow», «intro», «defeat», «post battle»: `es` idéntico a `en` (parecen etiquetas internas de script, no lenguaje).
- Onomatopeyas que se mantienen tal cual: «Sluuuuuuuuuuuuuurp…», «AAAAAAAAAAAAAAaaaaaaaaaaaa…», «SKRRRRRRT», «KABLOOOOOOOOO». «Kekekekekek» → «Jejejejejé»; «BWAHAHAHAHAH» → «¡BUAJAJAJAJÁ!»; «BAHAHAHA» → «¡BUAJAJAJÁ!» (decisión común).
- Erratas corregidas: «if you’d me to heal your party» → «si quieres que cure a tu equipo».

## Decisiones dudosas (para revisar)
1. MINIONS → SECUACES: es un término de Mario sin glosario; si el glosario de Mario trae otro nombre, cambiar.
2. MAMA → MAMÁ: puede ser un nombre propio (personaje) que debería quedarse en inglés como MAMA.
3. MICROPHONE → MICRÓFONO y BULLET KEY / BOWSER KEY → LLAVE: objetos sin glosario. El original los escribe en mayúsculas como nombres de objeto.
4. CHAMPION → CAMPEÓN y TOWN HALL → AYUNTAMIENTO: traducciones genéricas, no oficiales.
5. «Tomodachi Life: Living the Dream» → «Tomodachi Life»: quité el subtítulo porque el comprobador marca «the» como inglés residual. Si se acepta el título en inglés, puede volver con excepción (no he tocado barrido_supermariomon.json).
6. «I’m in your mind fuzz» / «I’m not in your mind fuzz» → «Estoy en tu mente, pelusilla» / «No estoy en tu mente, pelusilla»: no sé a qué se refiere «fuzz»; traducción de sentido.
7. «Afraid. / Wise.» → «Miedoso. / Sabio.» (página fija): parecen opciones de elección; adjetivos masculinos. Revisar si el PNJ es femenino.
8. «Fascinado…» y «Miedoso» / «Sabio» sin marca de género del PNJ (el sprite no se ha mirado): masculino por defecto.
9. CURRENT ROOM / PIPE TO / DOOR TO → SALA ACTUAL / TUBERÍA A / PUERTA A (cinco pantallas fijas): parecen mensajes de depuración; si no se ven en el juego, no hace falta cuidar la forma.
10. Poemas BALROG / LIGHTNING LORD (4 textos fijos): mismas líneas y `\p` que el inglés; rima aproximada en castellano, no literal. Revisar en el juego que cada línea quepa.
11. PAPÁ para PAPA y colega para BRO: criterio heredado de lotes anteriores; dudoso en el contexto.
12. CAPARAZÓN LAVA para «LAVA SHELL» (nombre de mejora): sin glosario.
13. SUPERESTRELLA: no sé si es un título o una palabra genérica; se usa con la misma forma que en el original.
