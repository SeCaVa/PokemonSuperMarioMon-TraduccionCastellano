# Barrido automático

- ROM barrida: supermariomon_es.gba, CRC32 4E95DA07
- ROM supermariomon_es.gba (BPEE, EM): 20552 textos apuntados; emparejado con el inglés: sí (23905 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 28, listados aparte y sin contar
- Motor: em
- Combate con nombres reales: especie «Kangaskhan» 60 px, habilidad «LOACA NUEVA DONK» 90 px, movimiento «Envidia Ardiente» 86 px
- descripcion_mochila: no se encontró la tabla de objetos
- lz77_desbordado: 0 flujos LZ77 desbordados
- nombres en minúscula: 24 rótulos de estadística, 11 nombres de bolsillo, 0 objetos
- plural_cfru: 0 objetos, 0 formas mal formadas vigiladas
- signo_fuera_de_color: 0 ERROR, 0 AVISO
- variante_pieza_grafica: 3685 LZ77 ingleses, emparejados por sitio, 3610 sin tocar, 55 traducidos con piezas propias, 0 variantes sin traducir
- variante_pieza_grafica (sin comprimir): 1485 ventanas gráficas cambiadas, 5 variantes sin traducir
- bufer_descripcion_habilidad: EM imprime la descripción sin búfer, no aplica
- nombre_oficial_abreviado: movimiento 879 nombres (campo 17 bytes, 76 px), 9 abreviados que caben
- nombre_oficial_abreviado: habilidad 301 nombres (campo 17 bytes, 87 px), 0 abreviados que caben
- nombre_oficial_abreviado: especie 387 nombres (campo 11 bytes, 57 px), 0 abreviados que caben
- puntero_en_direccion_inglesa: 12072 traslados, 52 punteros sin cambiar a ellos, 0 en bloque tocado
- habilidades: tabla 0x42D016 (paso 17, 301 ids)
- Iconos de objetos: 791 entradas; cobertura completa; 0 cambios autorizados
- Nombres oficiales: especie 0, movimiento 351, habilidad 77, objeto 247
- Easy Chat: 18 listas, 998 palabras, 1008 puestos con oficial de la vanilla ES
- Frases del Frente Batalla: no encontradas en la ROM castellana
- Textos de la vanilla emparejados inglés → castellano: 3372
- Gráficos LZ77 que cambian entre vanilla EN y ES: 66

**0 ERROR · 317 AVISO · 133 aceptados en excepciones** (· 27 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | codigos | 1 | Comodines perdidos, color inicial no repuesto |
| AVISO | combate_real | 50 |  |
| AVISO | easychat | 1 | ~880 palabras del Easy Chat en inglés (Lazarus) |
| AVISO | espacios | 5 | Dobles espacios y palabras repetidas en RR |
| AVISO | flecha | 27 | Flecha cortada / cajas que no caben (todas las traducciones) |
| AVISO | frase_variantes | 1 |  |
| AVISO | genero_jugador | 74 | «¡Bienvenido!» ×15 en SoulGold, «¿Estás loco?» de Nyx (Odyssey), 13-nov |
| AVISO | grafico_ingles | 8 | Buscador de la Pokédex, DexNav y «TUNING» de SoulGold (smol); Casino: «CREDIT», «A:FLAP», «PRESS A» y el fondo del Pachinko sin comprimir («CREDITS») |
| AVISO | grafico_ingles_pantalla | 1 | Derby del Casino de SoulGold: rótulos que solo se forman con el tilemap (BET, PAYOUT, SPECIES…); fondos montados de los minijuegos |
| AVISO | hijo_genero | 4 | «hija/hijo» al revés en boca de los padres del rival de otro sexo (SoulGold: comodín de género invertido) |
| AVISO | ingles | 9 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |
| AVISO | ingles_literal | 8 | Lazarus 0.995: « was made!» de la Licuadora en inglés (literal de ldr 0xD7974, texto corto que no ve «ingles») |
| AVISO | interjeccion_ingles | 4 | «Guh», «Nah», «Ack» (Ghost Grey), «Huah», «Yeehaw» (Unbound), 11-nov |
| AVISO | nombre_en_ingles | 6 | SoulGold v0.76: «Wellspring Mask» en inglés dentro de su descripción (la tabla dice Máscara Fuente); Unbound «Magnolia Cafe» |
| AVISO | nombre_oficial_abreviado | 9 | Radical Red v1.01 «Tablilla Deb.» (Tablets of Ruin) con campo de 17 bytes: «Tablilla Debacle» cabía |
| AVISO | palabra_partida_guion | 21 | SoulGold «eléc-/trico» 0x1FFDCEC, Odyssey v0.21: palabra partida con guion a final de línea |
| AVISO | pegados | 2 | «rivalaudino», «hundidCharmander» |
| AVISO | pieza_pisada | 4 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | plural_cfru | 4 | Unbound v1.13 «Polvo Máx.s» y Radical Red v1.01 «Imánes»/«Pociónes»: el plural inglés del CFRU añade «s» a cualquier nombre de objeto |
| AVISO | poke_sin_tilde | 2 | «Poke Ball» sin tilde en Ghost Grey |
| AVISO | reapuntado_falso | 4 | Odyssey: título con teselas rotas, código de combate, sonido y movimientos pisados al reapuntar textos movidos (118 sitios) |
| AVISO | rotulo_tabla | 56 |  |
| AVISO | tabla_ancho | 8 | Rótulos de menú y ficha que no caben («Guardar partic…», Mandíb. Fuerte) |
| AVISO | tabla_ingles_suelta | 1 | Hyper Emerald v0.41: «Twinleaf», «Cool move», «Cleared the Dark Tower» en inglés (entradas de tablas traducidas, sin FF delante) |
| AVISO | unidades | 2 |  |
| AVISO | variante_pieza_grafica | 5 | Unbound v1.03: barra de vida 0xD11BC4, «HP» → «PS» en las piezas 1-2 y la variante de otra paleta (piezas 0 y 65) seguía «HP» |
| DUDOSO | espacios | 1 | Dobles espacios y palabras repetidas en RR |
| DUDOSO | flecha | 2 | Flecha cortada / cajas que no caben (todas las traducciones) |
| DUDOSO | ingles | 24 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |

## ERROR


## AVISO

### codigos (1)
- `0x160D55D` `#6a528133` comodines distintos al inglés: faltan [], sobran ['SUPER_ER']  
  ES: 1.{SUPER_ER} turno: cava.\n2.º turno: ataca.  
  EN: Digs underground\nthe 1st turn, then\nstrikes next turn.
### combate_real (50)
- `0x1615446` `#5d0db854` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· está concentrándose!»  
  ES: ¡{PH_10} está concentrándose!  
  EN: {PH_10} is getting\npumped!
- `0x1615612` `#4d243dc4` línea de 289 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 189 px): «¡· ha acumulado RESERVA ·!»  
  ES: ¡{PH_0F} ha acumulado RESERVA {PH_00}!  
  EN: {PH_0F} stockpiled\n{PH_00}!
- `0x1615A0B` `#7fd6af29` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· sufre daño por las PÚAS!»  
  ES: ¡{PH_13} sufre daño por las PÚAS!  
  EN: {PH_13} is hurt\nby spikes!
- `0x1615B24` `#2fa0e7c5` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha eliminado las PÚAS!»  
  ES: ¡{PH_0F} ha eliminado las PÚAS!  
  EN: {PH_0F} blew away\nspikes!
- `0x1615BB0` `#dfd9ef03` línea de 212 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· se ha convertido en»  
  ES: ¡{PH_10} se ha convertido en\nel centro de atención!  
  EN: {PH_10} became the\ncenter of attention!
- `0x1615C90` `#c0b96d5d` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en la MOFA!»  
  ES: ¡{PH_10} ha caído en la MOFA!  
  EN: {PH_10} fell for\nthe Taunt!
- `0x1616374` `#1222422a` línea de 274 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 206 px): «¡· ha sufrido daño por ·»  
  ES: ¡{PH_0F} ha sufrido daño por {PH_00}\nde {PH_10}!  
  EN: {PH_0F} was hurt by\n{PH_10}’s {PH_00}!
- `0x1617755` `#026c5a61` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha aguantado el golpe»  
  ES: ¡{PH_10} ha aguantado el golpe\nusando {PH_19}!  
  EN: {PH_10} endured\nthe hit using {PH_19}!
- `0x16177C3` `#b6561318` línea de 209 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha sido gravemente»  
  ES: ¡{PH_11} ha sido gravemente\nenvenenado por {PH_16}!  
  EN: {PH_11} was badly\npoisoned by the {PH_16}!
- `0x1617840` `#9c899471` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha sido identificado!»  
  ES: ¡{PH_10} ha sido identificado!  
  EN: {PH_10} was\nidentified!
- `0x1617BC9` `#ad015b65` línea de 237 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· ha quedado atrapado por»  
  ES: ¡{PH_10} ha quedado atrapado por\nun remolino de magma!  
  EN: {PH_10} became\ntrapped by swirling magma!
- `0x1617C3B` `#0e35d935` línea de 239 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su guardia»  
  ES: ¡{PH_0F} ha compartido su guardia\ncon el objetivo!  
  EN: {PH_0F} shared its\nguard with the target!
- `0x1617C69` `#2fe160a0` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su poder»  
  ES: ¡{PH_0F} ha compartido su poder\ncon el objetivo!  
  EN: {PH_0F} shared its\npower with the target!
- `0x1617CF6` `#ad847784` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha sido lanzado al aire!»  
  ES: ¡{PH_10} ha sido lanzado al aire!  
  EN: {PH_10} was hurled\ninto the air!
