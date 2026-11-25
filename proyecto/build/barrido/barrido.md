# Barrido automático

- ROM barrida: supermariomon_es.gba, CRC32 4E339FEF
- ROM supermariomon_es.gba (BPEE, EM): 20554 textos apuntados; emparejado con el inglés: sí (23905 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 28, listados aparte y sin contar
- Motor: em
- Combate con nombres reales: especie «Kangaskhan» 60 px, habilidad «LOACA NUEVA DONK» 90 px, movimiento «Ráf. Demoledora» 81 px
- descripcion_mochila: no se encontró la tabla de objetos
- lz77_desbordado: 0 flujos LZ77 desbordados
- nombres en minúscula: 24 rótulos de estadística, 11 nombres de bolsillo, 0 objetos
- plural_cfru: 0 objetos, 0 formas mal formadas vigiladas
- signo_fuera_de_color: 0 ERROR, 0 AVISO
- variante_pieza_grafica: 3685 LZ77 ingleses, emparejados por sitio, 3610 sin tocar, 55 traducidos con piezas propias, 0 variantes sin traducir
- variante_pieza_grafica (sin comprimir): 1485 ventanas gráficas cambiadas, 5 variantes sin traducir
- bufer_descripcion_habilidad: EM imprime la descripción sin búfer, no aplica
- nombre_oficial_abreviado: movimiento 879 nombres (campo 17 bytes, 73 px), 0 abreviados que caben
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

**0 ERROR · 237 AVISO · 166 aceptados en excepciones** (· 27 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | calcos | 2 | Calcos del inglés y palabras de América (revisión de calidad del 22-nov, 974 filas en 13 juegos: «no son rival para ti», «encontrar en su corazón», «--», «¿A dónde vas?», «no hay forma de que») |
| AVISO | codigos | 1 | Comodines perdidos, color inicial no repuesto |
| AVISO | combate_real | 50 |  |
| AVISO | easychat | 1 | ~880 palabras del Easy Chat en inglés (Lazarus) |
| AVISO | espacios | 5 | Dobles espacios y palabras repetidas en RR |
| AVISO | flecha | 27 | Flecha cortada / cajas que no caben (todas las traducciones) |
| AVISO | frase_variantes | 1 |  |
| AVISO | grafico_ingles | 8 | Buscador de la Pokédex, DexNav y «TUNING» de SoulGold (smol); Casino: «CREDIT», «A:FLAP», «PRESS A» y el fondo del Pachinko sin comprimir («CREDITS») |
| AVISO | grafico_ingles_pantalla | 1 | Derby del Casino de SoulGold: rótulos que solo se forman con el tilemap (BET, PAYOUT, SPECIES…); fondos montados de los minijuegos |
| AVISO | hijo_genero | 4 | «hija/hijo» al revés en boca de los padres del rival de otro sexo (SoulGold: comodín de género invertido) |
| AVISO | ingles | 9 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |
| AVISO | ingles_literal | 8 | Lazarus 0.995: « was made!» de la Licuadora en inglés (literal de ldr 0xD7974, texto corto que no ve «ingles») |
| AVISO | interjeccion_ingles | 4 | «Guh», «Nah», «Ack» (Ghost Grey), «Huah», «Yeehaw» (Unbound), 11-nov |
| AVISO | nombre_en_ingles | 6 | SoulGold v0.76: «Wellspring Mask» en inglés dentro de su descripción (la tabla dice Máscara Fuente); Unbound «Magnolia Cafe» |
| AVISO | palabra_partida_guion | 21 | SoulGold «eléc-/trico» 0x1FFDCEC, Odyssey v0.21: palabra partida con guion a final de línea |
| AVISO | pegados | 2 | «rivalaudino», «hundidCharmander» |
| AVISO | pieza_pisada | 4 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | plural_cfru | 4 | Unbound v1.13 «Polvo Máx.s» y Radical Red v1.01 «Imánes»/«Pociónes»: el plural inglés del CFRU añade «s» a cualquier nombre de objeto |
| AVISO | poke_sin_tilde | 2 | «Poke Ball» sin tilde en Ghost Grey |
| AVISO | rotulo_tabla | 56 |  |
| AVISO | tabla_ancho | 8 | Rótulos de menú y ficha que no caben («Guardar partic…», Mandíb. Fuerte) |
| AVISO | tabla_ingles_suelta | 1 | Hyper Emerald v0.41: «Twinleaf», «Cool move», «Cleared the Dark Tower» en inglés (entradas de tablas traducidas, sin FF delante) |
| AVISO | tabla_registro_sin_caja | 5 |  |
| AVISO | unidades | 2 |  |
| AVISO | variante_pieza_grafica | 5 | Unbound v1.03: barra de vida 0xD11BC4, «HP» → «PS» en las piezas 1-2 y la variante de otra paleta (piezas 0 y 65) seguía «HP» |
| DUDOSO | espacios | 1 | Dobles espacios y palabras repetidas en RR |
| DUDOSO | flecha | 2 | Flecha cortada / cajas que no caben (todas las traducciones) |
| DUDOSO | ingles | 24 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |

## ERROR


## AVISO

### calcos (2)
- `0x15DCD0A` `#8c58173d` calco «Too»: palabra inglesa alargada o suelta dentro de texto castellano: «también», «tan»… con el mismo alargamiento si es un tic del personaje  
  ES: ¡¿Has conseguido sacar a Captain Toad\ndel Mundo 5?!?!?\pPor favor, informa de este error en\nel servidor de Discord de Too Many\lProductions, con los pasos que  
  EN: You managed to get Captain Toad out of\nWorld 5?!?!?\pPlease report this bug to the Too Many\nProductions discord server with steps\lon how you accomplished it.
- `0x15F27C0` `#b861b3c9` calco «Too»: palabra inglesa alargada o suelta dentro de texto castellano: «también», «tan»… con el mismo alargamiento si es un tic del personaje  
  ES: Me llamo Lux Thornton, más conocido\nen internet como CannonsCreative\lo Cannons.\pTú lo llamas doxeo completo, yo lo llamo\nbranding. No es lo mismo.\pHe traba  
  EN: My name is Lux Thornton, better known\nonline as CannonsCreative or Cannons.\pYou call it a full dox, I call it branding.\nWe are not the same.\pI’ve been worki
### codigos (1)
- `0x160D544` `#6a528133` comodines distintos al inglés: faltan [], sobran ['SUPER_ER']  
  ES: 1.{SUPER_ER} turno: cava.\n2.º turno: ataca.  
  EN: Digs underground\nthe 1st turn, then\nstrikes next turn.
### combate_real (50)
- `0x161542D` `#5d0db854` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· está concentrándose!»  
  ES: ¡{PH_10} está concentrándose!  
  EN: {PH_10} is getting\npumped!
- `0x16155F9` `#4d243dc4` línea de 289 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 189 px): «¡· ha acumulado RESERVA ·!»  
  ES: ¡{PH_0F} ha acumulado RESERVA {PH_00}!  
  EN: {PH_0F} stockpiled\n{PH_00}!
- `0x16159F2` `#7fd6af29` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· sufre daño por las PÚAS!»  
  ES: ¡{PH_13} sufre daño por las PÚAS!  
  EN: {PH_13} is hurt\nby spikes!
- `0x1615B0B` `#2fa0e7c5` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha eliminado las PÚAS!»  
  ES: ¡{PH_0F} ha eliminado las PÚAS!  
  EN: {PH_0F} blew away\nspikes!
- `0x1615B97` `#dfd9ef03` línea de 212 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· se ha convertido en»  
  ES: ¡{PH_10} se ha convertido en\nel centro de atención!  
  EN: {PH_10} became the\ncenter of attention!
- `0x1615C77` `#c0b96d5d` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en la MOFA!»  
  ES: ¡{PH_10} ha caído en la MOFA!  
  EN: {PH_10} fell for\nthe Taunt!
- `0x161635B` `#1222422a` línea de 274 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 206 px): «¡· ha sufrido daño por ·»  
  ES: ¡{PH_0F} ha sufrido daño por {PH_00}\nde {PH_10}!  
  EN: {PH_0F} was hurt by\n{PH_10}’s {PH_00}!
