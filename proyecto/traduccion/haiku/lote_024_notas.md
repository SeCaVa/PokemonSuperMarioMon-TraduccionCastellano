# Lote 024: notas

250 textos. Comprobación final: 0 ERROR, 2 AVISO (los dos de 0x820000, ver abajo).

## Términos dejados en inglés (sin entrada en ningún archivo, o marcados como pendientes)
- STARBAG (especie; en glosario.json aparece como «pendiente», sin nombre en castellano), GHOSTMOUSE (igual)
- TOADY (tabla de especies). glosario.json da «Magikoopa», pero la propia entrada dice «valor sorprendente… comprobar en el artículo». No lo usé: queda en inglés hasta confirmarlo.
- FRANK (personaje; pendiente en glosario)
- COMMANDER (tabla con MARIO, BOWSER, QUEST BOOK…). En glosario solo hay «comun» sin traducción, y la habilidad «Commander» = Comandar no encaja aquí. Sentido incierto.
- COURSE (tabla con NORMAL, VERSUS, GO). Sin traducción en glosario y sentido incierto (¿CURSO? ¿CIRCUITO? ¿PISTA?).
- WARIO WARE INC. (marca; pendiente en glosario). Lo dejo como nombre de marca.
- DIAMOND ACADEMY (lugar; pendiente en glosario y no hay ACADEMIA en ningún archivo)
- LIST-END (valor de fin de lista; parece interno, sin traducir)
- Símbolos y restos gráficos: «F F ì», «V V x», «F F …  ÁË», «F F  \l» y la cadena de 0x820000 son símbolos, no lenguaje; es = en.

## Traducciones tomadas de glosario o de oficial/vanilla
- COINS → MONEDAS (decisión común); CAP → GORRA, CAPS → GORRAS (decisión común); CAPTURE → CAPTURA; QUEST BOOK → LIBRO DE MISIONES (decisiones comunes)
- Pokémon en descripciones (en minúscula en el inglés): «captura»/«capturas», y BUG → BICHO (oficial, easychat): «captura tipo bicho»
- Berry (minúscula en el inglés dentro de las descripciones): «baya»/«bayas» en minúscula. Custap Berry → baya Chiri (glosario: Baya Chiri). Cheri → Zreza (glosario: Baya Zreza; en el inglés solo aparece «Cheri»).
- TM → MT (siglas): MT11 HOJA MÁGICA, MT48 LLANTO FALSO, MT38 PALIZA, MT43 DESQUITE, MT50 ESTOICISMO, MT56 SALMUERA, MT61 CAMBIAFUERZA, MT62 CAMBIADEFENSA, MT63 CAMBIAVELOCIDAD, MT97 CUERNO CERTERO (glosario movimiento).
- Movimientos de combate y de equipo: nombres del glosario (movimiento y termino). Ej.: AQUA TAIL → ACUA COLA, PSYCHIC FANGS → PSICOCOLMILLO, STEEL BEAM → METALÁSER, SEED BOMB → BOMBA GERMEN, DRACO METEOR → COMETA DRACO. Nota: lote_017 los dejó en inglés porque no estaban en oficial/vanilla; aquí sí están en glosario.json.
- MUSHROOM → CHAMPIÑÓN (glosario; la nota añade «or Champi»). MUSHROOM HILL → COLINA DEL CHAMPIÑÓN (terminos_mario). YOSHI EGG → HUEVO de YOSHI (glosario).
- DEPARTMENT STORE → CENTRO COMERCIAL. Lo indica la guía, pero no aparece en terminos_vanilla.json (ni en oficial.json). Confirmar.
- Personajes y especies del glosario: THWIMP → PIEDRA PICUDA, BABY YOSHI → BEBÉ YOSHI, BABY PENGUIN → PINGÜINITO, FIGHTER FLY → RECLUTA ZZZ, SHROOBLET → MINI SHROOB, TWIRLIP → GIRAFLOR, SNOOZORB → DORBILÓN, MINI-YUX → MINI-CENTINELA X, LIL SPARKY → CHISPITINA, ROSALINA → ESTELA, CAPTAIN TOAD → CAPITÁN TOAD, PAULINE/LUIGI/PEACH/DAISY/WARIO/BOWSER/DONKEY KONG/MARIO/WALUIGI sin cambio (terminos_mario).
- Lugares: GLITZ PIT → ARENA DOJO, CLUB SUGAR → CLUB AZÚCAR, DAY CARE → GUARDERÍA (vanilla), ASHLEY’S HOUSE → CASA de ASHLEY (regla del posesivo).
- Menús con sugerencia de la vanilla: EXIT → SALIR (2 entradas), SELL → VENDER, INFO → INFO., SLOTS → TRAGAPERRAS, ROULETTE → RULETA, Left/Right → Izquierda/Derecha, GO → ADELANTE, NORMAL, VERSUS, {PK}RS → {PK}RUS (la sugerencia escribe «POKéRUS» en texto; se conserva el código {PK}).
- Stats: Health → PS (siglas de la guía), Attack → Ataque, Defense → Defensa, Speed → Velocidad (vanilla: ATAQUE, DEFENSA, VELOCIDAD).
- Tabla vanilla: DAY CARE → GUARDERÍA; ROSALINA → ESTELA (terminos_mario).

