# Barrido automático

- ROM supermariomon_es.gba (BPEE, EM): 20537 textos apuntados; emparejado con el inglés: sí (23887 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 26, listados aparte y sin contar
- Motor: em
- descripcion_mochila: no se encontró la tabla de objetos
- Iconos de objetos: 791 entradas; cobertura completa; 0 cambios autorizados
- Nombres oficiales: especie 0, movimiento 351, habilidad 77, objeto 247
- Easy Chat: 18 listas, 998 palabras, 1008 puestos con oficial de la vanilla ES
- Frases del Frente Batalla: no encontradas en la ROM castellana
- Textos de la vanilla emparejados inglés → castellano: 3372
- Gráficos LZ77 que cambian entre vanilla EN y ES: 66

**0 ERROR · 215 AVISO · 133 aceptados en excepciones** (· 25 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | espacios | 2 | Dobles espacios y palabras repetidas en RR |
| AVISO | flecha | 21 | Flecha cortada / cajas que no caben (todas las traducciones) |
| AVISO | grafico_ingles | 7 | Buscador de la Pokédex, DexNav y «TUNING» de SoulGold (smol); Casino: «CREDIT», «A:FLAP», «PRESS A» y el fondo del Pachinko sin comprimir («CREDITS») |
| AVISO | grafico_ingles_pantalla | 1 | Derby del Casino de SoulGold: rótulos que solo se forman con el tilemap (BET, PAYOUT, SPECIES…); fondos montados de los minijuegos |
| AVISO | hijo_genero | 4 | «hija/hijo» al revés en boca de los padres del rival de otro sexo (SoulGold: comodín de género invertido) |
| AVISO | ingles | 16 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |
| AVISO | ingles_literal | 4 | Lazarus 0.995: « was made!» de la Licuadora en inglés (literal de ldr 0xD7974, texto corto que no ve «ingles») |
| AVISO | llegada_directa | 1 | Rojo Fuego 0x1324E2: « is selected.» en inglés (ldr a 0x4162FF + 2, texto ya movido por la traducción) |
| AVISO | nombre_en_ingles | 47 | SoulGold v0.76: «Wellspring Mask» en inglés dentro de su descripción (la tabla dice Máscara Fuente); Unbound «Magnolia Cafe» |
| AVISO | pegados | 2 | «rivalaudino», «hundidCharmander» |
| AVISO | pieza_pisada | 4 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | poke_sin_tilde | 2 | «Poke Ball» sin tilde en Ghost Grey |
| AVISO | reapuntado_falso | 8 | Odyssey: título con teselas rotas, código de combate, sonido y movimientos pisados al reapuntar textos movidos (118 sitios) |
| AVISO | rotulo_tabla | 79 |  |
| AVISO | tabla_ancho | 5 | Rótulos de menú y ficha que no caben («Guardar partic…», Mandíb. Fuerte) |
| AVISO | tabla_entrada | 2 | Primera entrada sin traducir (Destructor, Master Ball, Sala Unión en RR) |
| AVISO | texto_huerfano | 8 | Hyper Emerald v0.3: «Courtney: … … Dragon messenger…» en inglés (texto pegado tras un guion, 0x1827BFD) |
| AVISO | unidades | 2 |  |
| DUDOSO | espacios | 1 | Dobles espacios y palabras repetidas en RR |
| DUDOSO | flecha | 1 | Flecha cortada / cajas que no caben (todas las traducciones) |
| DUDOSO | ingles | 23 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |

## ERROR


## AVISO

### espacios (2)
- `0x16354BC` `#78f3054b` doble espacio  
  ES: Ésta es la FICHA de ENTRENADOR\nde {DYN_00} {DYN_01}…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIEMPO J.:    {DYN_04}:{DYN_05}\p  
  EN: This is {DYN_00} {DYN_01}’s\nTRAINER CARD…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIME:    {DYN_04}:{DYN_05}\p
- `0x34539E` `#627c54f2` palabra repetida: «Har har»  
  ES: Har har har har har!\nStay down, pincushion!
### flecha (21)
- `0x1638BF8` `#6f7eb44a` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: Éste es el archiconocido\nHALL de las CLASIFICACIONES.\pAquí es donde inmortalizamos a los\nENTRENADORES que dejan récords\linolvidables en el FRENTE de BATALLA  
  EN: This is the RANKING HALL.\pThis is where we recognize the immortal\nTRAINERS who left great records in\lBATTLE FRONTIER events.
- `0x2B5C62` `#756d9ebb` línea de 230 px > 216 (caja): «SaveBlock1 size: ·b/·b.» (el inglés tampoco cabe con el comodín estimado: seguramente es un número o nombre corto; mirar en pantalla)  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x1FB762C` `#dd10111f` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¿Eh? ¿Me hablas a mí?\nSoy el PROGRAMADOR.\pMe pregunto cómo serán las\nTRAGAPERRAS por aquí…\pPor cierto, la traducción al castellano\nes obra de {STR_VAR_1}.
- `0x1639A59` `#4cd0b917` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¿Qué pasa, qué pasa?\pHe visto a un tipo muy sospechoso\nmerodeando por el LABORATORIO del\lPROF. COZMO…  
  EN: Something’s happening,\nand I don’t like it!\pI’ve seen shady characters wandering\nin and out of PROF. COZMO’s home…
- `0x163A810` `#11624ac0` línea que acaba en «la» (corte tras artículo/pronombre)  
  ES: ¿Qué es lo que está de moda? ¡Pues\n“{STR_VAR_1}”, claro!\p¡No puedo imaginarme lo que sería la\nvida sin “{STR_VAR_1}”!  
  EN: What’s in vogue? Why, it has to be\n“{STR_VAR_1}”!\pI can’t imagine what life would be like\nwithout “{STR_VAR_1}”!
- `0x163B9CE` `#487526ee` palabra suelta en la última línea: «equilibrada.»  
  ES: ¿Quieres un consejo?\pDebes entrenar POKéMON\nde distintos tipos de manera\lequilibrada.\pNo es buena idea tener un único\nPOKéMON fuerte.\pSi su tipo le pone e  
  EN: Want a tip for battling?\pI’d say it’s raising different kinds\nof POKéMON in a balanced manner.\pIt’s no good to make just one\nPOKéMON strong.\pIf it has a ty
- `0x163BBCF` `#e405d3b6` palabra suelta en la última línea: «fuertes.»  
  ES: ¡Chubidubidú!\pAlgunos me llaman el “MACHACARROCAS”,\npero me parece que no es respetuoso.\pMerezco más consideración. Algo así\ncomo el “MAESTRO GOLPE ROCA”.\p  
  EN: Woohoo!\pI hear people call me the ROCK SMASH\nGUY, but I find that sort of degrading.\pI think I deserve a bit more respect,\nlike maybe the ROCK SMASH DUDE.\p
- `0x163BD6B` `#28f184f5` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¿Sabes que puedes luchar contra un\namigo en el COLISEO?\pCuando consigues un récord, lo ponen\nen la pared para que lo vean todos.\pImagínate el papelón si pie  
  EN: Did you know that you can link battle\nat the COLOSSEUM here?\pThey put up your record on the wall\nfor everyone to see.\pIt’s embarrassing if you lose more\nof
- `0x163D8DF` `#c5a99a64` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\pCon este METEORITO, lo del \nMONTE CENIZO va a…  
  EN: Hehehe!\pWith this METEORITE, that thing in\nMT. CHIMNEY will…
- `0x1642B55` `#ee4a5b2d` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Eh!\n¡Tu cara me suena!\p¡Si estás por aquí, seguro que\npretendes volver a fastidiarnos!\pMequetrefe, ¿de veras piensas\nque puedes vencer al EQUIPO AQUA?\p¡P
- `0x163E260` `#4ad19ba2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Aquí ponemos a prueba la valentía\nde los ENTRENADORES!\p¡Te doy la bienvenida\na la PIRÁMIDE BATALLA!\pYo soy el guía de las\nEXPEDICIONES de COMBATES.  
  EN: Where the courage of TRAINERS\nis put to the test!\pWelcome to the BATTLE PYRAMID!\pI am your guide to\nthe Battle Quest.
- `0x163E62B` `#4c4e24f2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Eh, qué tal! Si quieres saber algo sobre\nel FRENTE de BATALLA, yo soy tu hombre.\pSe puede decir que soy\nel FOROFO del FRENTE.\pSólo para asegurarme,\ntú ent  
  EN: Howdy! When it comes to news about\nthe BATTLE FRONTIER, I’m no. 1.\pYou can think of me as\nthe FRONTIER MANIAC.\pJust checking, but you are a TRAINER,\nisn’t 
- `0x163E761` `#53940c3f` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\n¡Yo puedo decirte lo que piensan los\lPOKéMON sobre esto de los combates!\pPorfa, ¿me dejas ver tus POKéMON?  
  EN: Ehehe!\nI can tell what POKéMON are thinking!\pPlease!\nCan I see your POKéMON?
- `0x163EB01` `#dbbd5cf1` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Antes ha estado aquí alguien con un \nPOKéMON que no había visto nunca!\pPor lo menos nadie me habló de él\nen la ESCUELA de ENTRENADORES.\pYa me gustaría sabe  
  EN: There was someone here using a \nPOKéMON I’ve never seen before.\pI never learned about it at\nTRAINER’S SCHOOL at least.\pI wonder where you can catch POKéMON\
- `0x163EE07` `#e6c04716` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Soy el BUSCATESOROS MARINOS!\pSoy ese increíble tipo que bucea en las\nprofundidades oceánicas en busca de\lfabulosos tesoros sumergidos.  
  EN: I’m the DIVING TREASURE HUNTER!\pI’m the awesome dude who makes\ndeep-sea dives to gather treasures\lresting at the bottom.
- `0x163EEB2` `#7e59ad7d` línea que acaba en «os» (corte tras artículo/pronombre)  
  ES: Hay una copia de SUPER MARIO BROS. 3\nen la NES.\pAl lado hay otra copia de\nSUPER MARIO BROS. 3 con una nota.\p“¡Enhorabuena, CAMPEÓN C.A.P. LUIGI!\n¡Espero qu  
  EN: There’s a copy of SUPER MARIO BROS. 3\nin the NES.\pThere’s another copy of SUPER MARIO\nBROS. 3 next to it with a note attached.\p’Congratulations C.A.P. CHAMP
- `0x164002C` `#cd25ff6a` línea que acaba en «mi» (corte tras artículo/pronombre)  
  ES: ¿Qué es esto?\n¿Qué he hecho?\p¡Anda, qué guay! Me he construido mi\npropio cuartel general aquí gracias a\lun movimiento POKéMON.\p¡Tengo una idea! Te daré est  
  EN: What’s that?\nWhat am I doing?\pI’m thinking about making my own room\nhere using a POKéMON move.\pI know! I’ll give you this TM.\nWill you use it to make your 
- `0x164013C` `#4352997d` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Hola! Tú has participado en un\nCONCURSO POKéMON, ¿verdad?\lSe ve por los POKéMON que tienes.\pSoy reportero. Trabajo en una historia\nsobre los CONCURSOS POKé  
  EN: Oh, hello! You were in a POKéMON\nCONTEST, weren’t you?\lIt’s easy to tell from your POKéMON.\pI’m a reporter. I’m working on a story\non POKéMON CONTESTS.\pIf 
- `0x16416BC` `#6f3abfe4` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x16419EE` `#0927baeb` línea que acaba en «lo» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
- `0x16419EE` `#0927baeb` línea que acaba en «tu» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
### grafico_ingles (7)
- `0x49F3C0` `#12b2b710` gráfico LZ77 0x49F3C0 igual al inglés; el OCR lee: MAIN (mirar a ojo)  
  ES: MAIN
- `0x4A3628` `#8497561d` gráfico LZ77 0x4A3628 igual al inglés; el OCR lee: HAAT (mirar a ojo)  
  ES: HAAT
- `0x7F1290` `#c6ed0211` gráfico LZ77 0x7F1290 igual al inglés; el OCR lee: DONK CITY, QONK CITY (mirar a ojo)  
  ES: DONK CITY, QONK CITY
- `0x102EB74` `#0c3aae57` gráfico LZ77 0x102EB74 igual al inglés; el OCR lee: Seth (mirar a ojo)  
  ES: Seth
- `0x137B044` `#2e1494a0` gráfico LZ77 0x137B044 igual al inglés; el OCR lee: MENU, TATTLEDEX (mirar a ojo)  
  ES: MENU, TATTLEDEX
- `0x137F364` `#5ce9c4df` gráfico LZ77 0x137F364 igual al inglés; el OCR lee: hill (mirar a ojo)  
  ES: hill
- `0x13801EC` `#6bd06e66` gráfico LZ77 0x13801EC igual al inglés; el OCR lee: Many, Productions (mirar a ojo)  
  ES: Many, Productions
### grafico_ingles_pantalla (1)
- `0xE9833C` `#ad04b7e2` gráfico LZ77 0xE9833C montado con su tilemap 0xE9833C igual al inglés; el OCR lee: itilitil (mirar a ojo)  
  ES: itilitil
### hijo_genero (4)
- `0x15F3610` `#22aeee7d` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Dato curioso número 6!\pMi CAPTURA favorita es HEAVE-HO\n(mi amado) y mi POKéMON favorito es\lGRAFAIAI (mi hijo).  
  EN: Fun Fact Number 6!\pMy favorite CAPTURE is HEAVE-HO (my\nbeloved) and my favorite POKéMON is\lGRAFAIAI (my child).
- `0x1528376` `#fbeacd6a` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: Mi hijo está participando\nen el CONCURSO.  
  EN: My child is in this CONTEST.
- `0x1541154` `#a9615d7b` «hija» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Venga, hija mía!\n¡Vete y gana unos combates por papá!\pEres igualita a tu madre,\n¡contigo no va a poder nadie!  
  EN: Go on, my baby sweetie!\nGo rack up some wins for Daddy!\pYou’re just like your mother,\nso you’ll be dominating!
- `0x15F0ED0` `#3838f975` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¿Reconoces a {STR_VAR_1}? Es el que ni tú\nni LUIGI escogisteis en el 1-1. Bueno,\lsu hijo, para ser exactos. Anda, cógelo,\l¡que te ayude en tu viaje!\pAhora t  
  EN: Recognize that {STR_VAR_1}? It’s\nthe one neither you nor LUIGI choose\lback at 1-1! Well, their child, to be\lprecise. Go ahead and take it, let it\lhelp you o
### ingles (16)
- `0x23D4BA` `#fa4201cb` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Huh?\nWho… Who are you?\p… … … … … … … …\n… … … … … … … …\pOh, you’re {PLAYER}{KUN}.\nSo your move was today.\pUm… I’m MAY.\nGlad to meet you!\pI…\nI have this 
- `0x36C39B` `#97690328` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: You’ve already unlocked this door.
- `0x8866A5` `#87cd6778` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: {STR_VAR_1} turned friendly.\nThe base {STR_VAR_2} can’t fall!{PAUSE_UNTIL_PRESS}
- `0x312B33` `#0b594336` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: I can spend hours and hours staring\nat a nice rock without growing bored.
- `0x2E1DD7` `#7a27b967` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Remember, you need to earn at least 15\nPURPLE COINS!\pIf you can’t do it or go broke, well,\nlet’s just say there’s another game I’m\lpretty good at.
- `0x317D57` `#30b13e04` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: IVY: I started training POKéMON\nbecause TYRA, my student mentor,\ltaught me!
- `0x860866` `#651284d8` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: {PH_2A}’s party is covered\nby a veil!
- `0x805007` `#0751f859` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: A glass flute that\nsnaps CAPTURES\nout of attraction.
- `0x2A1016` `#dd13739a` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Ah, let me see… There is something\nabout the path on the right…
- `0x288BBC` `#6614a051` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: This is what {STR_VAR_3} recommended.\nOne {STR_VAR_1}-using {STR_VAR_2}
- `0x250E3C` `#3b767f0f` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: I beg your pardon?\nYou’re looking for a ship?\pI’m sorry, the ferry service isn’t\navailable at present…
- `0x27D43A` `#dc9add8d` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: The door is closed.
- `0x280BBC` `#3432640f` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: There’s a bed…\nLet’s take a rest.
- `0x369E1E` `#97690328` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: You’ve already unlocked this door.
- `0x372F4D` `#f9d4440f` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: This brick seems breakable, but not by\nyour HAMMER.
- `0x361039` `#24522a54` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: AFTER YOU
### ingles_literal (4)
- `0x889D51` `#26411fa8` texto corto en inglés al que llega el literal de ldr 0x1F8D0 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: {DYN_00} left the chat.
- `0x49D2B5` `#1a612aa1` texto corto en inglés al que llega el literal de ldr 0xA785C (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES:  was made!
- `0x311089` `#a210539a` texto corto en inglés al que llega el literal de ldr 0x151FD8 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: \nDon’t you agree?
- `0x8C8FDD` `#1b30108c` texto corto en inglés al que llega el literal de ldr 0x1E60B0 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: Sort items how?
### llegada_directa (1)
- `0x8854DA` `#956dd8b5` el texto 0x8854D8 se movió al traducirlo, pero el ldr de 0x2164BC (literal 0x216538) sigue llegando a su dirección original + 2 y ahí queda el inglés: reapuntar ese literal a la traducción (con el mismo desplazamiento) o traducir en su sitio  
  ES:  is\nselected.
### nombre_en_ingles (47)
- `0x161C12F` `#48920336` «MYSTERY GIFT» se queda en inglés; la tabla del juego dice «REGALO MIST.» [nombre_en_ingles:MYSTERY GIFT]  
  ES: MYSTERY GIFT no se puede usar mientras\nel Adaptador inalámbrico esté conectado.  
  EN: MYSTERY GIFT can’t be used while\nthe Wireless Adapter is attached.
- `0x161C318` `#571ad213` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Registro en la TATTLEDEX completado.  
  EN: TATTLEDEX registration completed.
- `0x15B312D` `#a09fc9e5` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Consulta tu TATTLEDEX para ver\ndónde están las CAPTURAS!  
  EN: Check your TATTLEDEX to see\nwhere CAPTURES are!
- `0x153F499` `#d4bc4a52` «BATTLE SALON» se queda en inglés; la tabla del juego dice «SALÓN BATALLA» [nombre_en_ingles:BATTLE SALON]  
  ES: Las SALAS BATALLA de COMBATE MÚLTIPLE\nde la TORRE BATALLA son instalaciones\lpara combates múltiples.\pPara los COMBATES MÚLTIPLES debes\nformar pareja con un   
  EN: The BATTLE TOWER’s MULTI BATTLE\nROOMS are facilities for conducting\lMULTI BATTLES.\pFor MULTI BATTLES, you must partner\nwith a TRAINER in the TOWER and enter
- `0x15512EF` `#3e94466d` «BATTLE FACTORY» se queda en inglés; la tabla del juego dice «FÁBRICA BATALLA» [nombre_en_ingles:BATTLE FACTORY]  
  ES: ¿Quieres grabar tu último combate de\nBATTLE FACTORY en tu Vs. Recorder?  
  EN: Would you like to record your last\nBATTLE FACTORY match on your\lVs. Recorder?
- `0x1560DF6` `#10617619` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Ah, y el PROFESOR estuvo aquí antes!\nMe dijo que todavía queda mucho por\lhacer en el DESAFÍO C.A.P. y que hay que\lseguir llenando nuestra TATTLEDEX.\pYo cre  
  EN: Also! The PROFESSOR was here earlier!\nHe told me that there’s still plenty\lleft to do in the C.A.P. CHALLENGE, and\lto keep filling up our TATTLEDEX!\pI think
- `0x1569F0B` `#6abb2f7b` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¿Has estado usando tu TATTLEDEX?\pTiene muchísima información útil,\n¡como qué movimientos puede aprender\luna CAPTURA y cómo evolucionan!  
  EN: Have you been using your TATTLEDEX?\pIt’s got so much useful information,\nlike saying what moves a CAPTURE can\llearn, and how they evolve!
- `0x15EDE91` `#3b9e477b` «MUSHROOM HILL» se queda en inglés; la tabla del juego dice «COLINA CHAMPIÑÓN» [nombre_en_ingles:MUSHROOM HILL]  
  ES: El panel de control zumba con energía.\nEn él se muestra el siguiente texto:\pMUSHROOM HILL - ARENA TIERRA\p¿Quieres poner la mano sobre la pantalla?  
  EN: The control panel hums with energy. On\nit, the following text is displayed:\pMUSHROOM HILL - GROUND ARENA\pWould you like to put your hand on the\ndisplay?
- `0x15EDFB9` `#4729518d` «MUSHROOM HILL» se queda en inglés; la tabla del juego dice «COLINA CHAMPIÑÓN» [nombre_en_ingles:MUSHROOM HILL]  
  ES: El panel de control zumba con energía.\nEn él se muestra el siguiente texto:\pMUSHROOM HILL - ARENA CIUDAD\p¿Quieres poner la mano sobre la pantalla?  
  EN: The control panel hums with energy. On\nit, the following text is displayed:\pMUSHROOM HILL - CITY ARENA\pWould you like to put your hand on the\ndisplay?
- `0x15F1E08` `#017379a8` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Uau! Eres todo un maestro de combates\nMARIOMON, ¿verdad? Bueno, en combates\lindividuales al menos. Vuelve cuando\lhayas completado la TATTLEDEX y\lderrotado   
  EN: Wow! You’re a real master at MARIOMON\nbattles, aren’t you? Well, in single\lbattles at least. Come back once you’ve\lcompleted the TATTLEDEX and defeated\lCANN
- `0x161C41F` `#e7fc8680` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Elige el modo de listado de la TATTLEDEX.  
  EN: Select the TATTLEDEX listing mode.
- `0x16255A8` `#1466f1b7` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: MAESTRO KINOPIO te pidió que le ayudaras\ncon una lección en DIAMOND ACADEMY,\nsobre habilidades ocultas.  
  EN: TOADSWORTH asked you to assist him\nwith a lesson at DIAMOND ACADEMY,\nwhich was on hidden abilities.
- `0x1625620` `#594afa08` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: MAESTRO KINOPIO te pidió que le ayudaras\ncon una lección en DIAMOND ACADEMY,\nsobre COMBATES SALVAJES.  
  EN: TOADSWORTH asked you to assist him\nwith a lesson at DIAMOND ACADEMY,\nwhich was on WILD BATTLES.
- `0x1625696` `#c67dd3f2` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: MAESTRO KINOPIO te pidió que le ayudaras\ncon una lección en DIAMOND ACADEMY,\nla más difícil hasta ahora.  
  EN: TOADSWORTH asked you to assist him\nwith a lesson at DIAMOND ACADEMY,\nwhich was the toughest one yet.
- `0x1623DCE` `#6ef58c22` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: MAESTRO KINOPIO ha aceptado un puesto\nde profesor en DIAMOND ACADEMY, y\n¡necesita tu ayuda para dar su clase!  
  EN: TOADSWORTH has taken up a teaching\nposition at DIAMOND ACADEMY, and\nneeds your help to teach his class!
- `0x1623E3C` `#d2678354` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: DIAMOND ACADEMY ha cambiado sus cursos\nhacia los combates de CAPTURA, pero\n¡un profesor necesita un PYORO para su clase!  
  EN: DIAMOND ACADEMY has changed their\ncourses to be on CAPTURE battles, but\na teacher needs a PYORO for his lesson!
- `0x1624247` `#1ab21d8d` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Ahora que has completado la\nTATTLEDEX, ¡el PROFESOR quiere un\ncombate contigo!  
  EN: Now that you’ve finished the\nTATTLEDEX, the PROFESSOR wants a\nbattle with you!
- `0x162456C` `#5a088200` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡El PROFESOR FESOR quiere que completes\nsu TATTLEDEX! ¡Sal ahí fuera y\nrecluta a todos!  
  EN: PROFESSOR E. GADD wants you to\ncomplete his TATTLEDEX! Get out\nthere and recruit ’em all!
- `0x1634843` `#418e9c6a` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Elige si la TATTLEDEX mostrará\na qué evolucionan las CAPTURAS.  
  EN: Choose if the TATTLEDEX will show\nwhat CAPTURES evolve into.
- `0x153DA07` `#bbf1271a` «BATTLE PIKE» se queda en inglés; la tabla del juego dice «SIERPE BATALLA» [nombre_en_ingles:BATTLE PIKE]  
  ES: ¡Bien! ¡He ganado! Ahora haré el desafío\ndel BATTLE PIKE.  
  EN: Yay! I won!\nI will take the BATTLE PIKE challenge!
- `0x153DA41` `#6ef9c44a` «BATTLE PIKE» se queda en inglés; la tabla del juego dice «SIERPE BATALLA» [nombre_en_ingles:BATTLE PIKE]  
  ES: ¡Oh, no…! He perdido.\pSupongo que hoy no tengo mucha suerte.\nDejaré mi desafío del BATTLE PIKE\lpara mañana.  
  EN: Oh, no…\nI lost.\pI guess I’m not very lucky today.\nI’ll put off my BATTLE PIKE challenge\luntil tomorrow.
- `0x154005F` `#2cec378b` «BATTLE SALON» se queda en inglés; la tabla del juego dice «SALÓN BATALLA» [nombre_en_ingles:BATTLE SALON]  
  ES: El BATTLE SALON es donde debes\nencontrar un compañero para formar\lequipo en el desafío de la SALA BATALLA\lde COMBATE MÚLTIPLE.\pElige al mejor compañero exam  
  EN: The BATTLE SALON is where you must\nfind a partner to form a tag team for\lthe MULTI BATTLE ROOM challenge.\pChoose the best partner for you by\nexamining other
- `0x156062E` `#81c0e1e2` «BATTLE FACTORY» se queda en inglés; la tabla del juego dice «FÁBRICA BATALLA» [nombre_en_ingles:BATTLE FACTORY]  
  ES: ¡Colega! ¿Te has enterado? ¡PENNY ha\nabierto una nueva BATTLE FACTORY en\lla DIAMOND ACADEMY! Deberías echarle\lun ojo, dicen que los combates de\lalquiler son  
  EN: Bro, did you hear? PENNY started up a\nbrand new BATTLE FACTORY at the\lDIAMOND ACADEMY! You should really go\lcheck it out, I hear rental battles are\ltough!
- `0x156062E` `#81c0e1e2` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: ¡Colega! ¿Te has enterado? ¡PENNY ha\nabierto una nueva BATTLE FACTORY en\lla DIAMOND ACADEMY! Deberías echarle\lun ojo, dicen que los combates de\lalquiler son  
  EN: Bro, did you hear? PENNY started up a\nbrand new BATTLE FACTORY at the\lDIAMOND ACADEMY! You should really go\lcheck it out, I hear rental battles are\ltough!
- `0x1567868` `#7b8790b5` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¿Quieres saber dónde puedes conseguir\nmis CAPTURAS? ¡Mira tu TATTLEDEX!  
  EN: Wanna know where you can get my\nCAPTURES? Check your TATTLEDEX!
- `0x15681E3` `#8fa7682d` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Estas GORRAS también harán más pequeñas\na tus CAPTURAS, para que puedan viajar\lcontigo con más facilidad.\pDentro del paquete también va mi invento,\nla TATTL  
  EN: These caps will also shrink down your\nCAPTURES so that they may travel\lalongside you more easily.\pInside the care package is also my\npatent pending TATTLEDE
- `0x1568336` `#e5374b30` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡MARIO también ha encontrado\nla TATTLEDEX y el REPARTIR EXPERIENCIA!  
  EN: MARIO also found the TATTLEDEX and the\nEXP. SHARE!
- `0x156AC0E` `#3f0cf4cf` «TOADSWORTH» se queda en inglés; la tabla del juego dice «M. KINOPIO» [nombre_en_ingles:TOADSWORTH]  
  ES: Ya me encargo yo.\pTOADSWORTH envió un folleto explicando\ncómo se juega todo.\pSe lo he estado leyendo al PRÍNCIPE a\nla hora de dormir.  
  EN: No need, I’m already on it.\pTOADSWORTH sent out a pamphlet\nexplaining how everything plays.\pI’ve been reading it to the PRINCE for\nbedtime.
- `0x1573F1C` `#e6bfe13b` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: ¿Eres un nuevo estudiante en\nDIAMOND ACADEMY?\pSi es así, ve por la puerta de\nla izquierda. Ahí están las aulas.  
  EN: You a new student at DIAMOND ACADEMY?\pIf so, you should head over to the door\non the left. That’s where the\lclassrooms are.
- `0x1574730` `#bd20bc7a` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Algunas CAPTURAS pueden evolucionar\ncon piedras.\pMira tu TATTLEDEX para ver\ncuáles necesitas.  
  EN: Some CAPTURES can evolve with stones.\pCheck your TATTLEDEX to see which ones\nyou need.
- `0x157820B` `#2c7acbd8` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: El objeto que te acabo de dar se llama\n{COLOR 08}{SHADOW 09}Parche de habilidad{COLOR 02}{SHADOW 03}.\pComo dije en la lección, esto cambiará\nla habilidad de   
  EN: The item I just gave you is known as an\n{COLOR 08}{SHADOW 09}Ability Patch{COLOR 02}{SHADOW 03}.\pLike I said in the lesson, this will\nchange a CAPTURE of you
- `0x1578815` `#76763623` «DIAMOND ACADEMY» se queda en inglés; la tabla del juego dice «ACADEMIA de CIUDAD DIAMANTE» [nombre_en_ingles:DIAMOND ACADEMY]  
  ES: ¡Sí que lo eres! ¡Qué alivio verte!\pVerás, aquí, en DIAMOND ACADEMY, hemos\ncambiado nuestro plan de estudios de\lverano para que trate de combates\lde CAPTURA  
  EN: You are! Oh, am I glad to see you!\pYou see, here at DIAMOND ACADEMY, we’ve\nbeen shifting our summer curriculum to\lbe about CAPTURE battles in order to\lincre
- `0x157D150` `#9a705cfe` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Eh, MARIO! ¿Tienes juegos en\ntu TATTLEDEX?\p¿No? Entonces, ¿te puedo enseñar\nun juego que me gusta jugar?  
  EN: Hey MARIO! Do you have games on your\nTATTLEDEX?\pNo? Then can I show you a game I like\nplaying?
- `0x15D93C2` `#4f5da63a` «CHAMPION» se queda en inglés; la tabla del juego dice «CAMPEÓN» [nombre_en_ingles:CHAMPION]  
  ES: ¡UF! Sigo sin estar a tu altura,\nMARIO. ¡Es de lo más frustrante!\lParece que nunca voy a poder plantarle\lcara al CHAMPION, pero supongo que\llas reglas son l  
  EN: UGH! I’m still no match for you, MARIO.\nWhich is really frustrating! It feels\llike I’m never gonna be able to stand up\lto the CHAMPION, but I suppose rules\l
- `0x15DCBD2` `#8c58173d` «Captain Toad» se queda en inglés; la tabla del juego dice «Capitán Toad» [nombre_en_ingles:Captain Toad]  
  ES: ¡¿Has conseguido sacar a Captain Toad\ndel Mundo 5?!?!?\pPor favor, informa de este error en\nel servidor de Discord de Too Many\lProductions, con los pasos que  
  EN: You managed to get Captain Toad out of\nWorld 5?!?!?\pPlease report this bug to the Too Many\nProductions discord server with steps\lon how you accomplished it.
- `0x15DE1F0` `#2b30c385` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Hay 150 CAPTURAS distintas que registrar\nen tu TATTLEDEX, pero también he oído\lrumores de una CAPTURA superpoderosa\lque es la número 151.  
  EN: There are 150 different CAPTURES to\nrecord in your TATTLEDEX, but I’ve also\lheard rumors of a crazy-powerful\lCAPTURE that’s number 151!
- `0x15E082C` `#3cb0d22d` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Hola, MARIO! ¿Qué tal va tu TATTLEDEX?\nHe oído que si las registras todas\lpuedes conseguir un premio muy especial.  
  EN: Hi MARIO! How’s your TATTLEDEX going\nalong? I heard you can get a really\lspecial prize if you can record all of\lthem.
- `0x15EDF24` `#c82b16e1` «MUSHROOM HILL» se queda en inglés; la tabla del juego dice «COLINA CHAMPIÑÓN» [nombre_en_ingles:MUSHROOM HILL]  
  ES: El panel de control zumba con energía.\nEn él se muestra el siguiente texto:\pMUSHROOM HILL - ARENA CASTILLO\p¿Quieres poner la mano sobre la pantalla?  
  EN: The control panel hums with energy. On\nit, the following text is displayed:\pMUSHROOM HILL - CASTLE ARENA\pWould you like to put your hand on the\ndisplay?
- `0x15EE04C` `#847b72d2` «MUSHROOM HILL» se queda en inglés; la tabla del juego dice «COLINA CHAMPIÑÓN» [nombre_en_ingles:MUSHROOM HILL]  
  ES: El panel de control zumba con energía.\nEn él se muestra el siguiente texto:\pMUSHROOM HILL - ARENA LAVA\p¿Quieres poner la mano sobre la pantalla?  
  EN: The control panel hums with energy. On\nit, the following text is displayed:\pMUSHROOM HILL - LAVA ARENA\pWould you like to put your hand on the\ndisplay?
- `0x15EE0DD` `#59fae115` «MUSHROOM HILL» se queda en inglés; la tabla del juego dice «COLINA CHAMPIÑÓN» [nombre_en_ingles:MUSHROOM HILL]  
  ES: El panel de control zumba con energía.\nEn él se muestra el siguiente texto:\pMUSHROOM HILL - ARENA CAMPEÓN\p¿Quieres poner la mano sobre la pantalla?  
  EN: The control panel hums with energy. On\nit, the following text is displayed:\pMUSHROOM HILL - CHAMPION ARENA\pWould you like to put your hand on the\ndisplay?
- `0x15F13DF` `#997a501f` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Ah, MARIO! ¿Vienes a enseñarme\ntus avances en la TATTLEDEX?  
  EN: Ah, MARIO! Are you here to show me your\nprogress on your TATTLEDEX?
- `0x15F0B55` `#720e2a70` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Ese MÓDULO DE ENTRENAMIENTO\ncontiene el movimiento FALSO TORTAZO.\lTe ayudará muchísimo a rellenar\lel resto de tu TATTLEDEX.\pHablando de eso, lo has estado h  
  EN: That training module contains the move\nFALSE SWIPE. It should help you\limmensely when filling out the rest of\lyour TATTLEDEX!\pSpeaking of, you have been doi
- `0x15F0C3E` `#d3749069` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡Ah, MARIO! Me alegra que hayas\npodido venir. Desde que te coronaste\lCAMPEÓN C.A.P. junto a tu hermano,\lhe estado trabajando mucho aquí,\len mi laboratorio.   
  EN: Ah, MARIO! Glad you could make it. Since\nbecoming C.A.P. CHAMPION with your\lbrother, I’ve been doing a lot of work\lhere in my lab. The main thing I need\lfro
- `0x15F1FFF` `#0ceab943` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: ¡¿Eso es?! ¡¿Me engañan los píxeles?!\p¡Has registrado las 151 CAPTURAS en\nla TATTLEDEX!  
  EN: Is that?!\nDo my pixels deceive me?!\pYou’ve recorded all 151 CAPTURES in the\nTATTLEDEX!
- `0x15F4E7C` `#2a04c858` «TATTLEDEX» se queda en inglés; la tabla del juego dice «TATTLDEX» [nombre_en_ingles:TATTLEDEX]  
  ES: Solo pude terminar el desarrollo de\nPAQUIBOT gracias a tu diligente trabajo\lrellenando la TATTLEDEX, ¿sabes?\pSi no las hubieras capturado todas,\n¡no habría   
  EN: I was only able to finish development\non TIPTRON because of your diligent\lwork filling out the TATTLEDEX, you\lknow.\pIf you didn’t capture them all, there’s\
- `0x16416BC` `#6f3abfe4` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x16418B8` `#8db7e760` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\n¿H-hola? ¿Son las oficinas de\nNEW DONK THERAPY?\p¿No?\n¿Eres MARIO?\p\lTío… ¿Por qué contestas llamadas\nde un edificio de oficinas?\pPues s  
  EN: … … … … … Beep!\p\nH-Hello? Is this the\nNEW DONK THERAPY offices?\pNo?\nThis is MARIO?!\p\lBro… Why are you answering calls for\nan office building?\pWell, if 
### pegados (2)
- `0x2B5C62` `#756d9ebb` palabras pegadas (¿marca de género o prefijo del motor?): «SaveBlock»  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x88CF42` `#0d5514b4` palabras pegadas (¿marca de género o prefijo del motor?): «WarioWare»  
  ES: WarioWare Inc.
### pieza_pisada (4)
- `0x1F0FA6C` `#41213224` mapa traducido (puntero 0x1E87E8) usa 3 piezas que el inglés no usaba (0x1DE, 0x1DF, 0x2EE…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x1E87E8)  
  EN: (mapa)
- `0x1F124CC` `#92ea8e99` mapa traducido (puntero 0x1F7400) usa 2 piezas que el inglés no usaba (0xCF, 0xD9…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x1F7400)  
  EN: (mapa)
- `0x1F0F8D0` `#2ef95190` mapa traducido (puntero 0x7B6F14) usa 6 piezas que el inglés no usaba (0x10, 0x110, 0x114, 0x233, 0x313, 0x332…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x7B6F14)  
  EN: (mapa)
- `0x1F0F088` `#043bc414` mapa traducido (puntero 0x8CBD64) usa 2 piezas que el inglés no usaba (0x82, 0x228…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x8CBD64)  
  EN: (mapa)
### poke_sin_tilde (2)
- `0x157ED54` `#c1cdeb59` «POKEY» sin tilde: va «Poké…»  
  ES: ¡Debí imaginarlo, había un POKEY\nescondido ahí dentro!\pEn fin, gracias de todos modos por\nencargarte de él. Ahora mi arbusto por\lfin se podrá podar como es   
  EN: I should have known a POKEY was hiding\nin there!\pWell, thanks anyway for taking care of\nit. Now my bush can be trimmed properly.
- `0x157EDF8` `#6f4c5ccb` «POKEY» sin tilde: va «Poké…»  
  ES: MARIO examina el arbusto…\pEl POKEY SALVAJE ha saltado para atacar.  
  EN: MARIO inspects the bush…\pThe WILD POKEY leaped out to attack!
### reapuntado_falso (8)
- `0x34FF74` `#b04de147` palabra 7E 03 35 08 → 4B AD 5D 09 cambiada como si fuera puntero al texto movido «CAPTAIN TOAD»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 7E 03 35 08 → 4B AD 5D 09 cambiada como si fuera puntero al texto movido)  
  EN: CAPTAIN TOAD
- `0x373ABC` `#3d16dec8` palabra 47 43 37 08 → B5 0A 5F 09 cambiada como si fuera puntero al texto movido «E. GADD»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 47 43 37 08 → B5 0A 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: E. GADD
- `0x3821D8` `#9d3aa5dd` palabra A1 24 38 08 → F0 9D 5F 09 cambiada como si fuera puntero al texto movido «Right -> Left»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra A1 24 38 08 → F0 9D 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: Right -> Left
- `0x3825DC` `#5915d93c` palabra B5 28 38 08 → AF 9E 5F 09 cambiada como si fuera puntero al texto movido «Second Object...»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra B5 28 38 08 → AF 9E 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: Second Object...
- `0x801A88` `#409fdc49` palabra DD 88 88 08 → B8 F8 61 09 cambiada como si fuera puntero al texto movido «ZOOM {KEY_01}CANCEL»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra DD 88 88 08 → B8 F8 61 09 cambiada como si fuera puntero al texto movido)  
  EN: ZOOM {KEY_01}CANCEL
- `0x868C08` `#a71b8c43` palabra 61 69 19 08 → 00 00 50 09 cambiada como si fuera puntero al texto movido «♂\lüC\p»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 61 69 19 08 → 00 00 50 09 cambiada como si fuera puntero al texto movido)  
  EN: ♂\lüC\p