- `0x1617D5E` `#b70b882f` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 153 px): «¡· ha caído en picado!»  
  ES: ¡{PH_10} ha caído en picado!  
  EN: {PH_10} fell\nstraight down!
- `0x1617D76` `#b41527f7` línea de 225 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 197 px): «¡· se ha transformado en»  
  ES: ¡{PH_10} se ha transformado en\ntipo {PH_00}!  
  EN: {PH_10} transformed\ninto the {PH_00} type!
- `0x1617D99` `#617ef9f3` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 178 px): «¡· ha adquirido Simple!»  
  ES: ¡{PH_10} ha adquirido Simple!  
  EN: {PH_10} acquired\nSimple!
- `0x1617F3F` `#9699a2a4` línea de 264 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · se ha agotado!»  
  ES: ¡{PH_00} de {PH_0F} se ha agotado!  
  EN: {PH_0F}’s {PH_00}\nwore off!
- `0x16183B0` `#133a7365` línea de 215 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· por fin se ha puesto»  
  ES: ¡{PH_0F} por fin se ha puesto\nlas pilas!  
  EN: {PH_0F} finally got\nits act together!
- `0x161860E` `#773386e6` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «¡· ha sido envenenado!»  
  ES: ¡{PH_13} ha sido envenenado!  
  EN: {PH_13} was poisoned!
- `0x1618626` `#0d581019` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_13} ha quedado atrapado en\nuna RED VISCOSA!  
  EN: {PH_13} was\ncaught in a Sticky Web!
- `0x1618702` `#20fcba3b` línea de 288 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no puede subir más!»  
  ES: ¡{PH_00} de {PH_10} no puede subir más!  
  EN: {PH_10}’s {PH_00}\nwon’t go higher!
- `0x1618CBB` `#f9db754c` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en el AMAGO!»  
  ES: ¡{PH_10} ha caído en el AMAGO!  
  EN: {PH_10} fell for\nthe feint!
- `0x1618DEF` `#bf2fe1ff` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 180 px): «¡· se cura gracias al CAMPO»  
  ES: ¡{PH_0F} se cura gracias al CAMPO\nDE HIERBA!  
  EN: {PH_0F} is healed\nby the grassy terrain!
- `0x1618EF9` `#0c142bff` línea de 227 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 205 px): «¡· ha usado el movimiento»  
  ES: ¡{PH_0F} ha usado el movimiento\nindicado por {PH_00}!  
  EN: {PH_0F} used the move\ninstructed by {PH_00}!
- `0x1617F58` `#dcdd4c03` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 155 px): «¡· puede volver a usar»  
  ES: ¡{PH_0F} puede volver a usar\nmovimientos de sonido!  
  EN: {PH_0F} can\nuse sound-based moves again!
- `0x1619040` `#92db0658` línea de 221 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· ha curado el problema»  
  ES: ¡{PH_0F} ha curado el problema\nde {PH_10}!  
  EN: {PH_0F} cured\n{PH_10}’s problem!
- `0x161911B` `#d942f41e` línea de 235 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 191 px): «¡· se ha enamorado gracias»  
  ES: ¡{PH_13} se ha enamorado gracias\na {PH_16}!  
  EN: {PH_13} fell in love\nfrom the {PH_16}!
- `0x1619163` `#cfefbc97` línea de 257 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no ha bajado!»  
  ES: ¡{PH_00} de {PH_10} no ha bajado!  
  EN: {PH_10}’s {PH_00}\nwas not lowered!
- `0x16191E3` `#adcb2e1f` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura oscura!»  
  ES: ¡{PH_13} irradia un aura oscura!  
  EN: {PH_13} is radiating\na dark aura!
- `0x16191FF` `#d9536c6e` línea de 233 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura feérica!»  
  ES: ¡{PH_13} irradia un aura feérica!  
  EN: {PH_13} is radiating\na fairy aura!
- `0x161921C` `#d228f2a7` línea de 240 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 196 px): «¡· ha invertido las auras de»  
  ES: ¡{PH_13} ha invertido las auras de\ntodas las demás CAPTURAS!  
  EN: {PH_13} reversed all\nother Pokémon’s auras!
- `0x1619254` `#ab11cd60` línea de 217 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· se está adormilando!»  
  ES: ¡{PH_13} se está adormilando!  
  EN: {PH_13} is drowsing!
- `0x1619409` `#66b888f7` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 184 px): «¡· se ha librado de la MOFA!»  
  ES: ¡{PH_13} se ha librado de la MOFA!  
  EN: {PH_13} shook off\nthe taunt!
- `0x1619683` `#19a7b390` línea de 238 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 192 px): «¡· sale del combate gracias»  
  ES: ¡{PH_13} sale del combate gracias\na {PH_16}!  
  EN: {PH_13} is switched\nout with the {PH_16}!
- `0x16196C8` `#e6710483` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 143 px): «¡· ya no está sometido»  
  ES: ¡{PH_0F} ya no está sometido\na TORMENTO!  
  EN: {PH_0F} is\ntormented no more!
- `0x1619B4B` `#141157af` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 166 px): «¡El tipo de · ha cambiado»  
  ES: ¡El tipo de {PH_13} ha cambiado\na {PH_00}!  
  EN: {PH_13}’s type\nchanged to {PH_00}!
- `0x1619BC1` `#ab1602a1` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· se ha vuelto más débil»  
  ES: ¡{PH_10} se ha vuelto más débil\nal fuego!  
  EN: {PH_10} became\nweaker to fire!
- `0x1619BE6` `#4b787835` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 179 px): «¡· está a punto de recibir»  
  ES: ¡{PH_10} está a punto de recibir\nel ataque de su {PH_00}!  
  EN: {PH_10} is about\nto be attacked by its {PH_00}!
- `0x1615329` `#98639cec` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_10} ha quedado atrapado en\nun CEPO!  
  EN: {PH_10} got trapped\nby a snap trap!
- `0x1619CFD` `#37db8208` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha empezado a calentar»  
  ES: ¡{PH_0F} ha empezado a calentar\nsu pico!  
  EN: {PH_0F} started\nheating up its beak!
- `0x1619449` `#23e0a3d4` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· se rodea de su Z-Power!»  
  ES: ¡{PH_0F} se rodea de su Z-Power!  
  EN: {PH_0F} surrounds\nitself with its Z-Power!
- `0x1619465` `#80018e88` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· desata su movimiento Z»  
  ES: ¡{PH_0F} desata su movimiento Z\ncon toda su fuerza!  
  EN: {PH_0F} unleashes\nits full-force Z-Move!
- `0x161956B` `#4ad3d3cb` línea de 219 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡· ha restaurado sus PS»  
  ES: ¡{PH_13} ha restaurado sus PS\ngracias a su Z-Power!  
  EN: {PH_13} restored its\nHP using its Z-Power!
- `0x1619D67` `#b0270a5b` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· ha conseguido expulsar»  
  ES: ¡{PH_0F} ha conseguido expulsar\nel veneno!  
  EN: {PH_0F} managed to\nexpel the poison!
- `0x161A0A4` `#1b96a15f` línea de 234 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡El efecto de RESERVA de ·»  
  ES: ¡El efecto de RESERVA de {PH_0F}\nse ha agotado!  
  EN: {PH_0F}’s stockpiled\neffect wore off!
- `0x161751E` `#fc580c84` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 208 px): «¡· de · ha curado»  
  ES: ¡{PH_16} de {PH_13} ha curado\nsu congelación!  
  EN: {PH_13}’s {PH_16}\nhealed its frostbite!
- `0x161A2D2` `#a555023f` línea de 242 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· ha copiado los cambios de»  
  ES: ¡{PH_13} ha copiado los cambios de\nestadísticas de su rival!  
  EN: {PH_13} copied its\nopponent’s stat changes!
- `0x161A39D` `#11212821` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «· espera el movimiento»  
  ES: {PH_0F} espera el movimiento\nde {PH_0E}…{PAUSE 10}  
  EN: {PH_0F} is waiting for\n{PH_0E}’s move…{PAUSE 10}
- `0x161A45B` `#7d19a0b2` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 177 px): «¡· ha sufrido daño por el mar»  
  ES: ¡{PH_0F} ha sufrido daño por el mar\nde fuego!  
  EN: {PH_0F} was hurt\nby the sea of fire!
### easychat (1)
- `0x82DF54` `#1bcfda09` palabra del Easy Chat exclusiva del hack igual que el inglés: traducir o confirmar que se dice igual en castellano  
  ES: TATTLEDEX
### espacios (5)
- `0x1635522` `#78f3054b` doble espacio  
  ES: Ésta es la FICHA de ENTRENADOR\nde {DYN_00} {DYN_01}…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIEMPO J.:    {DYN_04}:{DYN_05}\p  
  EN: This is {DYN_00} {DYN_01}’s\nTRAINER CARD…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIME:    {DYN_04}:{DYN_05}\p
- `0x162322A` `#95403b2c` doble espacio  
  ES: {KEY_0A}EVOS  {KEY_00}VER  {KEY_04}FORMAS  
  EN: {KEY_0A}EVOs  {KEY_00}CHECK  {KEY_04}FORMs
- `0x1623637` `#dc58e35c` doble espacio  
  ES: {KEY_00}MODO FORMA  {KEY_04}EVOS  
  EN: {KEY_00}FORM MODE  {KEY_04}EVOs
