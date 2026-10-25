# Notas del lote 013 (250 textos)

Comprobación final: 0 ERROR, 0 AVISO (`comprobar_lote.py 13`).

## Términos dejados en inglés (sin glosario de Mario todavía)

Nombres propios y términos de Mario, en MAYÚSCULAS como en el original:
MARIO, LUIGI, PAULINE, BOWSER (dentro de «SEÑOR BOWSER»), DONKEY KONG, DK, CRANKY KONG,
KONG/KONGs (especie de Donkey Kong), FELONIUS, KAMEK, FOTTO / FRANK OTTO, CAPTAIN TOAD,
TOAD TOWN, GOOMBAs, KOOPA TROOP, POWER STAR(S), SUPER MARIO SUPER JUMP, JUMP UP SUPER STAR,
BLUE SHELL, WAHOO, GOLDEN BANANA, RAINBOW, KART(s), B Dasher, Mach 8, Private (nombre),
RAZOR SHELL (movimiento que no está en ningún glosario), PURPLE (en «PURPLE COINS» y «PURPLE»),
JUNGLE KINGDOM, METRO KINGDOM, NEW DONK CITY, TOSTARENA, CITY HALL, COMET OBSERVATORY,
J-APES, Skibidi Toadlet, gaymers, C.A.P. (sigla), fottocap.bsky.social (usuario de la cuenta, sin tocar),
ÑÑÑ (glifo del texto suelto 0x35F5F7).

## Decisiones dudosas

- **HEART SCALE** → «ESC. CORAZÓN» (glosario `oficial.json`, categoría objeto). Es la forma abreviada del glosario; en diálogo puede sonar seca.
- **RETURN** → «RETROCESO» (glosario `oficial.json`, categoría movimiento).
- **BIG BRO** → «PIBE» (`terminos_vanilla.json`).
- **LADY PAULINE** → «SEÑORA PAULINE» (criterio del lote 009: «DAY-CARE LADY» → «SEÑORA de la GUARDERÍA»). **MISS PAULINE** → «SEÑORITA PAULINE». **MAYOR PAULINE** → «ALCALDESA PAULINE» (sin glosario, decisión propia).
- **MINION(s)** → «SECUAZ(ces)» (criterio de los lotes 003 y 005). El lote 007 usa «ESBIRROS» para lo mismo: conviene unificar cuando exista el glosario de Mario.
- **CAPTAIN TOAD** queda en inglés según la regla de Mario. El lote 004 usa «TOAD CAPITÁN», y los lotes 007 y 008 usan «CAPARAZÓN KOOPA» para KOOPA SHELL. Esas formas no siguen la regla de Mario y hay que unificarlas.
- **C.A.P.** queda como sigla. «C.A.P. CHALLENGE» → «DESAFÍO C.A.P.» (criterio del lote 002). No está claro que la sigla sea «CAP»; si lo es, valdría «GORRA». Revisar.
- **WILD BATTLE(S)** → «COMBATE(S) SALVAJE(S)» (decisión común).
- **GOLD** → «ORO» (glosario easychat).
- **COINS** → «MONEDAS» (decisión común). «Lost 15,000 COINS!» → «¡Has perdido 15.000 MONEDAS!».
- **MONKEY’s PAW** → «PATA de MONO» (alude a «La pata de mono»). El chiste final («OH I AM GOOD!») se ha adaptado y no es literal.
- **HEAVY DOODY** → «MIERDA PESADA» (juego de palabras adaptado).
- **THE JUNGLE GYM!** → «¡EL JUNGLE GYM!». Chiste poco resuelto; revisar.
- **PrimAPES!** → «¡PrimiMONOS!» (juego de palabras con «primos» y «monos»).
- **Monkeese?** → «¿Simiés?» (neologismo adaptado).
- **Let’s-a-go!** → «¡Vamos allá!». El comprobador lo marca como inglés (ERROR). Si el glosario de Mario decide mantener la frase, cambiar.
- **Your plottiness** → «Su Intrigosidad» (neologismo; el original es un juego de palabras con «plotting»).
- **Missing all together.** → «Faltan todas.» (contexto ambiguo).
- **Standard Models** → «modelos Standard»; «B Dashers» y «Mach 8s» quedan en inglés.
- **CONCRETE JUNGLE** → «SELVA DE HORMIGÓN» (sin glosario).
- **LONG THINGY-THING / SHORT GIZMO-GADGET / SECRET INGREDIENT** → «COSA-COSA LARGA», «APARATO-CHISME CORTO», «INGREDIENTE SECRETO» (traducción propia del chiste).
- **TOURIST** → «TURISTA», **WORKER** → «TRABAJADOR» (sin glosario; nombres comunes).
- **SEWERS** → «ALCANTARILLAS», **PLUMBER(S)** → «fontanero(s)», **STEEL / FIRE** (tipos) → «ACERO / FUEGO» (glosario easychat).
- **NEW DONK CITY BATTLE TOWER** → «TORRE BATALLA de NEW DONK CITY» (`terminos_vanilla.json`, BATTLE TOWER).
- **WARP PIPE / WARP ZONE** → «TUBERÍA WARP / ZONA WARP» (decisión común).
- **WORLD 7** → «MUNDO 7» (como en los lotes 002 y 001).
- **Onomatopeyas y palabras sin sentido** mantenidas tal cual: Banana., Botoqueta., Awabanas., Pettolo., Fwuur., Squebaba., Bwaaaaa?, Aaaeee, Eee A A, E aaa O. «Banana» podría pasar a «Plátano» si se prefiere.
- **Error de la fuente**: «they’re realize» (0x3608CC). En castellano va bien con «se dan cuenta».
- Las líneas con `{FONT 00}` (0x35C995, 0x35E45A, 0x35E481, 0x35E4FF, 0x35FB3F, 0x35FB9E) conservan los mismos `\n` y `\l` que el inglés.
- En 0x35F5F7 (texto suelto con «ÑÑÑ» y `\n`) se mantienen los mismos saltos de línea que el inglés.