- `0xCEB08C` `#6d2185b0` palabra 77 77 30 08 → 87 94 59 09 cambiada como si fuera puntero al texto movido «Á’s {STR_VAR_2}\nby only a sma»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 77 77 30 08 → 87 94 59 09 cambiada como si fuera puntero al texto movido)  
  EN: Á’s {STR_VAR_2}\nby only a small margin.\pIt must be heartbreaking to come\nso close to victory only to fail.\pI wouldn’t be surprised if {STR_VAR_3}\nwere weep
- `0xD91684` `#f982dd45` palabra 77 8C 26 08 → 3B D7 52 09 cambiada como si fuera puntero al texto movido «Could I ask you to keep it dow»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 77 8C 26 08 → 3B D7 52 09 cambiada como si fuera puntero al texto movido)  
  EN: Could I ask you to keep it down to\na 3-on-3 match?
### rotulo_tabla (79)
- `0x8848DD` `#1eff4dcb` rótulo en inglés en una lista de punteros (0x941C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: AQUA
- `0x8848E2` `#f857e4e1` rótulo en inglés en una lista de punteros (0x9424) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MAGMA
- `0x8848F5` `#771ebbd9` rótulo en inglés en una lista de punteros (0x943C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: KYOGRE
- `0x88B107` `#66d04a77` rótulo en inglés en una lista de punteros (0xE38E4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MONO
- `0xE97AEE` `#abe86653` rótulo en inglés en una lista de punteros (0x218258) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: RANDOMIZER
- `0xE97AF9` `#ffc13864` rótulo en inglés en una lista de punteros (0x2182B0) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NUZLOCKE
- `0xE97B5A` `#21b3708a` rótulo en inglés en una lista de punteros (0x219D9C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NORMAL
- `0xE97BA6` `#21b3708a` rótulo en inglés en una lista de punteros (0x219FDC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NORMAL
- `0x2B965B` `#005defb5` rótulo en inglés en una lista de punteros (0x2B8034) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: LUIGI
- `0x2C498C` `#005defb5` rótulo en inglés en una lista de punteros (0x2C4794) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: LUIGI
- `0x2D6324` `#e8eb7d7c` rótulo en inglés en una lista de punteros (0x2D6178) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: JIMMY T.
- `0x3D9154` `#26bc51b8` rótulo en inglés en una lista de punteros (0x3D93C0) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CHAT
- `0x3D90CC` `#26bc51b8` rótulo en inglés en una lista de punteros (0x3D9598) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CHAT
- `0x884C74` `#cdac8365` rótulo en inglés en una lista de punteros (0x3E8F68) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MARIO
- `0x888880` `#3b6fdd89` rótulo en inglés en una lista de punteros (0x4C2EF8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: ETAIL
- `0x88B183` `#8f774334` rótulo en inglés en una lista de punteros (0x76FBBC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TATTLDEX
- `0x88B1A5` `#cdac8365` rótulo en inglés en una lista de punteros (0x76FBDC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MARIO
- `0x76FBA8` `#3f67e8f4` rótulo en inglés en una lista de punteros (0x76FC2C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DEBUG
- `0x2FBB07` `#64dcd709` rótulo en inglés en una lista de punteros (0x8191EC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: ODDISH
- `0x2FBB91` `#c210ded9` rótulo en inglés en una lista de punteros (0x819274) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CARVANHA
- `0x8878AB` `#c9ca21f5` rótulo en inglés en una lista de punteros (0x819394) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: WHEELIES
- `0x887D12` `#c2df12bd` rótulo en inglés en una lista de punteros (0x8196FC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: COLOSSEUM
- `0x887E21` `#ac535b81` rótulo en inglés en una lista de punteros (0x8199FC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MATCHUP
- `0x887A95` `#21b3708a` rótulo en inglés en una lista de punteros (0x819FC8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NORMAL
- `0x887B8E` `#73cadb41` rótulo en inglés en una lista de punteros (0x81A008) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MULTI
- `0x81A0DB` `#11c54474` rótulo en inglés en una lista de punteros (0x81A16C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: FUZZY
- `0x81A11A` `#61c94f3c` rótulo en inglés en una lista de punteros (0x81A1A4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TUFF PUFF
- `0x81A12F` `#1ad6ac83` rótulo en inglés en una lista de punteros (0x81A1B4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: STARBAG
- `0x81A13D` `#c823c625` rótulo en inglés en una lista de punteros (0x81A1C4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TOADY
- `0x81A14B` `#e5fd7867` rótulo en inglés en una lista de punteros (0x81A1D4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GHOSTMOUSE
- `0x81A8D9` `#5cf9e1ed` rótulo en inglés en una lista de punteros (0x81A940) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: WARIO WARE INC.
- `0x81A8E9` `#a64c2099` rótulo en inglés en una lista de punteros (0x81A948) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DIAMOND ACADEMY
- `0x81AB5E` `#a704383a` rótulo en inglés en una lista de punteros (0x81AC78) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TRIPLE AXEL
- `0x83674E` `#a9d89ae2` rótulo en inglés en una lista de punteros (0x837064) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TOAD TOWN
- `0x836767` `#e21452fa` rótulo en inglés en una lista de punteros (0x837074) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CLOUD CAP
- `0x83678A` `#25dbdcdb` rótulo en inglés en una lista de punteros (0x83708C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: KONG KAPITAL
- `0x8367C6` `#53d75ec5` rótulo en inglés en una lista de punteros (0x8370AC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MAIN STREET
- `0x8367E0` `#5a1f6efb` rótulo en inglés en una lista de punteros (0x8370BC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: JUNGLE VILLAGE
- `0x8368E9` `#d415a0fe` rótulo en inglés en una lista de punteros (0x8371B4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NATURE RESERVE
- `0x836BE6` `#d9d42d07` rótulo en inglés en una lista de punteros (0x83740C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: SHINY GALAXY
- `0x836C5E` `#b0b67a14` rótulo en inglés en una lista de punteros (0x837464) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: S.S. ANNE
- `0x836CAF` `#8f2e6160` rótulo en inglés en una lista de punteros (0x8374A4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: BANANA TEMPLE
- `0x836CCC` `#39c6ac7a` rótulo en inglés en una lista de punteros (0x8374B4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GLITTERING CAVE
- `0x836CFA` `#c83e137f` rótulo en inglés en una lista de punteros (0x8374CC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GREEN HILL ZONE
- `0x882910` `#97ab555f` rótulo en inglés en una lista de punteros (0x883318) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MARIOMON
- `0x88B61D` `#106a1c63` rótulo en inglés en una lista de punteros (0x8BDD58) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: VINNY
- `0x88B623` `#ea419067` rótulo en inglés en una lista de punteros (0x8BDD5C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MOREME
- `0x88C567` `#fd63c924` rótulo en inglés en una lista de punteros (0x8C340C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: KIRA
- `0x88C570` `#1cdcba58` rótulo en inglés en una lista de punteros (0x8C341C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: JOHN
- `0x88C57F` `#7a914bfa` rótulo en inglés en una lista de punteros (0x8C3434) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: ANNA
- `0x8C8A4C` `#a4942c26` rótulo en inglés en una lista de punteros (0x8C8AFC) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: SELECT
- `0x88C63C` `#005defb5` rótulo en inglés en una lista de punteros (0x8E1700) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: LUIGI
- `0x88C642` `#005defb5` rótulo en inglés en una lista de punteros (0x8E173C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: LUIGI
- `0xE9646C` `#ffc13864` rótulo en inglés en una lista de punteros (0xE964A4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: NUZLOCKE
- `0x88EBD5` `#e8eb7d7c` rótulo en inglés en una lista de punteros (0xE98708) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: JIMMY T.
- `0xE9859E` `#ad74d675` rótulo en inglés en una lista de punteros (0xE98718) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: WARIO
- `0x88EBDE` `#310508f8` rótulo en inglés en una lista de punteros (0xE98720) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: PENNY
- `0xE985A4` `#cfaf17c2` rótulo en inglés en una lista de punteros (0xE98730) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GONNA
- `0x88EBE4` `#9c6774f8` rótulo en inglés en una lista de punteros (0xE98738) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: ASHLEY
- `0x88EBEB` `#ad74d675` rótulo en inglés en una lista de punteros (0xE98750) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: WARIO
- `0x88FE08` `#72b92ca3` rótulo en inglés en una lista de punteros (0xE98758) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: WARIO WARE
- `0x88EC62` `#a64c2099` rótulo en inglés en una lista de punteros (0xE98770) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DIAMOND ACADEMY
- `0x88ECE0` `#a64c2099` rótulo en inglés en una lista de punteros (0xE98788) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DIAMOND ACADEMY
- `0x88ED62` `#a64c2099` rótulo en inglés en una lista de punteros (0xE987A0) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DIAMOND ACADEMY
- `0x88EFAF` `#39c6ac7a` rótulo en inglés en una lista de punteros (0xE98878) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GLITTERING CAVE
- `0x88F04A` `#a042311d` rótulo en inglés en una lista de punteros (0xE988A8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: THE PIT
- `0x88F052` `#8375842d` rótulo en inglés en una lista de punteros (0xE988B8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: BULLET KEY
- `0x88F14F` `#a8ef61db` rótulo en inglés en una lista de punteros (0xE988E8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: BOWSER KEY
- `0x88F3A9` `#53d75ec5` rótulo en inglés en una lista de punteros (0xE98950) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MAIN STREET
- `0x88E5BE` `#a64c2099` rótulo en inglés en una lista de punteros (0xE98B1C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: DIAMOND ACADEMY
- `0x88E5E5` `#53d75ec5` rótulo en inglés en una lista de punteros (0xE98B70) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MAIN STREET
- `0x88E5FC` `#e21452fa` rótulo en inglés en una lista de punteros (0xE98BA8) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CLOUD CAP
- `0x88E606` `#25dbdcdb` rótulo en inglés en una lista de punteros (0xE98BC4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: KONG KAPITAL
- `0x88D03F` `#d9d42d07` rótulo en inglés en una lista de punteros (0xE98C7C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: SHINY GALAXY
- `0x88E6E2` `#d9d42d07` rótulo en inglés en una lista de punteros (0xE98D68) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: SHINY GALAXY
- `0x14149D4` `#44d863e7` rótulo en inglés en una lista de punteros (0x140C2F4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GENERAL
- `0x88B0F1` `#b4bcb508` rótulo en inglés en una lista de punteros (0x140D7D0) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: IMPERIAL
- `0x88B102` `#ea5238fd` rótulo en inglés en una lista de punteros (0x140D924) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: FRLG
- `0x1414A2B` `#205c205f` rótulo en inglés en una lista de punteros (0x1414A48) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: FASTER
### tabla_ancho (5)
- `0x15FE000` `#4149481f` 39 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Volador  
  EN: Flying
- `0x15FE021` `#80e9a56c` 48 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Fantasma  
  EN: Ghost
- `0x15FE05D` `#a572b0af` 49 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Siniestro  
  EN: Dark
- `0x15FDFC6` `#9c8fd814` 158 px y el inglés más ancho de su tabla mide 150 (tabla 0x42AD14): medir en pantalla  
  ES: Fotodestrucción Apocalíptica  
  EN: Light That Burns The Sky
- `0x1602B6C` `#ef086387` 247 px y el inglés más ancho de su tabla mide 231 (tabla 0x7EA918): medir en pantalla  
  ES: Tortuga que cabalga sobre una nube. Lanza\nhuevos de Pinchón para atacar; al eclosionar se\nconvierten en Pinchones. En gran número,\nabruman rápido a sus enemi  
  EN: A turtle riding a cloud. It throws\nSpiny Eggs to attack, which eventually\nhatch and turn into Spinies; in large\nnumbers, they quickly overwhelm foes.
### tabla_entrada (2)
- `0x836767` `#e21452fa` entrada 1 de una tabla traducida igual que el inglés (tabla en 0x83706C, paso 8)  
  ES: CLOUD CAP
- `0x34539E` `#627c54f2` entrada 0 de una tabla traducida igual que el inglés (tabla en 0x8C6768, paso 4)  
  ES: Har har har har har!\nStay down, pincushion!
### texto_huerfano (8)
- `0x265F71` `#946bfdea` texto pegado tras un guion (msgbox de 0x265F3E) que sigue igual que en inglés («your»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: Hmm!\nYour {STR_VAR_1}…
- `0x280072` `#d3486ae9` texto pegado tras un guion (msgbox de 0x280069) que sigue igual que en inglés («hello»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: Hello world!
- `0x2CB59F` `#3c6ad13d` texto pegado tras un guion (msgbox de 0x2CB56C) que sigue igual que en inglés («boss»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo (guion fuera del grafo de mapas: comprobar que se usa)  
  ES: Shroob Boss
- `0x37FB2D` `#8f8098df` texto pegado tras un guion (msgbox de 0x37F6FA) que sigue igual que en inglés («steel»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: STEEL ROLLER
- `0x37FB3A` `#a704383a` texto pegado tras un guion (msgbox de 0x37F70A) que sigue igual que en inglés («triple»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: TRIPLE AXEL
- `0x37FB9D` `#0fda6ae8` texto pegado tras un guion (msgbox de 0x37F78A) que sigue igual que en inglés («energy»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: ENERGY BALL
- `0x37FBA9` `#6a3b1b95` texto pegado tras un guion (msgbox de 0x37F79A) que sigue igual que en inglés («buzz»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: BUG BUZZ
- `0x37FC00` `#2e8de1de` texto pegado tras un guion (msgbox de 0x37F81A) que sigue igual que en inglés («nasty»): el inventario lo tiene, pero «ingles» no lo ve por corto; traducirlo  
  ES: NASTY PLOT
### unidades (2)
- `0x884DAB` `#4f5f8d91` unidades imperiales de la Pokédex: la ES oficial usa «??,? m» (coma decimal, m y kg); mirar también el código que pinta los valores reales  
  ES: ??’??”
- `0x884DB2` `#bb6f6700` unidades imperiales de la Pokédex: la ES oficial usa «???,? kg» (coma decimal, m y kg); mirar también el código que pinta los valores reales  
  ES: ????.? lbs.

## DUDOSO (puntero casual probable: solo si se ve en el juego)

### espacios (1)
- `0x80E204` `#10323160` doble espacio  
  ES: ì   Pokéseñuelo  
  EN: ì   Poké Toy
### flecha (1)
- `0xD68B1` `#2c02fa84` palabra suelta en la última línea: «X{DYN_F3}»  
  ES: ♂t{DYN_8B}\lX{DYN_F3}
### ingles (23)
- `0x866F80` `#a56eaa11` sin traducir  
  ES: What?\n{STR_VAR_1} is evolving!
- `0x299A88` `#cd48de4f` sin traducir  
  ES: young explorer…\pYour love of adventure seems to come\ndeep from within your heart…\pYes… You are exactly as I was in\nmy own youth…\p… … …Ah…\pThe passionate!\
- `0x309F43` `#196ee03c` sin traducir  
  ES: Greetings!\nIt’s time for POKéMON NEWS.\pSLATEPORT’s most popular kind of guy,\nthe ENERGY GURU, is in the news again!\pHe promises to, “Stupendously go for\nit
- `0x343314` `#e62de8a5` sin traducir  
  ES: Another POKéMON may prefer to protect\nitself from any harm.\pYet another may enjoy vexing or\nconfounding its foes.\pDepending on its nature, a POKéMON\nwill h
- `0x252D54` `#4e78067a` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Well, well, what have we here?\nA most energetic customer!\pMe? You may call me RYDEL.\nI’m the owner of this cycle shop.
- `0x223030` `#0eec4acb` sin traducir  
  ES: If not, my name’s SCOTT.\pI just saw TEAM AQUA run away from\nhere like they were stung.\pLet me guess--you drove them away?
- `0x231BEA` `#53d09220` sin traducir  
  ES: in the POKéNAV.
- `0x2824A0` `#73ea5784` sin traducir  
  ES: You fair-weather fans should stick\nto cheering for some GYM LEADER!\pThe DOME ACE is mine!\nThe only idol for me!
- `0x331E08` `#3d0836dc` sin traducir  
  ES: I… I left my uncle’s place in\nVERDANTURF without telling anyone.\pI wonder if he’s furious with me…\p{PLAYER}, you understand how\nI feel, don’t you?
- `0x334660` `#ffc7bef6` sin traducir  
  ES: So I thought maybe I could ask you for\nadvice because you’re so famous.\p{PLAYER}, could you give me advice?
- `0x34EB38` `#c8f01614` sin traducir  
  ES: but I don’t think I’ll ever win against\lyou MARIO!\pA winner needs their prize, but I’ll need\nto see TIPTRON first. Come talk to me\lagain when it’s in your p
- `0x33CC03` `#890f4ac4` sin traducir  
  ES: Á?\nWaaaaah!\pOh! I’m so sorry, {PLAYER}!\nYou’ve made me so happy by deciding\lthe move, I’m crying…\pSnivel…\nThank you so much!
- `0x335522` `#7fff2006` sin traducir  
  ES: The question I have is…\pIf I were to take a BATTLE TOWER\nchallenge, which way should I go?\pLevel 50 or Open Level?\nWhich suits me more?
- `0x33ED16` `#a46c73b7` sin traducir  
  ES: Á\pThat… That’s fabulous!\nIt’s dignified and cool! I claim it!\p…Listen, I think I’m getting decent\nat this, huh?\pSo, I’m thinking of challenging other\nTRAI
- `0x331355` `#5150ed2b` sin traducir  
  ES: MR. BRINEY retired as a SAILOR,\nbut I still see him out on the sea\lwith his pet PEEKO sometimes.\pI guess he must love\nthe sea still.
- `0x30A621` `#cc283e2c` sin traducir  
  ES: arrived!\pCould you be lucky at the SLOTS\nand ROULETTE?\pTime is limited and has almost run out.\nThe location is MAUVILLE CITY.\pThat’s the news on POKéMON NE
- `0x2240D0` `#45418155` sin traducir  
  ES: Here, this is the KEY to get into\nNEW MAUVILLE.
- `0x280360` `#3e46c7d2` sin traducir  
  ES: Something’s come up, so I have to\ndisembark, but am I glad to see you!\pCongratulations, LEAGUE CHAMPION!\pThere’s a place I’d like to invite\nsomeone like you
- `0x320738` `#21f3dc82` sin traducir  
  ES: that’s a part of PACIFIDLOG!
- `0x9399A5` `#d830f7fc` sin traducir  
  ES: TRAINERS to SOOTOPOLIS CITY.\p…Let me give you a secret\npassword for a survey:\p“GIVE ME\nAWESOME TRAINER”\pWrite that in on a survey and send\nit to the WIREL
- `0x246703` `#118ca2c4` sin traducir  
  ES: weakened POKéMON.\pVERDANTURF is the only place you can\nbuy it.
- `0x33CCC4` `#509640f0` sin traducir  
  ES: I like either of the moves\n{STR_VAR_2} or {STR_VAR_3}.\lWhat’s your recommendation?
- `0x27413F` `#d1026b51` inglés en la ROM traducida  
  ES: Please, come see me again for\na rematch.

## Tipo de comprobación

Los niveles originales se conservan. Un riesgo visual o de acceso requiere su evidencia; cero errores no acredita las variantes sin probar.

| categoría | casos |
|---|---:|
| acceso_dudoso | 47 |
| editorial | 28 |
| funcional | 148 |
| visual | 17 |

Procedencia y cobertura: `barrido_procedencia.json`; detalle: `barrido_clasificado.json`.