- `0x15D83D9` `#fee4347d` palabra repetida: «EE ee»  
  ES: ¡EE ee aa! (Vas a tener que ganar\nCOMBATES SALVAJES si quieres llegar a\lalgún sitio en este reino.\p¡Y si no puedes mover una roca,\ngolpea el bloque “!” para  
  EN: EE ee aa! (You’re gonna have to win WILD\nBATTLES if you wanna get anywhere in\lthis kingdom.\pOh and if you can’t move a boulder, hit\nthe ! block to reset it!
- `0x15F3554` `#7d95f7a5` espacio antes de signo  
  ES: ¡Dato curioso número 4!\pAlgunos sprites shiny tienen referencias\no detalles secretos.\p¿Oh, esperas que te diga cuáles son?\nEso le quita la gracia.\p¿No me c  
  EN: Fun Fact Number 4!\pSome shiny sprites have references or\nsecret details!\pOh, do you expect me to say what they\nare? That takes away the fun of it\pDon’t bel
### flecha (27)
- `0x1638C32` `#6f7eb44a` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: Éste es el archiconocido\nHALL de las CLASIFICACIONES.\pAquí es donde inmortalizamos a los\nENTRENADORES que dejan récords\linolvidables en el FRENTE de BATALLA  
  EN: This is the RANKING HALL.\pThis is where we recognize the immortal\nTRAINERS who left great records in\lBATTLE FRONTIER events.
- `0x2B5C62` `#756d9ebb` línea de 230 px > 216 (caja): «SaveBlock1 size: ·b/·b.» (el inglés tampoco cabe con el comodín estimado: seguramente es un número o nombre corto; mirar en pantalla)  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x1583D76` `#c45376aa` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x1583D76` `#c45376aa` palabra suelta en la última línea: «“{STR_VAR_1}”.»  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x1643919` `#2601b46c` palabra suelta en la última línea: «POKéMON.»  
  ES: ¡Saludos a nuestros telespectadores!\nEs la hora de las NOTICIAS POKéMON.\pEl chico más famoso de CIUDAD\nPORTUAL, el gran CURRO,\lvuelve a estar en portada.\pA  
  EN: Greetings!\nIt’s time for POKéMON NEWS.\pSLATEPORT’s most popular kind of guy,\nthe ENERGY GURU, is in the news again!\pHe promises to, “Stupendously go for\nit
- `0x1FB762C` `#dd10111f` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¿Eh? ¿Me hablas a mí?\nSoy el PROGRAMADOR.\pMe pregunto cómo serán las\nTRAGAPERRAS por aquí…\pPor cierto, la traducción al castellano\nes obra de {STR_VAR_1}.
- `0x1639A97` `#4cd0b917` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¿Qué pasa, qué pasa?\pHe visto a un tipo muy sospechoso\nmerodeando por el LABORATORIO del\lPROF. COZMO…  
  EN: Something’s happening,\nand I don’t like it!\pI’ve seen shady characters wandering\nin and out of PROF. COZMO’s home…
- `0x163A84E` `#11624ac0` línea que acaba en «la» (corte tras artículo/pronombre)  
  ES: ¿Qué es lo que está de moda? ¡Pues\n“{STR_VAR_1}”, claro!\p¡No puedo imaginarme lo que sería la\nvida sin “{STR_VAR_1}”!  
  EN: What’s in vogue? Why, it has to be\n“{STR_VAR_1}”!\pI can’t imagine what life would be like\nwithout “{STR_VAR_1}”!
- `0x163BA0C` `#487526ee` palabra suelta en la última línea: «equilibrada.»  
  ES: ¿Quieres un consejo?\pDebes entrenar POKéMON\nde distintos tipos de manera\lequilibrada.\pNo es buena idea tener un único\nPOKéMON fuerte.\pSi su tipo le pone e  
  EN: Want a tip for battling?\pI’d say it’s raising different kinds\nof POKéMON in a balanced manner.\pIt’s no good to make just one\nPOKéMON strong.\pIf it has a ty
- `0x163BC0D` `#e405d3b6` palabra suelta en la última línea: «fuertes.»  
  ES: ¡Chubidubidú!\pAlgunos me llaman el “MACHACARROCAS”,\npero me parece que no es respetuoso.\pMerezco más consideración. Algo así\ncomo el “MAESTRO GOLPE ROCA”.\p  
  EN: Woohoo!\pI hear people call me the ROCK SMASH\nGUY, but I find that sort of degrading.\pI think I deserve a bit more respect,\nlike maybe the ROCK SMASH DUDE.\p
- `0x163BDA9` `#28f184f5` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¿Sabes que puedes luchar contra un\namigo en el COLISEO?\pCuando consigues un récord, lo ponen\nen la pared para que lo vean todos.\pImagínate el papelón si pie  
  EN: Did you know that you can link battle\nat the COLOSSEUM here?\pThey put up your record on the wall\nfor everyone to see.\pIt’s embarrassing if you lose more\nof
- `0x163D91D` `#c5a99a64` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\pCon este METEORITO, lo del \nMONTE CENIZO va a…  
  EN: Hehehe!\pWith this METEORITE, that thing in\nMT. CHIMNEY will…
- `0x1642BAD` `#ee4a5b2d` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Eh!\n¡Tu cara me suena!\p¡Si estás por aquí, seguro que\npretendes volver a fastidiarnos!\pMequetrefe, ¿de veras piensas\nque puedes vencer al EQUIPO AQUA?\p¡P
- `0x163E29E` `#4ad19ba2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Aquí ponemos a prueba la valentía\nde los ENTRENADORES!\p¡Te doy la bienvenida\na la PIRÁMIDE BATALLA!\pYo soy el guía de las\nEXPEDICIONES de COMBATES.  
  EN: Where the courage of TRAINERS\nis put to the test!\pWelcome to the BATTLE PYRAMID!\pI am your guide to\nthe Battle Quest.
- `0x163E669` `#4c4e24f2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Eh, qué tal! Si quieres saber algo sobre\nel FRENTE de BATALLA, yo soy tu hombre.\pSe puede decir que soy\nel FOROFO del FRENTE.\pSólo para asegurarme,\ntú ent  
  EN: Howdy! When it comes to news about\nthe BATTLE FRONTIER, I’m no. 1.\pYou can think of me as\nthe FRONTIER MANIAC.\pJust checking, but you are a TRAINER,\nisn’t 
- `0x163E79F` `#53940c3f` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\n¡Yo puedo decirte lo que piensan los\lPOKéMON sobre esto de los combates!\pPorfa, ¿me dejas ver tus POKéMON?  
  EN: Ehehe!\nI can tell what POKéMON are thinking!\pPlease!\nCan I see your POKéMON?
- `0x163EB3F` `#dbbd5cf1` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Antes ha estado aquí alguien con un \nPOKéMON que no había visto nunca!\pPor lo menos nadie me habló de él\nen la ESCUELA de ENTRENADORES.\pYa me gustaría sabe  
  EN: There was someone here using a \nPOKéMON I’ve never seen before.\pI never learned about it at\nTRAINER’S SCHOOL at least.\pI wonder where you can catch POKéMON\
- `0x163EE45` `#e6c04716` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Soy el BUSCATESOROS MARINOS!\pSoy ese increíble tipo que bucea en las\nprofundidades oceánicas en busca de\lfabulosos tesoros sumergidos.  
  EN: I’m the DIVING TREASURE HUNTER!\pI’m the awesome dude who makes\ndeep-sea dives to gather treasures\lresting at the bottom.
- `0x163EEF0` `#7e59ad7d` línea que acaba en «os» (corte tras artículo/pronombre)  
  ES: Hay una copia de SUPER MARIO BROS. 3\nen la NES.\pAl lado hay otra copia de\nSUPER MARIO BROS. 3 con una nota.\p“¡Enhorabuena, CAMPEÓN C.A.P. LUIGI!\n¡Espero qu  
  EN: There’s a copy of SUPER MARIO BROS. 3\nin the NES.\pThere’s another copy of SUPER MARIO\nBROS. 3 next to it with a note attached.\p’Congratulations C.A.P. CHAMP
- `0x1584973` `#fd413678` palabra suelta en la última línea: «SETANUBE.»  
  ES: ¡Uuuuh, porque mola! Y es que no\ntengo tanta distancia con la TIENDA\lSETANUBE.\p¡Asúmelo, no voy a parar! Mejor\ninstala un tragaluz en vez de arreglar\lel ag  
  EN: Uuuuh, because it’s awesome?\nAnd I don’t have that kind of\ldistance with the CLOUD CAP MART.\pJust face it, I’m not going to stop.\nYou should just install th
- `0x164007A` `#cd25ff6a` línea que acaba en «mi» (corte tras artículo/pronombre)  
  ES: ¿Qué es esto?\n¿Qué he hecho?\p¡Anda, qué guay! Me he construido mi\npropio cuartel general aquí gracias a\lun movimiento POKéMON.\p¡Tengo una idea! Te daré est  
  EN: What’s that?\nWhat am I doing?\pI’m thinking about making my own room\nhere using a POKéMON move.\pI know! I’ll give you this TM.\nWill you use it to make your 
- `0x164018A` `#4352997d` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Hola! Tú has participado en un\nCONCURSO POKéMON, ¿verdad?\lSe ve por los POKéMON que tienes.\pSoy reportero. Trabajo en una historia\nsobre los CONCURSOS POKé  
  EN: Oh, hello! You were in a POKéMON\nCONTEST, weren’t you?\lIt’s easy to tell from your POKéMON.\pI’m a reporter. I’m working on a story\non POKéMON CONTESTS.\pIf 
- `0x15EBF36` `#02bf161f` palabra suelta en la última línea: «entiendes.»  
  ES: ¿Piensas subir al segundo piso?\nUn consejo: no tengas miedo de caerte.\p¡Ah! Y siempre puedes HUIR de vuelta\na esta zona de descanso, tú ya me\lentiendes.  
  EN: You thinking of proceeding to the\nsecond floor? A word of advice: don’t\lbe afraid to fall down.\pOh, and you can also always ESCAPE back\nto this rest area, i
- `0x15EBF36` `#02bf161f` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: ¿Piensas subir al segundo piso?\nUn consejo: no tengas miedo de caerte.\p¡Ah! Y siempre puedes HUIR de vuelta\na esta zona de descanso, tú ya me\lentiendes.  
  EN: You thinking of proceeding to the\nsecond floor? A word of advice: don’t\lbe afraid to fall down.\pOh, and you can also always ESCAPE back\nto this rest area, i
- `0x1641714` `#6f3abfe4` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x1641A46` `#0927baeb` línea que acaba en «lo» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
- `0x1641A46` `#0927baeb` línea que acaba en «tu» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
### frase_variantes (1)
- `0x1616FDF` `#f19b1256` «{PH_20} sent out\n{RIVAL}!» tiene 3 traducciones: «¡{PH_20} envió\na {RIVAL}!» ×3 (0x1616FDF, 0x1617034, 0x1617024); «¡{RIVAL} es la CAPTURA enviada \npor {PH_1C} {PH_1D}!» ×2 (0x1616F81, 0x161B99A); «¡{PH_1C} {PH_1D} ha sacado\na {PH_00}!» ×1 (0x1616FC8)  
  ES: ¡{PH_20} envió\na {RIVAL}!  
  EN: {PH_20} sent out\n{RIVAL}!
### genero_jugador (74)
- `0x15D2BC4` `#884e4559` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al CENTRO DE ALQUILER de\nCIUDAD DIAMANTE!\pSoy tu guía del torneo de INTERCAMBIO\nDE COMBATE.  
  EN: Welcome to the DIAMOND CITY\nRENTAL FACILITY!\pI am your guide to the Battle Swap\nTournament.
- `0x1564FD8` `#3417eb5f` masculino fijo dirigido al jugador «estás ocupado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Antes de irte, debo avisarte de que\nla TUBERÍA no funciona bien.\pEn lugar de llevarte al REINO URBANO,\nahora te lleva al REINO DE LAS ARENAS.\lYa he mandado   
  EN: Before you go, I should let you know\nthat the WARP PIPE isn’t working\lproperly.\pInstead of going to the METRO KINGDOM,\nit’s currently going to the SAND\lKIN
- `0x1566C4D` `#b56a33ff` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido. ¿Quieres algunos objetos de\nCOMBATE SALVAJE?  
  EN: Welcome. Would you like some WILD\nBATTLE items?
- `0x156E21C` `#73479ec6` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al duro desierto!  
  EN: Welcome to the harsh desert!
- `0x156E64D` `#67aae18d` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a nuestra tienda general!\n¿Quieres comprar algo?  
  EN: Welcome to our general store! Would you\nlike to buy something?
- `0x1638F8C` `#2affa6d0` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido al HOTEL GRAN ESTRELLA.\nLo siento, pero ahora mismo\lestamos completos.  
  EN: Welcome to the GRAND STAR HOTEL. I’m\nsorry, but we’re currently fully booked.
- `0x157135C` `#aac9a0c0` masculino fijo dirigido al jugador «estás seguro» y el inglés es neutro: comodín de género o frase neutra  
  ES: Sé cómo va esto, pero ¿estás seguro de\nque quieres luchar?\pPuedo darte la contraseña y\nseguir adelante.\p¿Y bien? ¿Quieres pelear?  
  EN: I know how this goes, but are you sure\nyou want to fight?\pI can give you the passcode and we can\nmove on.\pWell? Wanna fight?
- `0x1578E41` `#b70e0749` masculino fijo dirigido al jugador «Eres alumno» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Eres alumno aquí? Toma,\ncoge unos caramelos y asegúrate de\lestudiar mucho.  
  EN: Are you a student here? Here, have some\ncandy and make sure to study hard!
- `0x158111D` `#b788dd4a` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al FOSO de NUEVA DONK!\p¿Estás dispuesto a afrontar\nlas profundidades del FOSO y a cosechar\llas recompensas que hay dentro?  
  EN: Welcome to the NEW DONK CITY PIT!\pAre you willing to brave the depths of\nthe PIT, and reap the rewards within?
- `0x1581617` `#b1d2acb3` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al FOSO de NUEVA DONK!\nPor desgracia, todavía no estamos\llistos para abrir.\pComo consuelo, puedo llevarte\ndirectamente al nivel más profundo.\p¿  
  EN: Welcome to the NEW DONK PIT!\nUnfortunately, we’re not quite ready to\lopen yet.\pAs consolation, I can take you straight\nto the deepest level.\pWell? Ready to
- `0x1583377` `#f3040c5f` masculino fijo dirigido al jugador «bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Hola, bienvenido al CENTRO DE CAPTURAS.\pRestauramos a tus CAPTURAS cansadas\nhasta dejarlas en plena forma.\p¿Quieres…?  
  EN: Hello, and welcome to\nthe CAPTURE CENTER.\pWe restore your tired POKéMON\nto full health.\pWould you like to…
- `0x15DB0DE` `#9112ae13` masculino fijo dirigido al jugador «estabas concentrado» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡RECLUTA GOOMBILÓN! ¡No estabas concentrado!  
  EN: GOOMP! You weren’t locked in!
- `0x15DE87C` `#69bc885c` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido, MARIO! ¿Qué te pongo?  
  EN: Welcome, MARIO! What can I get for you?
- `0x15E7DB8` `#3784cf44` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al PLANETARIUM DEL COMETA!  
  EN: Welcome to the COMET OBSERVATORY!
- `0x1639562` `#58a77c3f` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la segunda planta!\n¡Esperamos que tu estancia sea horrible!  
  EN: Welcome to the second floor! We hope\nyour stay is awful!
- `0x15F8A50` `#7e0f7aeb` masculino fijo dirigido al jugador «Estás listo» y el inglés es neutro: comodín de género o frase neutra  
  ES: Este panel de impulso lleva al ALTO MANDO.\n¿Estás listo?  
  EN: This boost panel leads to the ELITE\nFOUR. Are you ready?
- `0x15F9F00` `#7068f97f` masculino fijo dirigido al jugador «Estás preparado» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás preparado?  
  EN: Are you prepared?
- `0x15FB8EA` `#effcf4fc` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ARENA DOJO! ¿Es\ntu primera vez, eh? ¡MARIO! Quiero decir,\l¡el GRAN GONZÁLEZ! ¡Has vuelto!\l¡Simplemente DEBES volver a competir en\lla ARENA   
  EN: Welcome to the GLITZ PIT! First time,\neh-? MARIO! I mean, the GREAT\lGONZALES! You’ve returned! You simply\lMUST compete in the GLITZ PIT again, I\linsist!\pHe
- `0x161AF1C` `#505b2902` masculino fijo dirigido al jugador «Estás listo» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás listo para\nun combate SUPERESTRELLA?\p  
  EN: Are you ready for a\nSUPER STAR battle?\p
- `0x15AA267` `#51e4292e` masculino fijo dirigido al jugador «estás ocupado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Entrenar POKéMON no es fácil cuando\nestás ocupado pescándolos…\p¿Habré pecado de hacer las cosas\na medias?  
  EN: I couldn’t win by training POKéMON\nwhile I fished…\pWas I doing things in half measures?
- `0x1523F76` `#ebb04c2d` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Sí, sí, cómo mola!\p¡Bienvenido, {STR_VAR_1}!\n¡Y tú cuida de {STR_VAR_2}!  
  EN: Oh, yeah, right on!\p{STR_VAR_1}, welcome!\n{STR_VAR_2}, you take care!
- `0x15836CF` `#5b64e7e7` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido a los GRANDES ALMACENES.\p¿A qué planta quieres ir?  
  EN: Welcome to the DEPARTMENT STORE.\pWhich floor would you like?
- `0x1582DC0` `#84a4b01a` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡MARIO! ¡Bienvenido a un área de\ndescanso del FOSO! Este lugar marca\luna especie de punto de control\len el FOSO, y empezarás desde aquí\lla próxima vez que d  
  EN: MARIO! Welcome to a PIT rest stop! This\nmarks a checkpoint of sorts in the PIT,\land you’ll start from here next time you\lchoose to proceed.\pFor now, your CA
- `0x1561000` `#ba4353e0` masculino fijo dirigido al jugador «estás un poco aturdido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Todavía estás un poco aturdido?  
  EN: Still a little groggy?
- `0x156113F` `#4fdb8f64` masculino fijo dirigido al jugador «Pareces atontado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Pareces atontado. ¡Coge el CHAMPIÑÓN\npara que podamos empezar el día!  
  EN: You look groggy. Grab the MUSHROOM so\nwe can start the day!
- `0x1564A3C` `#1dc07e83` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ZONA DE TELETRANSPORTE!\nConsulta los carteles junto a\llas tuberías para saber a dónde llevan.  
  EN: Welcome to the WARP ZONE! Please see\nthe signs next to the pipes for\linformation on where they lead.
- `0x15652F9` `#b05315ef` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la Escuela de Combate!\p¿Quieres afrontar el desafío actual\nde TOADETTE?  
  EN: Welcome to the Battle School!\pWould you like to take on TOADETTE’s\ncurrent challenge?
- `0x15695B9` `#f9ef09d8` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido, MARIO!\pEspero que el viaje desde tu casa no haya\nsido demasiado largo.  
  EN: Welcome MARIO!\pI hope the trip from your house wasn’t\ntoo long.
- `0x156BDE3` `#0db4a199` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ZONA DE TELETRANSPORTE!  
  EN: Welcome to the WARP ZONE!
- `0x156BF4F` `#a14fb736` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ZONA DE\nTELETRANSPORTE del CASTILLO de PEACH!\l¿Te puedo ofrecer algo de beber?\lTambién tenemos GORRAS.  
  EN: Welcome to the PEACH’S CASTLE WARP\nZONE! Can I offer you some\lrefreshments? We also offer CAPs.
- `0x156D6CF` `#77169bcb` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a SOLTITLÁN!\nPerdona por el problema con la tubería,\launque todavía puedes llegar a REINO\lURBANO a través del cuadro de la TORRE.  
  EN: Welcome to TOSTARENA! Sorry about the\nPIPE issue, although you can still get\lto METRO KINGDOM through the painting\lin the TOWER!
- `0x156F438` `#672d990d` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido al Castillo de Daisy…\n¿o Pueblo?\pDa igual, ¡aquí es un paraíso!  
  EN: Welcome to Daisy’s Castle…Town?\pIt doesn’t matter, it’s paradise here!
- `0x156F862` `#597042aa` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a SARASALAND! Espero que\nte guste lo que he hecho con el lugar;\lhacía falta animarlo con algo de hierba.\pDe todas formas, ¡espero que estés listo  
  EN: Welcome to SARASALAND! Hope you like\nwhat I’ve done to the place, really\lneeded to liven it up with some grass!\pAnyway, I hope you’re ready for a\nchallenge!
- `0x1571183` `#14dbb310` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido, viajero. Si necesitas\ndescansar antes del camino que\lte espera, te sugiero que lo hagas en\lesta cama. No te preocupes, velaré por\lti mientras de  
  EN: Welcome, wanderer. If you need to rest\nfor the journey ahead, I suggest you do\lso in this bed. Don’t worry, I’ll watch\lover you during your respite.
- `0x157163E` `#e352d437` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a CIUDAD DIAMANTE!  
  EN: Welcome to DIAMOND CITY!
- `0x1572D5B` `#042593fd` masculino fijo dirigido al jugador «Te sientes perdido» y el inglés es neutro: comodín de género o frase neutra  
  ES: (¡Eh, hola! ¿Te sientes perdido en\nla gran ciudad?)\p(No te preocupes, ¡te ofrecemos paseos\ngratis a lomos! ¿Te animas a subirte?)  
  EN: (Hey there! Feeling lost in the big\ncity?)\p(Well don’t worry, we’re offering free\nrides on our backs! Wanna hop on?)
- `0x163F562` `#2699f557` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido al CENTRO COMERCIAL de\nCIUDAD DIAMANTE.  
  EN: Welcome to the DIAMOND CITY\nDepartment Store.
- `0x157CAFC` `#89f82ba0` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido al CASINO.  
  EN: Welcome to the CASINO.
- `0x157CB65` `#7a9c3dda` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido. Aquí puedes cambiar\ntus monedas por premios.  
  EN: Welcome. You can exchange your coins\nfor prizes here.
- `0x157CC04` `#aa7eeb66` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido al Casino de\nla CALLE PRINCIPAL!  
  EN: Welcome to MAIN STREET Casino!
- `0x1580762` `#20515bb3` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido! ¿A qué ventajas del CREADOR\nDE CONTENIDO quieres acceder?  
  EN: Welcome! What CONTENT CREATOR perks\nwould you like to access?
- `0x15815CD` `#30d05363` masculino fijo dirigido al jugador «Estás seguro» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás seguro de que quieres quedarte\ncon esta CAPTURA?  
  EN: Are you sure you want to keep this\nCAPTURE?
- `0x158154F` `#a96a568a` masculino fijo dirigido al jugador «Estás seguro» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás seguro de que no quieres\nquedarte con ninguna de tus CAPTURAS?  
  EN: Are you sure you wish to not keep any\nof your CAPTURES?
- `0x15816F8` `#df8439e1` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido…\p¿Quieres saber qué te espera en\nlos siguientes niveles del FOSO?  
  EN: Welcome…\pWould you like to know what awaits you\nin the next levels of the PIT?
- `0x1582736` `#522234e8` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido de nuevo, MARIO!\nDesde que te convertiste en campeón,\lPENNY se ha dedicado a poner a\lpunto las instalaciones de alquiler.\l¡Ahora somos la FÁBRIC  
  EN: Welcome back, MARIO! Since you became\nchampion, PENNY has been really busy\lgetting the rental facility into shape.\lWe’re now the BATTLE FACTORY! You\lsimply 
- `0x1582955` `#463f85e2` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Muy bien! ¡Bienvenido a la FÁBRICA\nDE COMBATE!  
  EN: Very well! Welcome to the BATTLE\nFACTORY!
- `0x1582999` `#af602a9f` masculino fijo dirigido al jugador «quedarás descalificado» y el inglés es neutro: comodín de género o frase neutra  
  ES: El Torneo de Intercambio de Combate es\nuna competición que solo usa CAPTURAS\lde alquiler. Primero, se te prestarán\lCAPTURAS específicamente para este\levento  
  EN: The Battle Swap Tournament is a\ncompetition using only rental CAPTURES.\lFirst, you will be loaned CAPTURES\lspecifically for this event. Using the\lsupplied r
- `0x1583250` `#91e6b058` masculino fijo dirigido al jugador «bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Hola, bienvenido al CENTRO DE CAPTURAS.\pRestauramos a tus CAPTURAS cansadas\nhasta dejarlas en plena forma.\p¿Quieres que tus CAPTURAS descansen?  
  EN: Hello, and welcome to\nthe CAPTURE CENTER.\pWe restore your tired CAPTURES\nto full health.\pWould you like to rest your CAPTURES?
- `0x1640145` `#238429ed` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido al CLUB DE CABLE\nDE CAPTURAS.\p¿Qué servicio quieres usar?  
  EN: Welcome to the CAPTURE CABLE\nCLUB.\pWhich of our services do you wish\nto use?
- `0x15D6C3E` `#a85c3bd8` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Oye, eres MARIO! Bienvenido a\nla bulliciosa plaza de SETANUBE.\lBueno, aquí no pasa gran cosa,\laparte de un montón de debates.  
  EN: Hey, you’re MARIO! Welcome to CLOUD\nCAP’s bustling square. Well, there’s not\lmuch actually going on here besides a\lwhole lotta debate.
- `0x15D97A9` `#450d1a41` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡MARIO! ¡Ya era hora de que aparecieras!\p¡Bienvenido a bordo del Cloudcutter,\nmi dirigible y el Striker Stadium!\p¡Vamos a pasarlo en grande luchando por\ntu   
  EN: MARIO! It’s about time you showed up!\pWelcome aboard the Cloudcutter, my\nairship and Striker Stadium!\pWe’re going to have lots of fun fighting\nfor your POWE
- `0x1640784` `#8430eb7d` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido! ¿Quieres curar a tu equipo?  
  EN: Welcome! Would you like to heal your\nparty?
- `0x15E28CF` `#f35e8dbb` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido! ¿Es tu primera vez en\nNUEVA DONK?\pVe al AYUNTAMIENTO, que siempre pasa\nalgo divertido por allí.  
  EN: Welcome! Is this your first time in NEW\nDONK CITY?\pHead to the CITY HALL, there’s usually\nsomething fun happening there!
- `0x1640A5F` `#0ce356e3` masculino fijo dirigido al jugador «Estás listo» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás listo para desafiarme?  
  EN: Are you ready to challenge me?
- `0x15E9647` `#8fd0a3c8` masculino fijo dirigido al jugador «Estás bien preparado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Debo advertirte, eso sí, que esta prueba\nes distinta a las que has afrontado.\pAdemás, podrás intentar capturar a esta.\n¿Estás bien preparado?  
  EN: I should warn you though, this trial is\nunlike the other ones you’ve faced!\pAlso, you’ll be allowed to try and catch\nthis one! Are you properly prepared?
- `0x15EC8E2` `#a67ef44e` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la tienda de combate!  
  EN: Welcome to the battle shop!
- `0x15EC906` `#13fc1e75` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la tienda de MT!  
  EN: Welcome to the TM shop!
- `0x15EC925` `#96f5ad86` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Yoshi! (¡Bienvenido a la tienda\nde tentempiés!)  
  EN: Yoshi! (Welcome to the tasty snack\nshop!)
- `0x15ECCE7` `#c28b6242` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido, MARIO. Estás en COLINA\nDEL CHAMPIÑÓN, donde se reúnen\llos fuertes.  
  EN: Welcome, MARIO. You stand on MUSHROOM\nHILL, where the strong gather.
- `0x1640B44` `#f98ab6db` masculino fijo dirigido al jugador «bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Tú, que vas en busca de la fuerza…\nbienvenido.\pSi me ofreces una CHAPA, puedo\naumentar el potencial de tu CAPTURA.\l¿Qué me dices?  
  EN: You who is in pursuit of strength…\nwelcome.\pIf you offer me a BOTTLE CAP, I can\nraise the potential of your CAPTURE.\lWhat say you?
- `0x15F19F4` `#54bf512d` masculino fijo dirigido al jugador «estás pasado» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Sigues tan fuerte como siempre, veo!\nBueno, a estas alturas estás pasado de\lnivel, de todos modos.\pVuelve si alguna vez quieres desafiarme\nde nuevo.  
  EN: Still as strong as ever, I see! Well, by\nthis point you’re like overleveled\lanyways.\pCome back if you ever want to challenge\nme again!
- `0x15F5191` `#ffe15d09` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ZONA DE TELETRANSPORTE!\nPor desgracia, ahora mismo estamos\len mantenimiento.\pSi quieres ir al CASTILLO de PEACH,\nsal del pueblo por la sali  
  EN: Welcome to the WARP ZONE!\nUnfortunately, we’re currently\lundergoing maintenance.\pIf you’d like to go to PEACH’S CASTLE,\nplease exit the town using the east\
- `0x1640C3A` `#72f89022` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ZONA DE TELETRANSPORTE!\nPasa a la sala de detrás de mí para\lencontrar las TUBERÍAS.  
  EN: Welcome to the WARP ZONE! Please head\ninto the room behind me to find the\lWARP PIPES.
- `0x15F5324` `#a9e4cbb2` masculino fijo dirigido al jugador «estás ocupado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Antes de que te vayas, debo avisarte de\nque la TUBERÍA no funciona bien.\pEn lugar de ir al REINO URBANO,\nahora mismo va al REINO DE LAS ARENAS.\lTengo a otro  
  EN: Before you go, I should let you know\nthat the WARP PIPE isn’t working\lproperly.\pInstead of going to the METRO KINGDOM,\nit’s currently going to the SAND\lKIN
- `0x15F5CE5` `#cbc7b00c` masculino fijo dirigido al jugador «eres tonto» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Pero mira que eres tonto! ¡Nos largamos!\n¡Ni se te ocurra contarle nada de esto\lal jefe!  
  EN: You dolt! We bail! Never tell da boss any\nof this!
- `0x1640FC6` `#3acb7589` masculino fijo dirigido al jugador «Estás listo» y el inglés es neutro: comodín de género o frase neutra  
  ES: Este panel acelerador lleva hasta\nel CAMPEÓN. ¿Estás listo?  
  EN: This boost panel leads to the CHAMPION.\nAre you ready?
- `0x15FB479` `#bfee2acd` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Bienvenido a la ARENA DOJO! ¡Oh,\nno me lo creo! ¡Eres el GRAN GONZÁLEZ!\l¿Por fin vuelves a la lucha?  
  EN: Welcome to the GLITZ PIT!\nOh, no way! You’re the GREAT GONZALES!\lAre you finally making your comeback?
- `0x15FB831` `#96f5ad86` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Yoshi! (¡Bienvenido a la tienda\nde tentempiés!)  
  EN: Yoshi! (Welcome to the tasty snack\nshop!)
- `0x15FBA7F` `#c06f5510` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: Bienvenido de nuevo a la ARENA DOJO,\nMARIO… quiero decir, el GRAN GONZÁLEZ.  
  EN: Welcome back to the GLITZ PIT, MARIO-I\nmean the GREAT GONZALES.
- `0x1641002` `#1a7fc18d` masculino fijo dirigido al jugador «Bienvenido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¡Hola, MARIO! ¡Bienvenido al CLUB\nDE CONEXIÓN! Todo lo de aquí arriba\ldebería funcionar bastante bien,\lpero ten en cuenta lo siguiente:\pNo nos hacemos respo  
  EN: Hey MARIO! Welcome to the LINKING\nCLUB! Everything up here should work\lwell enough, but please be aware of the\lfollowing!:\pWe are not responsible for any bu
- `0x15A40C8` `#6f6c024f` masculino fijo dirigido al jugador «vas muy rápido» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿No vas muy rápido?\nPara un rato y lucha conmigo.  
  EN: Aren’t you going a little too fast?\nTake it easy and let’s battle.
- `0x15AACAB` `#1cf65cb2` masculino fijo dirigido al jugador «vas preparado» y el inglés es neutro: comodín de género o frase neutra  
  ES: Las cosas malas pasan cuando no vas\npreparado para cualquier eventualidad.  
  EN: Accidents happen when you’re not\nprepared!
- `0x1567899` `#9b8719ef` masculino fijo dirigido al jugador «estás preparado» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Crees que estás preparado?\n¡Ya veremos!  
  EN: Think you’re prepared? We’ll see!
- `0x156EBA3` `#850bc7ae` masculino fijo dirigido al jugador «Estás preparado» y el inglés es neutro: comodín de género o frase neutra  
  ES: ¿Estás preparado para aguantar\nla TORMENTA DE ARENA?  
  EN: Are you prepared to weather the\nSANDSTORM?
### grafico_ingles (8)
- `0x49F3C0` `#12b2b710` gráfico LZ77 0x49F3C0 igual al inglés; el OCR lee: MAIN (mirar a ojo)  
  ES: MAIN
- `0x4A3628` `#8497561d` gráfico LZ77 0x4A3628 igual al inglés; el OCR lee: HAAT (mirar a ojo)  
  ES: HAAT
- `0x7F1290` `#c6ed0211` gráfico LZ77 0x7F1290 igual al inglés; el OCR lee: DONK CITY, QONK CITY (mirar a ojo)  
  ES: DONK CITY, QONK CITY
- `0x81B5C8` `#657704ce` gráfico LZ77 0x81B5C8 igual al inglés; el OCR lee: P.COINS (mirar a ojo)  
  ES: P.COINS
- `0xE94590` `#c2b6b521` gráfico LZ77 0xE94590 igual al inglés; el OCR lee: POWER (mirar a ojo)  
  ES: POWER
- `0x102EB74` `#0c3aae57` gráfico LZ77 0x102EB74 igual al inglés; el OCR lee: Seth (mirar a ojo)  
  ES: Seth
- `0x137F364` `#5ce9c4df` gráfico LZ77 0x137F364 igual al inglés; el OCR lee: hill (mirar a ojo)  
  ES: hill
- `0x13801EC` `#6bd06e66` gráfico LZ77 0x13801EC igual al inglés; el OCR lee: Many, Productions (mirar a ojo)  
  ES: Many, Productions
### grafico_ingles_pantalla (1)
- `0xE9833C` `#ad04b7e2` gráfico LZ77 0xE9833C montado con su tilemap 0xE9833C igual al inglés; el OCR lee: itilitil (mirar a ojo)  
  ES: itilitil
### hijo_genero (4)
- `0x15F3855` `#22aeee7d` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Dato curioso número 6!\pMi CAPTURA favorita es HEAVE-HO\n(mi amado) y mi POKéMON favorito es\lGRAFAIAI (mi hijo).  
  EN: Fun Fact Number 6!\pMy favorite CAPTURE is HEAVE-HO (my\nbeloved) and my favorite POKéMON is\lGRAFAIAI (my child).
- `0x1528376` `#fbeacd6a` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: Mi hijo está participando\nen el CONCURSO.  
  EN: My child is in this CONTEST.
- `0x154116E` `#a9615d7b` «hija» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Venga, hija mía!\n¡Vete y gana unos combates por papá!\pEres igualita a tu madre,\n¡contigo no va a poder nadie!  
  EN: Go on, my baby sweetie!\nGo rack up some wins for Daddy!\pYou’re just like your mother,\nso you’ll be dominating!
- `0x15F1110` `#3838f975` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¿Reconoces a {STR_VAR_1}? Es el que ni tú\nni LUIGI escogisteis en el 1-1. Bueno,\lsu hijo, para ser exactos. Anda, cógelo,\l¡que te ayude en tu viaje!\pAhora t  
  EN: Recognize that {STR_VAR_1}? It’s\nthe one neither you nor LUIGI choose\lback at 1-1! Well, their child, to be\lprecise. Go ahead and take it, let it\lhelp you o
### ingles (9)
- `0x320088` `#643a4c40` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Your eyes have that look of someone\nwho’s experienced harsh challenges\land won. It suits you well!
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
### ingles_literal (8)
- `0x88A2E4` `#923fdda5` texto corto en inglés al que llega el literal de ldr 0x22814 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES:  Times/sec.
- `0x889567` `#3c72d419` texto corto en inglés al que llega el literal de ldr 0x11ECE4 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: jackpot
- `0x887F71` `#3e441fc5` texto corto en inglés al que llega el literal de ldr 0x177238 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES:  seconds
- `0x8876BF` `#24ad57f1` texto corto en inglés al que llega el literal de ldr 0x17AF7C (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: PHOEBE
- `0x8876C6` `#34fde6e6` texto corto en inglés al que llega el literal de ldr 0x17AF90 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: GLACIA
- `0x8C8FDD` `#1b30108c` texto corto en inglés al que llega el literal de ldr 0x1E60B0 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: Sort items how?
- `0x140EE90` `#fddf1df7` texto corto en inglés al que llega el literal de ldr 0x13FCD34 (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: TRUE
- `0x88C904` `#ee98e013` texto corto en inglés al que llega el literal de ldr 0x1406DEC (sin otro puntero del inventario): sale en inglés en el juego. Traducirlo en su sitio si cabe o reapuntar ese literal  
  ES: {DYN_F7}{DYN_FF}GROW: 
### interjeccion_ingles (4)
- `0x15D511D` `#0770dc0c` interjección inglesa sin adaptar: «Ugh»  
  ES: Ugh…  
  EN: Urk…
- `0x158554F` `#5f5b8249` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH! ¡MARIO! ¿¡Tú también estás aquí!?\pMira, no hemos venido a causar problemas.\nNo es que necesite más líos con\lel PRÍNCIPE cerca.\pYa es bastante ayudar a  
  EN: GAH! MARIO! You’re here too?!\pLook, we’re not here to cause.\nany trouble. Not that I need any\lmore trouble with the PRINCE around.\pIt’s already a lot to hel
- `0x15DD775` `#ef2642f8` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH!  
  EN: GAH!
- `0x15ED6B8` `#65b9e584` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH! ¡¿MARIO?! Espera, se supone que\ndebo estar aquí, cálmate…\p¡Ejem! Yo, el honorable KAMEK, estoy aquí\nen lugar del SEÑOR BOWSER. La PRINCESA\llo invitó o  
  EN: GAH! MARIO?! Wait, I’m supposed to be\nhere, calm down…\pAhem! I, the honorable KAMEK, am here in\nLORD BOWSER’S place. He was officially\linvited by the PRINCE
### nombre_en_ingles (6)
- `0x161C024` `#48920336` «MYSTERY GIFT» se queda en inglés; la tabla del juego dice «REGALO MIST.» [nombre_en_ingles:MYSTERY GIFT]  
  ES: MYSTERY GIFT no se puede usar mientras\nel Adaptador inalámbrico esté conectado.  
  EN: MYSTERY GIFT can’t be used while\nthe Wireless Adapter is attached.
- `0x156AC72` `#3f0cf4cf` «TOADSWORTH» se queda en inglés; la tabla del juego dice «M. KINOPIO» [nombre_en_ingles:TOADSWORTH]  
  ES: Ya me encargo yo.\pTOADSWORTH envió un folleto explicando\ncómo se juega todo.\pSe lo he estado leyendo al PRÍNCIPE a\nla hora de dormir.  
  EN: No need, I’m already on it.\pTOADSWORTH sent out a pamphlet\nexplaining how everything plays.\pI’ve been reading it to the PRINCE for\nbedtime.
- `0x15D94DE` `#4f5da63a` «CHAMPION» se queda en inglés; la tabla del juego dice «CAMPEÓN» [nombre_en_ingles:CHAMPION]  
  ES: ¡UF! Sigo sin estar a tu altura,\nMARIO. ¡Es de lo más frustrante!\lParece que nunca voy a poder plantarle\lcara al CHAMPION, pero supongo que\llas reglas son l  
  EN: UGH! I’m still no match for you, MARIO.\nWhich is really frustrating! It feels\llike I’m never gonna be able to stand up\lto the CHAMPION, but I suppose rules\l
- `0x15DCD0E` `#8c58173d` «Captain Toad» se queda en inglés; la tabla del juego dice «Capitán Toad» [nombre_en_ingles:Captain Toad]  
  ES: ¡¿Has conseguido sacar a Captain Toad\ndel Mundo 5?!?!?\pPor favor, informa de este error en\nel servidor de Discord de Too Many\lProductions, con los pasos que  
  EN: You managed to get Captain Toad out of\nWorld 5?!?!?\pPlease report this bug to the Too Many\nProductions discord server with steps\lon how you accomplished it.
- `0x1641714` `#6f3abfe4` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x1641910` `#8db7e760` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\n¿H-hola? ¿Son las oficinas de\nNEW DONK THERAPY?\p¿No?\n¿Eres MARIO?\p\lTío… ¿Por qué contestas llamadas\nde un edificio de oficinas?\pPues s  
  EN: … … … … … Beep!\p\nH-Hello? Is this the\nNEW DONK THERAPY offices?\pNo?\nThis is MARIO?!\p\lBro… Why are you answering calls for\nan office building?\pWell, if 
### nombre_oficial_abreviado (9)
- `0x42987D` `#b4e1e334` movimiento 569 «Cortina Plasm.» abreviado: el oficial «Cortina Plasma» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Cortina Plasm.  
  EN: Ion Deluge
- `0x429927` `#3f2e7b6c` movimiento 579 «Defensa Flor.» abreviado: el oficial «Defensa Floral» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Defensa Flor.  
  EN: Flower Shield
- `0x42997C` `#72e5b855` movimiento 584 «Viento Feér.» abreviado: el oficial «Viento Feérico» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Viento Feér.  
  EN: Fairy Wind
- `0x429C9B` `#62d25679` movimiento 631 «Absorbefuer.» abreviado: el oficial «Absorbefuerza» cabe (14 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Absorbefuer.  
  EN: Strength Sap
- `0x42A031` `#87e231a2` movimiento 685 «Leafitobomb.» abreviado: el oficial «Leafitobombas» cabe (14 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Leafitobomb.  
  EN: Sappy Seed
- `0x42A581` `#9c56bb90` movimiento 765 «Danza Triunf.» abreviado: el oficial «Danza Triunfal» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Danza Triunf.  
  EN: Victory Dance
- `0x42A719` `#0896fe4c` movimiento 789 «Pirueta Helad.» abreviado: el oficial «Pirueta Helada» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Pirueta Helad.  
  EN: Ice Spinner
- `0x42A76E` `#541312c8` movimiento 794 «Giro Mortíf.» abreviado: el oficial «Giro Mortífero» cabe (15 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Giro Mortíf.  
  EN: Mortal Spin
- `0x42A7A1` `#8508eb44` movimiento 797 «Genufendient.» abreviado: el oficial «Genufendiente» cabe (14 de 17 bytes; 76 px de 76, el nombre más ancho de la tabla)  
  ES: Genufendient.  
  EN: Kowtow Cleave
### palabra_partida_guion (21)
- `0x160ABEB` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160AC86` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160ACE2` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160AD17` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160B003` `#29da99dc` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo NORMAL.  
  EN: A hold item that\nraises the power of\nNormal-type moves.
- `0x160B038` `#c6949c38` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FUEGO.  
  EN: A hold item that\nraises the power of\nFire-type moves.
- `0x160B06C` `#3c2a4bb3` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo AGUA.  
  EN: A hold item that\nraises the power of\nWater-type moves.
- `0x160B0D6` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160B10B` `#9fad4bb5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo HIELO.  
  EN: A hold item that\nraises the power of\nIce-type moves.
- `0x160B173` `#3d347908` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo VENENO.  
  EN: A hold item that\nraises the power of\nPoison-type moves.
- `0x160B1A8` `#9e96564b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo TIERRA.  
  EN: A hold item that\nraises the power of\nGround-type moves.
- `0x160B1DD` `#e9ca5ce5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo VOLADOR.  
  EN: A hold item that\nraises the power of\nFlying-type moves.
- `0x160B24A` `#084da909` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo BICHO.  
  EN: A hold item that\nraises the power of\nBug-type moves.
- `0x160B27E` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160B2B1` `#2839a196` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FANTASMA.  
  EN: A hold item that\nraises the power of\nGhost-type moves.
- `0x160B720` `#5801c766` palabra partida con guion «ba-/ja»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, lanza\nun destello que ba-\nja la PRECISIÓN.  
  EN: A hold item that\ncasts a glare to\nreduce accuracy.
- `0x160B758` `#367fc27c` palabra partida con guion «restau-/ra»: llevarla entera a la línea siguiente  
  ES: Al llevarla, restau-\nra características\ndebilitadas.  
  EN: A hold item that\nrestores any\nlowered stat.
- `0x160D129` `#72291967` palabra partida con guion «gra-/nizo»: llevarla entera a la línea siguiente  
  ES: Tormenta de gra-\nnizo dañina salvo\npara el tipo HIELO.  
  EN: Creates a hailstorm\nthat damages all\ntypes except Ice.
- `0x160D492` `#7040048e` palabra partida con guion «eléc-/trico»: llevarla entera a la línea siguiente  
  ES: Duro ataque eléc-\ntrico que puede\nparalizar al rival.  
  EN: A powerful electric\nattack that may\ncause paralysis.
- `0x160D79E` `#3dd32096` palabra partida con guion «tremen-/damente»: llevarla entera a la línea siguiente  
  ES: Ataque tremen-\ndamente rápido\ne ineludible.  
  EN: An extremely fast\nattack that can’t\nbe avoided.
- `0x1629D42` `#15fcbc2b` palabra partida con guion «paraliza-/dos»: llevarla entera a la línea siguiente  
  ES: Afecta a rivales paraliza-\ndos, pero también los cura.  
  EN: Powerful against paralyzed\nfoes, but also heals them.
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
### plural_cfru (4)
- `0x161C95E` `#00f3a581` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has tirado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Threw away {STR_VAR_2}\n{STR_VAR_1}(s).
- `0x161C973` `#2f59a613` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Seguro que quieres\ntirar {STR_VAR_2}\n{STR_VAR_1}(s)?  
  EN: Is it okay to\nthrow away {STR_VAR_2}\n{STR_VAR_1}(s)?
- `0x161C87E` `#97f3bc14` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Cuántas unidades de\n{STR_VAR_1}(s) quieres dejar?  
  EN: Deposit how many\n{STR_VAR_1}(s)?
- `0x161C8A8` `#caae56d6` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has depositado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Deposited {STR_VAR_2}\n{STR_VAR_1}(s).
### poke_sin_tilde (2)
- `0x157EE61` `#c1cdeb59` «POKEY» sin tilde: va «Poké…»  
  ES: ¡Debí imaginarlo, había un POKEY\nescondido ahí dentro!\pEn fin, gracias de todos modos por\nencargarte de él. Ahora mi arbusto por\lfin se podrá podar como es   
  EN: I should have known a POKEY was hiding\nin there!\pWell, thanks anyway for taking care of\nit. Now my bush can be trimmed properly.
- `0x157EF05` `#6f4c5ccb` «POKEY» sin tilde: va «Poké…»  
  ES: MARIO examina el arbusto…\pEl POKEY SALVAJE ha saltado para atacar.  
  EN: MARIO inspects the bush…\pThe WILD POKEY leaped out to attack!
### reapuntado_falso (4)
- `0x34FF74` `#59c2c5ff` palabra 7E 03 35 08 → 69 AE 5D 09 cambiada como si fuera puntero al texto movido «CAPTAIN TOAD»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 7E 03 35 08 → 69 AE 5D 09 cambiada como si fuera puntero al texto movido)  
  EN: CAPTAIN TOAD
- `0x373ABC` `#c6968df4` palabra 47 43 37 08 → F5 0C 5F 09 cambiada como si fuera puntero al texto movido «E. GADD»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra 47 43 37 08 → F5 0C 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: E. GADD
- `0x3821D8` `#c9366739` palabra A1 24 38 08 → 35 A0 5F 09 cambiada como si fuera puntero al texto movido «Right -> Left»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra A1 24 38 08 → 35 A0 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: Right -> Left
- `0x3825DC` `#873210b3` palabra B5 28 38 08 → F4 A0 5F 09 cambiada como si fuera puntero al texto movido «Second Object...»: en datos sin punteros fiables alrededor (sonido, gráficos, guion: revisar); devolverle los bytes ingleses  
  ES: (palabra B5 28 38 08 → F4 A0 5F 09 cambiada como si fuera puntero al texto movido)  
  EN: Second Object...
### rotulo_tabla (56)
- `0x8848DD` `#1eff4dcb` rótulo en inglés en una lista de punteros (0x941C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: AQUA
- `0x8848E2` `#f857e4e1` rótulo en inglés en una lista de punteros (0x9424) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MAGMA
- `0x8848F5` `#771ebbd9` rótulo en inglés en una lista de punteros (0x943C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: KYOGRE
- `0x88B824` `#1bcfda09` rótulo en inglés en una lista de punteros (0xC750C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TATTLEDEX
- `0x88B107` `#66d04a77` rótulo en inglés en una lista de punteros (0xE38E4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: MONO
- `0x418D7F` `#b4bff7f6` rótulo en inglés en una lista de punteros (0xEC03C) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: CPT. TOAD
- `0x887BE9` `#1bcfda09` rótulo en inglés en una lista de punteros (0x10D220) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TATTLEDEX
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
- `0x81AB5E` `#a704383a` rótulo en inglés en una lista de punteros (0x81AC78) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: TRIPLE AXEL
- `0x836C5E` `#b0b67a14` rótulo en inglés en una lista de punteros (0x837464) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: S.S. ANNE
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
- `0x14149D4` `#44d863e7` rótulo en inglés en una lista de punteros (0x140C2F4) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: GENERAL
- `0x88B0F1` `#b4bcb508` rótulo en inglés en una lista de punteros (0x140D7D0) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: IMPERIAL
- `0x88B102` `#ea5238fd` rótulo en inglés en una lista de punteros (0x140D924) cuyo vecino ya está traducido: texto sin FF delante que el inventario no vio  
  ES: FRLG
### tabla_ancho (8)
- `0x15FE22E` `#4149481f` 39 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Volador  
  EN: Flying
- `0x15FE24F` `#80e9a56c` 48 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Fantasma  
  EN: Ghost
- `0x15FE28B` `#a572b0af` 49 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Siniestro  
  EN: Dark
- `0x15FE1F4` `#9c8fd814` 158 px y el inglés más ancho de su tabla mide 150 (tabla 0x42AD14): medir en pantalla  
  ES: Fotodestrucción Apocalíptica  
  EN: Light That Burns The Sky
- `0x1602D98` `#ef086387` 247 px y el inglés más ancho de su tabla mide 231 (tabla 0x7EA918): medir en pantalla  
  ES: Tortuga que cabalga sobre una nube. Lanza\nhuevos de Pinchón para atacar; al eclosionar se\nconvierten en Pinchones. En gran número,\nabruman rápido a sus enemi  
  EN: A turtle riding a cloud. It throws\nSpiny Eggs to attack, which eventually\nhatch and turn into Spinies; in large\nnumbers, they quickly overwhelm foes.
- `0x161F4BE` `#bedc9e15` 212 px y el inglés más ancho de su tabla mide 207 (tabla 0x7EFC94): medir en pantalla  
  ES: Guarda CAPTURAS del equipo en las CAJAS.  
  EN: Store CAPTURES in your party in BOXES.
- `0x161EE74` `#134689a2` 102 px y el inglés más ancho de su tabla mide 96 (tabla 0x81996C): medir en pantalla  
  ES: FOSO: EXPLORADORES  
  EN: PIT: EXPLORERS
- `0x16106A2` `#adb741a7` 99 px y el inglés más ancho de su tabla mide 93 (tabla 0x81A930): medir en pantalla  
  ES: ACADEMIA DIAMANTE  
  EN: DIAMOND ACADEMY
### tabla_ingles_suelta (1)
- `0x7D889B` `#3c205858` entrada de la tabla 0x7EA0F0 (puntero 0x7EA8F4, junto a la tabla) sin inventariar (pegada a datos, sin FF delante) y en inglés: traducirla en su sitio si cabe o reapuntar ese puntero  
  ES: \nWhy is it looking at me like that?
### unidades (2)
- `0x884DAB` `#4f5f8d91` unidades imperiales de la Pokédex: la ES oficial usa «??,? m» (coma decimal, m y kg); mirar también el código que pinta los valores reales  
  ES: ??’??”
- `0x884DB2` `#bb6f6700` unidades imperiales de la Pokédex: la ES oficial usa «???,? kg» (coma decimal, m y kg); mirar también el código que pinta los valores reales  
  ES: ????.? lbs.
### variante_pieza_grafica (5)
- `0xFFEE78` `#e3b921aa` pieza sin comprimir 0xFFEE78 igual que en la inglesa con la forma de la pieza traducida 0xFFEE18 (otra variante del mismo rótulo: otra paleta, color o estado; Unbound v1.03 «HP» de la barra de vida); traducirla igual  
  ES: (gráfico)
- `0xFFEFF4` `#e3b921aa` pieza sin comprimir 0xFFEFF4 igual que en la inglesa con la forma de la pieza traducida 0xFFEF34 (otra variante del mismo rótulo: otra paleta, color o estado; Unbound v1.03 «HP» de la barra de vida); traducirla igual  
  ES: (gráfico)
- `0x1380E00` `#e3b921aa` pieza sin comprimir 0x1380E00 igual que en la inglesa con la forma de la pieza traducida 0x1381A80 (otra variante del mismo rótulo: otra paleta, color o estado; Unbound v1.03 «HP» de la barra de vida); traducirla igual  
  ES: (gráfico)
- `0x138115C` `#e3b921aa` pieza sin comprimir 0x138115C igual que en la inglesa con la forma de la pieza traducida 0x1381EDC (otra variante del mismo rótulo: otra paleta, color o estado; Unbound v1.03 «HP» de la barra de vida); traducirla igual  
  ES: (gráfico)
- `0x1382160` `#e3b921aa` pieza sin comprimir 0x1382160 igual que en la inglesa con la forma de la pieza traducida 0x1381D60 (otra variante del mismo rótulo: otra paleta, color o estado; Unbound v1.03 «HP» de la barra de vida); traducirla igual  
  ES: (gráfico)

## DUDOSO (puntero casual probable: solo si se ve en el juego)

### espacios (1)
- `0x80E204` `#10323160` doble espacio  
  ES: ì   Pokéseñuelo  
  EN: ì   Poké Toy
### flecha (2)
- `0xD68B1` `#2c02fa84` palabra suelta en la última línea: «X{DYN_F3}»  
  ES: ♂t{DYN_8B}\lX{DYN_F3}
- `0x196961` `#8b4d11c3` palabra suelta en la última línea: «üC»  
  ES: ♂\lüC\p
### ingles (24)
- `0x299A88` `#cd48de4f` sin traducir  
  ES: young explorer…\pYour love of adventure seems to come\ndeep from within your heart…\pYes… You are exactly as I was in\nmy own youth…\p… … …Ah…\pThe passionate!\
- `0x343314` `#e62de8a5` sin traducir  
  ES: Another POKéMON may prefer to protect\nitself from any harm.\pYet another may enjoy vexing or\nconfounding its foes.\pDepending on its nature, a POKéMON\nwill h
- `0x2C2C30` `#b95a9a2f` sin traducir  
  ES: those!\nPretty neat, huh?\pWell then, now that I’ve done my\nbrotherly duty, I’ll be heading onto\lTOAD TOWN.\pOh, and don’t forget to use your HAMMER\non QUEST
- `0x252D54` `#4e78067a` sin traducir (el mismo texto está traducido en otro sitio: ¿copia vieja sin uso? comprobar quién la apunta)  
  ES: Well, well, what have we here?\nA most energetic customer!\pMe? You may call me RYDEL.\nI’m the owner of this cycle shop.
- `0x307777` `#3b41015f` sin traducir  
  ES: Á’s {STR_VAR_2}\nby only a small margin.\pIt must be heartbreaking to come\nso close to victory only to fail.\pI wouldn’t be surprised if {STR_VAR_3}\nwere weep
- `0x268C77` `#23a96bc0` sin traducir  
  ES: Could I ask you to keep it down to\na 3-on-3 match?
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
| acceso_dudoso | 44 |
| editorial | 37 |
| funcional | 242 |
| visual | 21 |

Procedencia y cobertura: `barrido_procedencia.json`; detalle: `barrido_clasificado.json`.