- `0x161773C` `#026c5a61` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha aguantado el golpe»  
  ES: ¡{PH_10} ha aguantado el golpe\nusando {PH_19}!  
  EN: {PH_10} endured\nthe hit using {PH_19}!
- `0x16177AA` `#b6561318` línea de 209 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha sido gravemente»  
  ES: ¡{PH_11} ha sido gravemente\nenvenenado por {PH_16}!  
  EN: {PH_11} was badly\npoisoned by the {PH_16}!
- `0x1617827` `#9c899471` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha sido identificado!»  
  ES: ¡{PH_10} ha sido identificado!  
  EN: {PH_10} was\nidentified!
- `0x1617BB0` `#ad015b65` línea de 237 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· ha quedado atrapado por»  
  ES: ¡{PH_10} ha quedado atrapado por\nun remolino de magma!  
  EN: {PH_10} became\ntrapped by swirling magma!
- `0x1617C22` `#0e35d935` línea de 239 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su guardia»  
  ES: ¡{PH_0F} ha compartido su guardia\ncon el objetivo!  
  EN: {PH_0F} shared its\nguard with the target!
- `0x1617C50` `#2fe160a0` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su poder»  
  ES: ¡{PH_0F} ha compartido su poder\ncon el objetivo!  
  EN: {PH_0F} shared its\npower with the target!
- `0x1617CDD` `#ad847784` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha sido lanzado al aire!»  
  ES: ¡{PH_10} ha sido lanzado al aire!  
  EN: {PH_10} was hurled\ninto the air!
- `0x1617D45` `#b70b882f` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 153 px): «¡· ha caído en picado!»  
  ES: ¡{PH_10} ha caído en picado!  
  EN: {PH_10} fell\nstraight down!
- `0x1617D5D` `#b41527f7` línea de 225 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 197 px): «¡· se ha transformado en»  
  ES: ¡{PH_10} se ha transformado en\ntipo {PH_00}!  
  EN: {PH_10} transformed\ninto the {PH_00} type!
- `0x1617D80` `#617ef9f3` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 178 px): «¡· ha adquirido Simple!»  
  ES: ¡{PH_10} ha adquirido Simple!  
  EN: {PH_10} acquired\nSimple!
- `0x1617F26` `#9699a2a4` línea de 264 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · se ha agotado!»  
  ES: ¡{PH_00} de {PH_0F} se ha agotado!  
  EN: {PH_0F}’s {PH_00}\nwore off!
- `0x1618397` `#133a7365` línea de 215 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· por fin se ha puesto»  
  ES: ¡{PH_0F} por fin se ha puesto\nlas pilas!  
  EN: {PH_0F} finally got\nits act together!
- `0x16185F5` `#773386e6` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «¡· ha sido envenenado!»  
  ES: ¡{PH_13} ha sido envenenado!  
  EN: {PH_13} was poisoned!
- `0x161860D` `#0d581019` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_13} ha quedado atrapado en\nuna RED VISCOSA!  
  EN: {PH_13} was\ncaught in a Sticky Web!
