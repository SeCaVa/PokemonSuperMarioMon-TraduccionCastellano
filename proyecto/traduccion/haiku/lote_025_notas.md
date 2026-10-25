# Lote 025: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO.

## Términos dejados en inglés (sin glosario; artículo = el que pegaría)
- PLAYING (tabla EasyChat, sin sugerencia ni glosario).
- STAR (tabla EasyChat, sin sugerencia; en glosario «STAR» no tiene forma castellana).
- STAR LEADERS (glosario: «STAR LEADER», pendiente).
- OwO (emoticono; se deja igual que el inglés).
- CLOUD CAP (lugar, pendiente en glosario; mismo criterio que lote_010).
- KONG KAPITAL (lugar, pendiente).
- MAIN STREET (lugar, pendiente; igual que en lotes 007).
- JUNGLE VILLAGE (lugar, pendiente; igual que en lote_011).
- SHINY GALAXY (lugar, pendiente; igual que en lote_014).
- GLITTERING CAVE (lugar, pendiente; igual que en lotes 001 y 008).
- NATURE RESERVE (sin glosario; igual que en lote_011).
- BANANA TEMPLE, GREEN HILL ZONE (lugares sin glosario; GREEN HILL ZONE es referencia a Sonic).
- UNDERGROUND (dentro de «M. 1 UNDERGROUND», igual que «VILLA TOAD UNDERGROUND»).
- TATTLEDEX (la guía fija el nombre; pendiente en glosario).
- Simple (habilidad; glosario: «Simple»).

## Traducciones tomadas de glosario u oficial
- MARIO (sin artículo), CAPTAIN TOAD → CAPITÁN TOAD, PEACH, BOWSER, DAISY, ASHLEY, RIVAL (vanilla), E. GADD → PROFESOR FESOR (terminos_mario).
- COLINA DEL CHAMPIÑÓN (MUSHROOM HILL), PLANETARIUM DEL COMETA (COMET OBSERVATORY), ARENA DOJO (GLITZ PIT), SOLTITLÁN (TOSTARENA), NUEVA DONK (NEW DONK CITY), SENDA ARCO IRIS (RAINBOW ROAD), CIUDAD DIAMANTE (DIAMOND CITY), VILLA TOAD (TOAD TOWN), DESIERTO (sugerencia).
- MOVIMIENTOS (glosario/oficial, en mayúsculas): VIENTO AFÍN (Tailwind), CONJURO (Lucky Chant), ZONA EXTRAÑA (Wonder Room), ZONA MÁGICA (Magic Room), RESERVA (Stockpile), PÚAS (Spikes), PÚAS TÓXICAS, GRAVEDAD (Gravity), TELEQUINESIS (Telekinesis), CAÍDA LIBRE (Sky Drop), CEPO (Snap Trap), GOLPE MORDAZA (Throat Chop), ATADURA (Bind), MOFA (Taunt), TORMENTO (Torment), RABIA (Grudge), CAPA MÁGICA (Magic Coat), VELO SAGRADO (Safeguard), ESCUPIR (Spit Up), TRAGAR (Swallow), MOV. ESPEJO (Mirror Move, oficial), FUEGO (FIRE, easychat).
- Stats: ATAQUE, DEFENSA, VELOCIDAD (vanilla); PS (HP); DEF. ESP. (sugerencia).
- Decisiones comunes: CAPTURE(S) → CAPTURA(S), CAP(S) → GORRA(S), TRAINER → ENTRENADOR, E. GADD → PROFESOR FESOR.
- Tabla EasyChat (0x82EDE9 a 0x8324AD): se usa la sugerencia (palabra oficial del Esmeralda ES en la misma casilla).