## Decisiones dudosas (para revisar)
- Palabras genéricas sin entrada en ningún archivo, traducidas por sentido (no son nombres propios): Middle → Centro; DOWNTOWN → CENTRO; SUBURBS → AFUERAS; POCKETS → BOLSILLOS; SINGLES → INDIVIDUAL; DOUBLES → DOBLES; GAMBLE → APOSTAR; TILE 1-4 → LOSETA 1-4; KOOPAs/GOOMBAs → KOOPAS/GOOMBAS (plural).
- Menús y mensajes genéricos sin glosario: Go Solo → Ir solo; Go Together → Ir juntos; Inspect Party → Ver equipo; Inspect Bag → Ver mochila; Send Coins → Enviar monedas; Send CAP / Send CAP 10x → Enviar GORRA / Enviar GORRA 10x; Fully Heal Party → Curar equipo entero; Heal randomly → Curar al azar; Heal entire party → Curar al equipo; Convert COINS → Convertir MONEDAS; Raise party to lvl cap → Subir equipo a Nv. máx.; Check Quest Listings → Ver lista de misiones; Check Available Rewards → Ver recompensas; More Information → Más información; Special Attack → Ataque Esp.; Special Defense → Defensa Esp.
- P. COINS → P. MONEDAS: no sé qué significa «P.» en el hack; lo dejo como en el inglés.
- Unidades: inch/inches → pulgada/pulgadas, foot/feet → pie/pies, pound(s) → libra(s), lb y cm/kg sin cambio, centimeter(s) → centímetro(s), meter(s) → metro(s), kilogram(s) → kilogramo(s). Las variantes en unidades imperiales (en la descripción «over 20») no pueden convertirse a métricas aquí: si el juego las muestra, revisar la cifra.
- Descripciones de bayas: cada entrada es una línea. Algunas frases siguen en líneas que no están en este lote (por ejemplo las cuatro «A mysterious Berry. It is rumored to», y «A Berry from an ancient era…», «The Berry is blue on the outside, but…»). Las líneas se tradujeron por pares visibles en el lote. Repetí la misma traducción en las cuatro líneas de «A mysterious Berry…». Revisar en el juego.
- Las dos descripciones «A huge Berry, with some over 20…» (imperial) y «…over half a meter…» (métrica) se tradujeron ambas; la imperial depende de la unidad que se inserte después.
- Erratas del inglés: «rythmically» → «rítmicamente» (en «estallan al ritmo si se manejan mal»).
- Shop: se quitaron los dobles espacios de alineación del inglés (LIL SPARKY, SNOOZORB, VIRUS, Heal randomly, Heal entire party) porque el barrido los marca como AVISO. Las columnas quedan con un espacio.
- Music Id → ID música: («ID de canción/música» no está en ningún archivo; es una etiqueta de la pantalla de depuración, no un nombre de canción).
- LIST-END y COURSE: ver arriba (sin traducir).

## AVISO que no se arreglan
- 0x820000 (dialogo): cadena de caracteres gráficos (espacios, V, i, S, Ò) que es idéntica al inglés. El barrido avisa de doble espacio y de línea de 3102 px; el original tiene lo mismo. Su campo es es igual que en, y la entrada lleva "fija": true para que el reparto de líneas no la toque.