- `0x16186E9` `#20fcba3b` línea de 288 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no puede subir más!»  
  ES: ¡{PH_00} de {PH_10} no puede subir más!  
  EN: {PH_10}’s {PH_00}\nwon’t go higher!
- `0x1618CA2` `#f9db754c` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en el AMAGO!»  
  ES: ¡{PH_10} ha caído en el AMAGO!  
  EN: {PH_10} fell for\nthe feint!
- `0x1618DD6` `#bf2fe1ff` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 180 px): «¡· se cura gracias al CAMPO»  
  ES: ¡{PH_0F} se cura gracias al CAMPO\nDE HIERBA!  
  EN: {PH_0F} is healed\nby the grassy terrain!
- `0x1618EE0` `#0c142bff` línea de 227 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 205 px): «¡· ha usado el movimiento»  
  ES: ¡{PH_0F} ha usado el movimiento\nindicado por {PH_00}!  
  EN: {PH_0F} used the move\ninstructed by {PH_00}!
- `0x1617F3F` `#dcdd4c03` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 155 px): «¡· puede volver a usar»  
  ES: ¡{PH_0F} puede volver a usar\nmovimientos de sonido!  
  EN: {PH_0F} can\nuse sound-based moves again!
- `0x1619027` `#92db0658` línea de 221 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· ha curado el problema»  
  ES: ¡{PH_0F} ha curado el problema\nde {PH_10}!  
  EN: {PH_0F} cured\n{PH_10}’s problem!
- `0x1619102` `#d942f41e` línea de 235 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 191 px): «¡· se ha enamorado gracias»  
  ES: ¡{PH_13} se ha enamorado gracias\na {PH_16}!  
  EN: {PH_13} fell in love\nfrom the {PH_16}!
- `0x161914A` `#cfefbc97` línea de 257 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no ha bajado!»  
  ES: ¡{PH_00} de {PH_10} no ha bajado!  
  EN: {PH_10}’s {PH_00}\nwas not lowered!
- `0x16191CA` `#adcb2e1f` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura oscura!»  
  ES: ¡{PH_13} irradia un aura oscura!  
  EN: {PH_13} is radiating\na dark aura!
- `0x16191E6` `#d9536c6e` línea de 233 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura feérica!»  
  ES: ¡{PH_13} irradia un aura feérica!  
  EN: {PH_13} is radiating\na fairy aura!
- `0x1619203` `#d228f2a7` línea de 240 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 196 px): «¡· ha invertido las auras de»  
  ES: ¡{PH_13} ha invertido las auras de\ntodas las demás CAPTURAS!  
  EN: {PH_13} reversed all\nother Pokémon’s auras!
- `0x161923B` `#ab11cd60` línea de 217 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· se está adormilando!»  
  ES: ¡{PH_13} se está adormilando!  
  EN: {PH_13} is drowsing!
- `0x16193F0` `#66b888f7` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 184 px): «¡· se ha librado de la MOFA!»  
  ES: ¡{PH_13} se ha librado de la MOFA!  
  EN: {PH_13} shook off\nthe taunt!
- `0x161966A` `#19a7b390` línea de 238 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 192 px): «¡· sale del combate gracias»  
  ES: ¡{PH_13} sale del combate gracias\na {PH_16}!  
  EN: {PH_13} is switched\nout with the {PH_16}!
- `0x16196AF` `#e6710483` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 143 px): «¡· ya no está sometido»  
  ES: ¡{PH_0F} ya no está sometido\na TORMENTO!  
  EN: {PH_0F} is\ntormented no more!
- `0x1619B32` `#141157af` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 166 px): «¡El tipo de · ha cambiado»  
  ES: ¡El tipo de {PH_13} ha cambiado\na {PH_00}!  
  EN: {PH_13}’s type\nchanged to {PH_00}!
- `0x1619BA8` `#ab1602a1` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· se ha vuelto más débil»  
  ES: ¡{PH_10} se ha vuelto más débil\nal fuego!  
  EN: {PH_10} became\nweaker to fire!
- `0x1619BCD` `#4b787835` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 179 px): «¡· está a punto de recibir»  
  ES: ¡{PH_10} está a punto de recibir\nel ataque de su {PH_00}!  
  EN: {PH_10} is about\nto be attacked by its {PH_00}!
- `0x1615310` `#98639cec` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_10} ha quedado atrapado en\nun CEPO!  
  EN: {PH_10} got trapped\nby a snap trap!
- `0x1619CE4` `#37db8208` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha empezado a calentar»  
  ES: ¡{PH_0F} ha empezado a calentar\nsu pico!  
  EN: {PH_0F} started\nheating up its beak!
- `0x1619430` `#23e0a3d4` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· se rodea de su Z-Power!»  
  ES: ¡{PH_0F} se rodea de su Z-Power!  
  EN: {PH_0F} surrounds\nitself with its Z-Power!
- `0x161944C` `#80018e88` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· desata su movimiento Z»  
  ES: ¡{PH_0F} desata su movimiento Z\ncon toda su fuerza!  
  EN: {PH_0F} unleashes\nits full-force Z-Move!
- `0x1619552` `#4ad3d3cb` línea de 219 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡· ha restaurado sus PS»  
  ES: ¡{PH_13} ha restaurado sus PS\ngracias a su Z-Power!  
  EN: {PH_13} restored its\nHP using its Z-Power!
- `0x1619D4E` `#b0270a5b` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· ha conseguido expulsar»  
  ES: ¡{PH_0F} ha conseguido expulsar\nel veneno!  
  EN: {PH_0F} managed to\nexpel the poison!
- `0x161A08B` `#1b96a15f` línea de 234 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡El efecto de RESERVA de ·»  
  ES: ¡El efecto de RESERVA de {PH_0F}\nse ha agotado!  
  EN: {PH_0F}’s stockpiled\neffect wore off!