## Decisiones dudosas (revisar en pantalla)
- Tabla EasyChat: varias sugerencias no casan con el sentido inglés y se usaron igual, porque son la palabra oficial de la casilla: ME→TÍA, HE→BEBÉ, HE’S→ÉL, MR.→CHICA, TO ME→SR., MY→SRA., WE→ELLAS, AN→NECESITO, OK?→ADORAMOS, SO→CREO, IT→PODRÁS, ON→LLEGAN, AS→PRÉSTAME, TO→PODRÍAS, OF→QUIERO, AT→HAY, IN→CREAS, OH→¡BUAAA!, OH?→ALGUNAS, EH?→¡MMM!, UM→BASTA, AM→PARTES, UP→SÍ, MC→PRESENTADOR. En oficial.json (por clave inglesa) salen otras palabras (p. ej. me→NINGUNA, an→TENER, so→CORRIDO). Confirmar en el menú EasyChat del juego qué casilla corresponde.
- «Foe» (etiqueta): la sugerencia dice «amigo» y es contradictoria; se usa «Enemigo». «Ally» con sugerencia «enemigo» también es contradictoria; se usa «Aliado». Longitud: «Enemigo» (7) frente a «Foe» (3). Si la etiqueta no cabe en la batalla, valorar «Rival» o una abreviatura.
- «Foe » (prefijo con espacio, 0x86246D): «Enemigo » (sugerencia «enemigo»). «Wild » → «Salvaje » (prefijo sin glosario).
- «Use next CAPTURE?» → «¿Usar otra CAPTURA?» (tabla; «otra» por «next»).
- «Pokémon’s held items» (0x862EA3) → «objetos equipados de las CAPTURAS» (Pokémon = CAPTURA). «held items» → «objetos equipados» no está en glosario.
- «frostbite» → «congelación» (estado; no está en glosario).
- «got frostbite» → «ha sufrido congelación» (consistente con el resto del bloque).
- «Gotcha!» → «¡Lo tengo!» (interjección; EasyChat «gotcha» = HAZTE no encaja aquí).
- «whited out» → «se ha desmayado» (sin glosario).
- «Poison Spikes» (texto del hack) → «PÚAS TÓXICAS» (glosario: Toxic Spikes).
- «Sp. Atk» → «ATQ. ESP.» y «Sp. Def» → «DEF. ESP.» (la segunda viene de sugerencia; la primera por analogía).
- «Speed» → «VELOCIDAD» (vanilla; más larga que el inglés: 5 → 9 letras, revisar en la tabla de estadísticas).
- «SONIC» en mayúsculas como el hack. Glosario da «Sonic»; se mantiene el estilo del hack.
- Lugares con nombre sin glosario: CASTLE → CASTILLO (criterio de lotes anteriores), GARDEN(S) → JARDÍN(ES): JARDINES del CASTILLO (CASTLE GARDENS). CASTLE REST AREA → DESCANSO del CASTILLO (acortado para la tabla de lugares).
- PEAK y APEX → CIMA (sin glosario): CIMA de SENDA ARCO IRIS (RAINBOW ROAD PEAK), CIMA de SOLTITLÁN (TOSTARENA APEX).
- TOWER → TORRE (easychat «tower»): TORRE de SOLTITLÁN (TOSTARENA TOWER; el nombre completo sigue pendiente en glosario).
- SEWER(S) → ALCANTARILLA(S) (glosario easychat «sewers»): ALCANTARILLA de VILLA TOAD, ALCANTARILLAS de NUEVA DONK (NEW DONK SEWERS, pendiente en glosario).
- CRUISER → CRUCERO (sin glosario): CRUCERO de DAISY.
- «W. 1 UNDERGROUND» → «M. 1 UNDERGROUND» (W. = World → M. = Mundo). «B. CASTLE 1F/2F» → «B. CASTILLO 1P/2P» (1F → 1P, planta).
- Posesivos: PEACH’S CASTLE → CASTILLO de PEACH; BOWSER’S CASTLE → CASTILLO de BOWSER; MARIO’s PAD → CASA de MARIO (igual que en lote_002); ASHLEY’S HOUSE → CASA de ASHLEY.
- «E. GADD’s» (suelto, 0x862702) → «PROFESOR FESOR», sin «de», porque va detrás de «PC de»: «{PH_39} ha sido enviado al PC de {PH_27}.» con «someone’s» → «alguien».
- Sugerencias de combate con «POKéMON» (0x8607F4, 0x86080C, 0x86082D, 0x860845, 0x860B2F, 0x8622F6): se quitó el genérico («de {PH_..}»; «ha sacado a {PH_00}»), porque en el hack el genérico es CAPTURA.
- «The Mirror Move failed!» → «¡El MOV. ESPEJO ha fallado!» (oficial; el glosario da «Espejo»).
- «Magic Room» / «Wonder Room» en el texto de descripción («bizarre area»): se tradujo como «zona extraña» en la descripción y ZONA MÁGICA / ZONA EXTRAÑA solo en el nombre del movimiento.
- Diálogo con «¡…!» partido en dos cajas (0x862BBF, 0x862C06): cada caja con su propio signo, para que el comprobador no marque signos desemparejados.
- Símbolos sueltos (0x848120, 0x85F0B4, 0x85F0CC, 0x85F100): «es» idéntico a «en».
- Mismo número de \p que el inglés en todas las entradas. Los \n de diálogo y combate se quitan donde el reparto los rehace; los de tabla se mantienen.
