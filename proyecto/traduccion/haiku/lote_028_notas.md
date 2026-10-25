# Lote 028: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO (`comprobar_lote.py 28`).

## Términos dejados en inglés (no están en ningún archivo)
- Estados abreviados: PSN, PAR, SLP, BRN, FRZ. Ni glosario.json, ni oficial_terminos.json, ni terminos_vanilla.json traen las abreviaturas de estado en castellano.
- Nombres de PNJ sin entrada: TRISTAN, PHILIP, DENNIS, ROBERTO.
- Alto Mando de Hoenn sin entrada: PHOEBE, GLACIA (WINONA → ALANA, STEVEN → MÁXIMO, BRAWLY → MARCIAL y WALLACE → PLUBIO sí están en vanilla).
- Términos de juego sin entrada: BOX / BOXES, CPT BOX, COLOSSEUM, MATCHUP, MULTI-LINK, E-MODE, G-MODE, WHEELIES, BUNNY-HOPS, JAM, B1F, B2F, B3F, B4F, BP.
- Nuzlocke: se deja tal cual, con la mayúscula mixta de la fuente.
- PIT: se deja en inglés, igual que en lotes anteriores (PIT FLOOR, «into the PIT»).

## Traducciones tomadas de archivos
- Vanilla Esmeralda ES: DAY CARE → GUARDERÍA, MAILBOX → BUZÓN, DEWFORD → AZULIZA, WINONA → ALANA, STEVEN → MÁXIMO, BRAWLY → MARCIAL, WALLACE → PLUBIO, SUMMARY → DATOS, OPTION → OPCIONES, SLOTS → TRAGAPERRAS, ROULETTE → RULETA, HIDEOUT → GUARIDA, TYPE → TIPO, REGISTRY → REGISTRO, BERRIES → BAYAS, PROTEIN → PROTEÍNA, CALCIUM → CALCIO, POKéNAV, DOLL → MUÑECO, MUÑ. (abreviado de DOLL, en la sugerencia oficial).
- Oficial (oficial_terminos.json): ENERGY ROOT → RAÍZ ENERGÍA, HEAL POWDER → POL.CURACIÓN, REVIVAL HERB → HIERBA REV., BEAUTY → BELLEZA, MACH/ACRO → CARRERA/ACROB. (de BICI CARRERA / BICI ACROB.; abreviado por el ancho de la tabla).
- Concurso (oficial_terminos.json, categoría concurso): Beauty → BELLEZA, Cool → CARISMA, Cute → DULZURA, Smart → INGENIO, Tough → DUREZA.
- terminos_mario.md: E. GADD → PROFESOR FESOR, NEW DONK CITY → NUEVA DONK (JUNGLE → JUNGLA es derivado de REINO DE LA JUNGLA). Se quedan igual: PEACH (PRINCESA PEACH), YOSHI, LUIGI, TOAD, MARIO, BOWSER.
- glosario.json: Super Nut → SUPERFRUTO; Ultra Nut → ULTRAFRUTO; YOSHI EGG → HUEVO de YOSHI.
- Precedente de lotes anteriores (no está en los archivos): DOWNTOWN → CENTRO, SUBURBS → AFUERAS, DESERT → DESIERTO, POCKETS → BOLSILLOS, JUMP (menú de caja) → SALTAR, SINGLES → INDIVIDUAL, DOUBLES → DOBLES, sour → ácido, Right / Left → Derecha / Izquierda.
- Sugerencia usada: POLVOENERGÍA (ENERGYPOWDER), que no tenía código distinto del inglés.
- Decisiones comunes aplicadas: CAPTURE(S) → CAPTURA(S); CAP(S) → GORRA(S) (en la tabla CAPS → GORRAS, como en lotes anteriores); COINS → MONEDAS; PRINCESS → PRINCESA; TRAINER → ENTRENADOR; Mario en mayúsculas.

## Sugerencias descartadas
- CALCIUM → «CARBURANTE» (sugerencia): no encaja, el calcio es CALCIO en oficial. Se usa CALCIO.
- MUDKIP DOLL: la sugerencia usa FICHAS, CLEAR_TO 44 y FONT 01. Se usa MONEDAS (decisión común) sin esos códigos, que no están en el inglés.
- ENERGYPOWDER, ENERGY ROOT, HEAL POWDER, REVIVAL HERB, PROTEIN: las sugerencias usan {FONT 01}. Se mantiene {FONT 00} del inglés, porque los códigos deben coincidir.
- Withdraw how many / Withdrew: la sugerencia no tenía {STR_VAR_1}. Se añade el código, que no puede faltar.
- {KEY_00}CONDITION: la sugerencia añade {PK}{MN}, que no está en el inglés. Se usa PERFIL.
- Combine six words or phrases: la sugerencia («Combina 6 elementos y») no encaja. Se traduce desde el inglés.