- `0x1617505` `#fc580c84` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 208 px): «¡· de · ha curado»  
  ES: ¡{PH_16} de {PH_13} ha curado\nsu congelación!  
  EN: {PH_13}’s {PH_16}\nhealed its frostbite!
- `0x161A2B9` `#a555023f` línea de 242 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· ha copiado los cambios de»  
  ES: ¡{PH_13} ha copiado los cambios de\nestadísticas de su rival!  
  EN: {PH_13} copied its\nopponent’s stat changes!
- `0x161A384` `#11212821` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «· espera el movimiento»  
  ES: {PH_0F} espera el movimiento\nde {PH_0E}…{PAUSE 10}  
  EN: {PH_0F} is waiting for\n{PH_0E}’s move…{PAUSE 10}
- `0x161A442` `#7d19a0b2` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 177 px): «¡· ha sufrido daño por el mar»  
  ES: ¡{PH_0F} ha sufrido daño por el mar\nde fuego!  
  EN: {PH_0F} was hurt\nby the sea of fire!
### easychat (1)
- `0x82DF54` `#1bcfda09` palabra del Easy Chat exclusiva del hack igual que el inglés: traducir o confirmar que se dice igual en castellano  
  ES: TATTLEDEX
### espacios (5)
- `0x163524E` `#78f3054b` doble espacio  
  ES: Ésta es la FICHA de ENTRENADOR\nde {DYN_00} {DYN_01}…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIEMPO J.:    {DYN_04}:{DYN_05}\p  
  EN: This is {DYN_00} {DYN_01}’s\nTRAINER CARD…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIME:    {DYN_04}:{DYN_05}\p
- `0x162321B` `#95403b2c` doble espacio  
  ES: {KEY_0A}EVOS  {KEY_00}VER  {KEY_04}FORMAS  
  EN: {KEY_0A}EVOs  {KEY_00}CHECK  {KEY_04}FORMs
- `0x1623628` `#dc58e35c` doble espacio  
  ES: {KEY_00}MODO FORMA  {KEY_04}EVOS  
  EN: {KEY_00}FORM MODE  {KEY_04}EVOs
- `0x15D83D5` `#fee4347d` palabra repetida: «EE ee»  
  ES: ¡EE ee aa! (Vas a tener que ganar\nCOMBATES SALVAJES si quieres llegar a\lalgún sitio en este reino.\p¡Y si no puedes mover una roca,\ngolpea el bloque “!” para  
  EN: EE ee aa! (You’re gonna have to win WILD\nBATTLES if you wanna get anywhere in\lthis kingdom.\pOh and if you can’t move a boulder, hit\nthe ! block to reset it!
- `0x15F3540` `#7d95f7a5` espacio antes de signo  
  ES: ¡Dato curioso número 4!\pAlgunos sprites shiny tienen referencias\no detalles secretos.\p¿Oh, esperas que te diga cuáles son?\nEso le quita la gracia.\p¿No me c  
  EN: Fun Fact Number 4!\pSome shiny sprites have references or\nsecret details!\pOh, do you expect me to say what they\nare? That takes away the fun of it\pDon’t bel
### flecha (27)
- `0x163895E` `#6f7eb44a` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: Éste es el archiconocido\nHALL de las CLASIFICACIONES.\pAquí es donde inmortalizamos a los\nENTRENADORES que dejan récords\linolvidables en el FRENTE de BATALLA  
  EN: This is the RANKING HALL.\pThis is where we recognize the immortal\nTRAINERS who left great records in\lBATTLE FRONTIER events.
- `0x2B5C62` `#756d9ebb` línea de 230 px > 216 (caja): «SaveBlock1 size: ·b/·b.» (el inglés tampoco cabe con el comodín estimado: seguramente es un número o nombre corto; mirar en pantalla)  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x1583D72` `#c45376aa` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x1583D72` `#c45376aa` palabra suelta en la última línea: «“{STR_VAR_1}”.»  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x1643645` `#2601b46c` palabra suelta en la última línea: «POKéMON.»  
  ES: ¡Saludos a nuestros telespectadores!\nEs la hora de las NOTICIAS POKéMON.\pEl chico más famoso de CIUDAD\nPORTUAL, el gran CURRO,\lvuelve a estar en portada.\pA  
  EN: Greetings!\nIt’s time for POKéMON NEWS.\pSLATEPORT’s most popular kind of guy,\nthe ENERGY GURU, is in the news again!\pHe promises to, “Stupendously go for\nit
- `0x1FB762C` `#dd10111f` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¿Eh? ¿Me hablas a mí?\nSoy el PROGRAMADOR.\pMe pregunto cómo serán las\nTRAGAPERRAS por aquí…\pPor cierto, la traducción al castellano\nes obra de {STR_VAR_1}.
- `0x16397C3` `#4cd0b917` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¿Qué pasa, qué pasa?\pHe visto a un tipo muy sospechoso\nmerodeando por el LABORATORIO del\lPROF. COZMO…  
  EN: Something’s happening,\nand I don’t like it!\pI’ve seen shady characters wandering\nin and out of PROF. COZMO’s home…
- `0x163A57A` `#11624ac0` línea que acaba en «la» (corte tras artículo/pronombre)  
  ES: ¿Qué es lo que está de moda? ¡Pues\n“{STR_VAR_1}”, claro!\p¡No puedo imaginarme lo que sería la\nvida sin “{STR_VAR_1}”!  
  EN: What’s in vogue? Why, it has to be\n“{STR_VAR_1}”!\pI can’t imagine what life would be like\nwithout “{STR_VAR_1}”!
- `0x163B738` `#487526ee` palabra suelta en la última línea: «equilibrada.»  
  ES: ¿Quieres un consejo?\pDebes entrenar POKéMON\nde distintos tipos de manera\lequilibrada.\pNo es buena idea tener un único\nPOKéMON fuerte.\pSi su tipo le pone e  
  EN: Want a tip for battling?\pI’d say it’s raising different kinds\nof POKéMON in a balanced manner.\pIt’s no good to make just one\nPOKéMON strong.\pIf it has a ty
- `0x163B939` `#e405d3b6` palabra suelta en la última línea: «fuertes.»  
  ES: ¡Chubidubidú!\pAlgunos me llaman el “MACHACARROCAS”,\npero me parece que no es respetuoso.\pMerezco más consideración. Algo así\ncomo el “MAESTRO GOLPE ROCA”.\p  
  EN: Woohoo!\pI hear people call me the ROCK SMASH\nGUY, but I find that sort of degrading.\pI think I deserve a bit more respect,\nlike maybe the ROCK SMASH DUDE.\p
- `0x163BAD5` `#28f184f5` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¿Sabes que puedes luchar contra un\namigo en el COLISEO?\pCuando consigues un récord, lo ponen\nen la pared para que lo vean todos.\pImagínate el papelón si pie  
  EN: Did you know that you can link battle\nat the COLOSSEUM here?\pThey put up your record on the wall\nfor everyone to see.\pIt’s embarrassing if you lose more\nof
- `0x163D649` `#c5a99a64` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\pCon este METEORITO, lo del \nMONTE CENIZO va a…  
  EN: Hehehe!\pWith this METEORITE, that thing in\nMT. CHIMNEY will…
- `0x16428D9` `#ee4a5b2d` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Eh!\n¡Tu cara me suena!\p¡Si estás por aquí, seguro que\npretendes volver a fastidiarnos!\pMequetrefe, ¿de veras piensas\nque puedes vencer al EQUIPO AQUA?\p¡P
- `0x163DFCA` `#4ad19ba2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Aquí ponemos a prueba la valentía\nde los ENTRENADORES!\p¡Te doy la bienvenida\na la PIRÁMIDE BATALLA!\pYo soy el guía de las\nEXPEDICIONES de COMBATES.  
  EN: Where the courage of TRAINERS\nis put to the test!\pWelcome to the BATTLE PYRAMID!\pI am your guide to\nthe Battle Quest.
- `0x163E395` `#4c4e24f2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Eh, qué tal! Si quieres saber algo sobre\nel FRENTE de BATALLA, yo soy tu hombre.\pSe puede decir que soy\nel FOROFO del FRENTE.\pSólo para asegurarme,\ntú ent  
  EN: Howdy! When it comes to news about\nthe BATTLE FRONTIER, I’m no. 1.\pYou can think of me as\nthe FRONTIER MANIAC.\pJust checking, but you are a TRAINER,\nisn’t 
- `0x163E4CB` `#53940c3f` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\n¡Yo puedo decirte lo que piensan los\lPOKéMON sobre esto de los combates!\pPorfa, ¿me dejas ver tus POKéMON?  
  EN: Ehehe!\nI can tell what POKéMON are thinking!\pPlease!\nCan I see your POKéMON?
- `0x163E86B` `#dbbd5cf1` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Antes ha estado aquí alguien con un \nPOKéMON que no había visto nunca!\pPor lo menos nadie me habló de él\nen la ESCUELA de ENTRENADORES.\pYa me gustaría sabe  
  EN: There was someone here using a \nPOKéMON I’ve never seen before.\pI never learned about it at\nTRAINER’S SCHOOL at least.\pI wonder where you can catch POKéMON\
- `0x163EB71` `#e6c04716` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Soy el BUSCATESOROS MARINOS!\pSoy ese increíble tipo que bucea en las\nprofundidades oceánicas en busca de\lfabulosos tesoros sumergidos.  
  EN: I’m the DIVING TREASURE HUNTER!\pI’m the awesome dude who makes\ndeep-sea dives to gather treasures\lresting at the bottom.
- `0x163EC1C` `#7e59ad7d` línea que acaba en «os» (corte tras artículo/pronombre)  
  ES: Hay una copia de SUPER MARIO BROS. 3\nen la NES.\pAl lado hay otra copia de\nSUPER MARIO BROS. 3 con una nota.\p“¡Enhorabuena, CAMPEÓN C.A.P. LUIGI!\n¡Espero qu  
  EN: There’s a copy of SUPER MARIO BROS. 3\nin the NES.\pThere’s another copy of SUPER MARIO\nBROS. 3 next to it with a note attached.\p’Congratulations C.A.P. CHAMP
- `0x158496F` `#fd413678` palabra suelta en la última línea: «SETANUBE.»  
  ES: ¡Uuuuh, porque mola! Y es que no\ntengo tanta distancia con la TIENDA\lSETANUBE.\p¡Asúmelo, no voy a parar! Mejor\ninstala un tragaluz en vez de arreglar\lel ag  
  EN: Uuuuh, because it’s awesome?\nAnd I don’t have that kind of\ldistance with the CLOUD CAP MART.\pJust face it, I’m not going to stop.\nYou should just install th
- `0x163FDA6` `#cd25ff6a` línea que acaba en «mi» (corte tras artículo/pronombre)  
  ES: ¿Qué es esto?\n¿Qué he hecho?\p¡Anda, qué guay! Me he construido mi\npropio cuartel general aquí gracias a\lun movimiento POKéMON.\p¡Tengo una idea! Te daré est  
  EN: What’s that?\nWhat am I doing?\pI’m thinking about making my own room\nhere using a POKéMON move.\pI know! I’ll give you this TM.\nWill you use it to make your 
- `0x163FEB6` `#4352997d` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Hola! Tú has participado en un\nCONCURSO POKéMON, ¿verdad?\lSe ve por los POKéMON que tienes.\pSoy reportero. Trabajo en una historia\nsobre los CONCURSOS POKé  
  EN: Oh, hello! You were in a POKéMON\nCONTEST, weren’t you?\lIt’s easy to tell from your POKéMON.\pI’m a reporter. I’m working on a story\non POKéMON CONTESTS.\pIf 
- `0x15EBF20` `#02bf161f` palabra suelta en la última línea: «entiendes.»  
  ES: ¿Piensas subir al segundo piso?\nUn consejo: no tengas miedo de caerte.\p¡Ah! Y siempre puedes HUIR de vuelta\na esta zona de descanso, tú ya me\lentiendes.  
  EN: You thinking of proceeding to the\nsecond floor? A word of advice: don’t\lbe afraid to fall down.\pOh, and you can also always ESCAPE back\nto this rest area, i
- `0x15EBF20` `#02bf161f` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: ¿Piensas subir al segundo piso?\nUn consejo: no tengas miedo de caerte.\p¡Ah! Y siempre puedes HUIR de vuelta\na esta zona de descanso, tú ya me\lentiendes.  
  EN: You thinking of proceeding to the\nsecond floor? A word of advice: don’t\lbe afraid to fall down.\pOh, and you can also always ESCAPE back\nto this rest area, i
- `0x1641440` `#6f3abfe4` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x1641772` `#0927baeb` línea que acaba en «lo» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
- `0x1641772` `#0927baeb` línea que acaba en «tu» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
### frase_variantes (1)
- `0x1616FC6` `#f19b1256` «{PH_20} sent out\n{RIVAL}!» tiene 3 traducciones: «¡{PH_20} envió\na {RIVAL}!» ×3 (0x1616FC6, 0x161701B, 0x161700B); «¡{RIVAL} es la CAPTURA enviada \npor {PH_1C} {PH_1D}!» ×2 (0x1616F68, 0x161B981); «¡{PH_1C} {PH_1D} ha sacado\na {PH_00}!» ×1 (0x1616FAF)  
  ES: ¡{PH_20} envió\na {RIVAL}!  
  EN: {PH_20} sent out\n{RIVAL}!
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
- `0x15F3841` `#22aeee7d` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Dato curioso número 6!\pMi CAPTURA favorita es HEAVE-HO\n(mi amado) y mi POKéMON favorito es\lGRAFAIAI (mi hijo).  
  EN: Fun Fact Number 6!\pMy favorite CAPTURE is HEAVE-HO (my\nbeloved) and my favorite POKéMON is\lGRAFAIAI (my child).
- `0x1528373` `#fbeacd6a` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: Mi hijo está participando\nen el CONCURSO.  
  EN: My child is in this CONTEST.
- `0x154116B` `#a9615d7b` «hija» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Venga, hija mía!\n¡Vete y gana unos combates por papá!\pEres igualita a tu madre,\n¡contigo no va a poder nadie!  
  EN: Go on, my baby sweetie!\nGo rack up some wins for Daddy!\pYou’re just like your mother,\nso you’ll be dominating!
- `0x15F10FC` `#3838f975` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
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
- `0x15D5119` `#0770dc0c` interjección inglesa sin adaptar: «Ugh»  
  ES: Ugh…  
  EN: Urk…
- `0x158554B` `#5f5b8249` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH! ¡MARIO! ¿¡Tú también estás aquí!?\pMira, no hemos venido a causar problemas.\nNo es que necesite más líos con\lel PRÍNCIPE cerca.\pYa es bastante ayudar a  
  EN: GAH! MARIO! You’re here too?!\pLook, we’re not here to cause.\nany trouble. Not that I need any\lmore trouble with the PRINCE around.\pIt’s already a lot to hel
- `0x15DD771` `#ef2642f8` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH!  
  EN: GAH!
- `0x15ED6A4` `#65b9e584` interjección inglesa sin adaptar: «GAH»  
  ES: ¡GAH! ¡¿MARIO?! Espera, se supone que\ndebo estar aquí, cálmate…\p¡Ejem! Yo, el honorable KAMEK, estoy aquí\nen lugar del SEÑOR BOWSER. La PRINCESA\llo invitó o  
  EN: GAH! MARIO?! Wait, I’m supposed to be\nhere, calm down…\pAhem! I, the honorable KAMEK, am here in\nLORD BOWSER’S place. He was officially\linvited by the PRINCE
### nombre_en_ingles (6)
- `0x161C00B` `#48920336` «MYSTERY GIFT» se queda en inglés; la tabla del juego dice «REGALO MIST.» [nombre_en_ingles:MYSTERY GIFT]  
  ES: MYSTERY GIFT no se puede usar mientras\nel Adaptador inalámbrico esté conectado.  
  EN: MYSTERY GIFT can’t be used while\nthe Wireless Adapter is attached.
- `0x156AC6D` `#3f0cf4cf` «TOADSWORTH» se queda en inglés; la tabla del juego dice «M. KINOPIO» [nombre_en_ingles:TOADSWORTH]  
  ES: Ya me encargo yo.\pTOADSWORTH envió un folleto explicando\ncómo se juega todo.\pSe lo he estado leyendo al PRÍNCIPE a\nla hora de dormir.  
  EN: No need, I’m already on it.\pTOADSWORTH sent out a pamphlet\nexplaining how everything plays.\pI’ve been reading it to the PRINCE for\nbedtime.
- `0x15D94DA` `#4f5da63a` «CHAMPION» se queda en inglés; la tabla del juego dice «CAMPEÓN» [nombre_en_ingles:CHAMPION]  
  ES: ¡UF! Sigo sin estar a tu altura,\nMARIO. ¡Es de lo más frustrante!\lParece que nunca voy a poder plantarle\lcara al CHAMPION, pero supongo que\llas reglas son l  
  EN: UGH! I’m still no match for you, MARIO.\nWhich is really frustrating! It feels\llike I’m never gonna be able to stand up\lto the CHAMPION, but I suppose rules\l
- `0x15DCD0A` `#8c58173d` «Captain Toad» se queda en inglés; la tabla del juego dice «Capitán Toad» [nombre_en_ingles:Captain Toad]  
  ES: ¡¿Has conseguido sacar a Captain Toad\ndel Mundo 5?!?!?\pPor favor, informa de este error en\nel servidor de Discord de Too Many\lProductions, con los pasos que  
  EN: You managed to get Captain Toad out of\nWorld 5?!?!?\pPlease report this bug to the Too Many\nProductions discord server with steps\lon how you accomplished it.
- `0x1641440` `#6f3abfe4` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x164163C` `#8db7e760` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\n¿H-hola? ¿Son las oficinas de\nNEW DONK THERAPY?\p¿No?\n¿Eres MARIO?\p\lTío… ¿Por qué contestas llamadas\nde un edificio de oficinas?\pPues s  
  EN: … … … … … Beep!\p\nH-Hello? Is this the\nNEW DONK THERAPY offices?\pNo?\nThis is MARIO?!\p\lBro… Why are you answering calls for\nan office building?\pWell, if 
### palabra_partida_guion (21)
- `0x160ABD2` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160AC6D` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160ACC9` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160ACFE` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160AFEA` `#29da99dc` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo NORMAL.  
  EN: A hold item that\nraises the power of\nNormal-type moves.
- `0x160B01F` `#c6949c38` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FUEGO.  
  EN: A hold item that\nraises the power of\nFire-type moves.
- `0x160B053` `#3c2a4bb3` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo AGUA.  
  EN: A hold item that\nraises the power of\nWater-type moves.
- `0x160B0BD` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160B0F2` `#9fad4bb5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo HIELO.  
  EN: A hold item that\nraises the power of\nIce-type moves.
- `0x160B15A` `#3d347908` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo VENENO.  
  EN: A hold item that\nraises the power of\nPoison-type moves.
- `0x160B18F` `#9e96564b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo TIERRA.  
  EN: A hold item that\nraises the power of\nGround-type moves.
- `0x160B1C4` `#e9ca5ce5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo VOLADOR.  
  EN: A hold item that\nraises the power of\nFlying-type moves.
- `0x160B231` `#084da909` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo BICHO.  
  EN: A hold item that\nraises the power of\nBug-type moves.
- `0x160B265` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160B298` `#2839a196` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FANTASMA.  
  EN: A hold item that\nraises the power of\nGhost-type moves.
- `0x160B707` `#5801c766` palabra partida con guion «ba-/ja»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, lanza\nun destello que ba-\nja la PRECISIÓN.  
  EN: A hold item that\ncasts a glare to\nreduce accuracy.
- `0x160B73F` `#367fc27c` palabra partida con guion «restau-/ra»: llevarla entera a la línea siguiente  
  ES: Al llevarla, restau-\nra características\ndebilitadas.  
  EN: A hold item that\nrestores any\nlowered stat.
- `0x160D110` `#72291967` palabra partida con guion «gra-/nizo»: llevarla entera a la línea siguiente  
  ES: Tormenta de gra-\nnizo dañina salvo\npara el tipo HIELO.  
  EN: Creates a hailstorm\nthat damages all\ntypes except Ice.
- `0x160D479` `#7040048e` palabra partida con guion «eléc-/trico»: llevarla entera a la línea siguiente  
  ES: Duro ataque eléc-\ntrico que puede\nparalizar al rival.  
  EN: A powerful electric\nattack that may\ncause paralysis.
- `0x160D785` `#3dd32096` palabra partida con guion «tremen-/damente»: llevarla entera a la línea siguiente  
  ES: Ataque tremen-\ndamente rápido\ne ineludible.  
  EN: An extremely fast\nattack that can’t\nbe avoided.
- `0x1629CBC` `#15fcbc2b` palabra partida con guion «paraliza-/dos»: llevarla entera a la línea siguiente  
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
- `0x1F1250C` `#92ea8e99` mapa traducido (puntero 0x1F7400) usa 2 piezas que el inglés no usaba (0xCF, 0xD9…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x1F7400)  
  EN: (mapa)
- `0x1F0F8D0` `#2ef95190` mapa traducido (puntero 0x7B6F14) usa 6 piezas que el inglés no usaba (0x10, 0x110, 0x114, 0x233, 0x313, 0x332…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x7B6F14)  
  EN: (mapa)
- `0x1F0F088` `#043bc414` mapa traducido (puntero 0x8CBD64) usa 2 piezas que el inglés no usaba (0x82, 0x228…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa 0x8CBD64)  
  EN: (mapa)
### plural_cfru (4)
- `0x161C951` `#00f3a581` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has tirado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Threw away {STR_VAR_2}\n{STR_VAR_1}(s).
- `0x161C966` `#2f59a613` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Seguro que quieres\ntirar {STR_VAR_2}\n{STR_VAR_1}(s)?  
  EN: Is it okay to\nthrow away {STR_VAR_2}\n{STR_VAR_1}(s)?
- `0x161C871` `#97f3bc14` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Cuántas unidades de\n{STR_VAR_1}(s) quieres dejar?  
  EN: Deposit how many\n{STR_VAR_1}(s)?
- `0x161C89B` `#caae56d6` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has depositado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Deposited {STR_VAR_2}\n{STR_VAR_1}(s).
### poke_sin_tilde (2)
- `0x157EE5D` `#c1cdeb59` «POKEY» sin tilde: va «Poké…»  
  ES: ¡Debí imaginarlo, había un POKEY\nescondido ahí dentro!\pEn fin, gracias de todos modos por\nencargarte de él. Ahora mi arbusto por\lfin se podrá podar como es   
  EN: I should have known a POKEY was hiding\nin there!\pWell, thanks anyway for taking care of\nit. Now my bush can be trimmed properly.
- `0x157EF01` `#6f4c5ccb` «POKEY» sin tilde: va «Poké…»  
  ES: MARIO examina el arbusto…\pEl POKEY SALVAJE ha saltado para atacar.  
  EN: MARIO inspects the bush…\pThe WILD POKEY leaped out to attack!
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
- `0x15FE215` `#4149481f` 39 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Volador  
  EN: Flying
- `0x15FE236` `#80e9a56c` 48 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Fantasma  
  EN: Ghost
- `0x15FE272` `#a572b0af` 49 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Siniestro  
  EN: Dark
- `0x15FE1DB` `#9c8fd814` 158 px y el inglés más ancho de su tabla mide 150 (tabla 0x42AD14): medir en pantalla  
  ES: Fotodestrucción Apocalíptica  
  EN: Light That Burns The Sky
- `0x1602D7F` `#ef086387` 247 px y el inglés más ancho de su tabla mide 231 (tabla 0x7EA918): medir en pantalla  
  ES: Tortuga que cabalga sobre una nube. Lanza\nhuevos de Pinchón para atacar; al eclosionar se\nconvierten en Pinchones. En gran número,\nabruman rápido a sus enemi  
  EN: A turtle riding a cloud. It throws\nSpiny Eggs to attack, which eventually\nhatch and turn into Spinies; in large\nnumbers, they quickly overwhelm foes.
- `0x161F4AF` `#bedc9e15` 212 px y el inglés más ancho de su tabla mide 207 (tabla 0x7EFC94): medir en pantalla  
  ES: Guarda CAPTURAS del equipo en las CAJAS.  
  EN: Store CAPTURES in your party in BOXES.
- `0x161EE65` `#134689a2` 102 px y el inglés más ancho de su tabla mide 96 (tabla 0x81996C): medir en pantalla  
  ES: FOSO: EXPLORADORES  
  EN: PIT: EXPLORERS
- `0x1610689` `#adb741a7` 99 px y el inglés más ancho de su tabla mide 93 (tabla 0x81A930): medir en pantalla  
  ES: ACADEMIA DIAMANTE  
  EN: DIAMOND ACADEMY
### tabla_ingles_suelta (1)
- `0x7D889B` `#3c205858` entrada de la tabla 0x7EA0F0 (puntero 0x7EA8F4, junto a la tabla) sin inventariar (pegada a datos, sin FF delante) y en inglés: traducirla en su sitio si cabe o reapuntar ese puntero  
  ES: \nWhy is it looking at me like that?
### tabla_registro_sin_caja (5)
- `0x160F363` `#fda7ecbd` tabla de registros (paso 28, 68 nombres, 0x8187F0) sin caja medida: 3 nombres pasan del inglés más ancho (203 px), p. ej. «Se dice que la baya ha crecido llena de bultos» 236, «Una baya peculiar con una mezcla de sabores.» 232, «Crece más despacio que la Zreza y otras.» 209. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x8187F0": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Se dice que la baya ha crecido llena de bultos  
  EN: The Berry is said to have grown lumpy
- `0x160F1C2` `#827f5d9a` tabla de registros (paso 28, 68 nombres, 0x8187F4) sin caja medida: 5 nombres pasan del inglés más ancho (199 px), p. ej. «Cuanto más pequeña es la baya, más sabrosa.» 228, «La baya grande tiene un sabor equilibrado.» 220, «cambia; con cuidado, puede dar dos bayas.» 214. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x8187F4": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Cuanto más pequeña es la baya, más sabrosa.  
  EN: The smaller the Berry, the tastier.
- `0x161F930` `#cedae78e` tabla de registros (paso 24, 21 nombres, 0x82D2A4) sin caja medida: 4 nombres pasan del inglés más ancho (161 px), p. ej. «Busca palabras que describan tus» 174, «Busca palabras que describan tus» 174, «Busca palabras que describan tus» 174. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x82D2A4": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Busca palabras que describan tus  
  EN: Find words that describe your
- `0x1624FC0` `#8a4f729d` tabla de registros (paso 8, 21 nombres, 0xE985B8) sin caja medida: 7 nombres pasan del inglés más ancho (129 px), p. ej. «ESCUELA DE COMBATE VILLA TOAD» 162, «ESCUELA DE COMBATE VILLA TOAD» 162, «ESCUELA DE COMBATE VILLA TOAD» 162. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0xE985B8": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: ESCUELA DE COMBATE VILLA TOAD  
  EN: TOAD TOWN BATTLE SCHOOL
- `0x1625603` `#adb741a7` tabla de registros (paso 48, 20 nombres, 0xE98680) sin caja medida: 5 nombres pasan del inglés más ancho (87 px), p. ej. «ACADEMIA DIAMANTE» 99, «ACADEMIA DIAMANTE» 99, «CASTILLO de PEACH» 96. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0xE98680": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: ACADEMIA DIAMANTE  
  EN: DIAMOND ACADEMY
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
| funcional | 162 |
| visual | 21 |

Procedencia y cobertura: `barrido_procedencia.json`; detalle: `barrido_clasificado.json`.