## Decisiones dudosas (revisar en pantalla)
- «’s BASE» → «BASE». El fragmento empieza por el posesivo y el nombre del dueño va en otra cadena o variable. En castellano debería ser «BASE de X». Hay que revisar la cadena anterior.
- ABLE / ABLE! / LEARNED / FIRST / SECOND / THIRD / FOURTH → CAPAZ / ¡CAPAZ! / APRENDIDO / PRIMERO / SEGUNDO / TERCERO / CUARTO. No se ve el contexto de estas etiquetas; la traducción es genérica.
- Big girl → Hija mayor; son → hijo; daughter → hija. Sin contexto de familia.
- challenge? → ¿desafiar? (fragmento suelto).
- PETALBURG → PETALIA y SLATEPORT → PORTUAL. Derivados de CIUDAD PETALIA y CIUDAD PORTUAL (oficial), sin la palabra CIUDAD, como DEWFORD → AZULIZA.
- CAPTURE EGG → HUEVO de CAPTURA. Decisión nueva para el lote.
- SINGLE → INDIVIDUAL y DOUBLE → DOBLES (precedente: SINGLES → INDIVIDUAL, DOUBLES → DOBLES).
- JUMP: en la tabla de trucos de bici → SALTO; en el menú de la caja → SALTAR (precedente).
- SHIFT → MOVER, MARK → MARCAR, SWITCH → CAMBIAR, WALLPAPER → FONDO, ETCETERA → VARIOS, POCKETS → BOLSILLOS (precedente), ITEMS → OBJETOS: menús genéricos sin entrada en archivos.
- Decoración: DESK → MESA, CHAIR → SILLA, PLANT → PLANTA, ORNAMENT → ADORNO, MAT → ALFOMBRA, POSTER → PÓSTER, CUSHION → COJÍN, DECORATE → DECORAR, DECORATION → DECORACIÓN. Ninguna está en archivos; son traducciones genéricas.
- Fondos: POLKA DOT → LUNARES, SEA FLOOR → FONDO MAR, CAVE WATER → CUEVA ACUÁTICA, PLAINS → LLANURAS, FRIENDS → AMIGOS, NEW DONK → NUEVA DONK, JUNGLE → JUNGLA (de REINO DE LA JUNGLA).
- Sabores y valoraciones: spicy → picante, dry → seco, sweet → dulce, bitter → amargo, sour → ácido (precedente), Excellent → Excelente, Good → Bueno, So-so → Regular, Bad → Malo, Satisfied → Satisfecho, Dissatisfied → Insatisfecho.
- jackpot: se deja en inglés (anglicismo habitual, sin entrada en archivos).
- Right / Left → Derecha / Izquierda (precedente en lotes anteriores).
- ROOFTOP → AZOTEA; FERRY → FERRI; UNDERPOWERED → BAJO NIVEL; SYMBOLS → SÍMBOLOS; RECORD → RÉCORD (de CENTRO de RÉCORDS); CAPTURE NATURE → NATURALEZA CAPTURA; CAPTURE MOVES → MOVIMIENTOS CAPTURA; BATTLE CAPTURE → CAPTURA EN COMBATE; EXPLORERS PACK → PACK EXPLORADORES.
- JUDGE: MIND / SKILL / BODY → JUEZ: MENTE / HABILIDAD / CUERPO. JUEZ viene de REFEREES → JUECES en vanilla; el resto es genérico.
- RENTAL CAPTURE → CAPTURA ALQUILADA; CAPTURE SKILLS → HABILIDADES CAPTURA (puede ser largo en pantalla).
- Muñecos de Pokémon de la tienda (TREECKO / TORCHIC / MUDKIP DOLL) → MUÑ. TREECKO / MUÑ. TORCHIC / MUÑ. MUDKIP, con 1.000 MONEDAS. El espacio de MUDKIP se ha reducido a uno, porque el comprobador da AVISO por doble espacio.
- «No. » → «N.º ». «Coolness » etc. → Carisma, Belleza, Dulzura, Ingenio, Dureza (con espacio final, como el inglés).
- {KEY_01}CANCEL → {KEY_01}SALIR (precedente). En el texto de elección, «Choose CAPTURE or CANCEL» → «Elige CAPTURA o CANCELAR».
