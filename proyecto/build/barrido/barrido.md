# Barrido automático

- ROM barrida: supermariomon_es.gba, CRC32 5CCD068F
- ROM supermariomon_es.gba (BPEE, EM): 20559 textos apuntados; emparejado con el inglés: sí (23904 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 28, listados aparte y sin contar
- Motor: em
- Combate con nombres reales: especie «Kangaskhan» 60 px, habilidad «LOACA NUEVA DONK» 90 px, movimiento «Ráf. Demoledora» 81 px
- descripcion_mochila: no se encontró la tabla de objetos
- lz77_desbordado: 0 flujos LZ77 desbordados
- nombre_cortado_en_celda sin comprobar: cartel de habilidad en combate y DexNav (ancho de celda desconocido; mirarlo en el emulador y, si es más estrecho, declararlo en la config «celdas_nombres» {tipo: {lugar: px}})
- termino_juego_incoherente: 85 términos del juego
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

**0 ERROR · 297 AVISO · 158 aceptados en excepciones** (· 27 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | calcos | 2 | Calcos del inglés y palabras de América (revisión de calidad del 22-nov, 974 filas en 13 juegos: «no son rival para ti», «encontrar en su corazón», «--», «¿A dónde vas?», «no hay forma de que») |
| AVISO | codigos | 1 | Comodines perdidos, color inicial no repuesto |
| AVISO | combate_real | 50 |  |
| AVISO | easychat | 1 | ~880 palabras del Easy Chat en inglés (Lazarus) |
| AVISO | espacios | 5 | Dobles espacios y palabras repetidas en RR |
| AVISO | ficha_huevo_ancho | 1 | SoulGold v0.992 (jugadores, 30-nov): «Parece que este Huevo va a tardar» cortado en la ficha |
| AVISO | flecha | 21 | Flecha cortada / cajas que no caben (todas las traducciones) |
| AVISO | frase_variantes | 1 |  |
| AVISO | genero_escena | 5 |  |
| AVISO | grafico_ingles | 8 | Buscador de la Pokédex, DexNav y «TUNING» de SoulGold (smol); Casino: «CREDIT», «A:FLAP», «PRESS A» y el fondo del Pachinko sin comprimir («CREDITS») |
| AVISO | grafico_ingles_pantalla | 1 | Derby del Casino de SoulGold: rótulos que solo se forman con el tilemap (BET, PAYOUT, SPECIES…); fondos montados de los minijuegos |
| AVISO | guion_ingles_operando | 9 | Monomyth v0.4 (SeCaVa, 1-dic): «Several Pokémon», «D-Damn it…», «{PLAYER} was given ¥4000!» en inglés tras operandos de guion |
| AVISO | hijo_genero | 4 | «hija/hijo» al revés en boca de los padres del rival de otro sexo (SoulGold: comodín de género invertido) |
| AVISO | ingles | 9 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |
| AVISO | ingles_literal | 8 | Lazarus 0.995: « was made!» de la Licuadora en inglés (literal de ldr 0xD7974, texto corto que no ve «ingles») |
| AVISO | moneda_formato_mixto | 8 | Monomyth v0.4 (SeCaVa, 1-dic): «¥4.000» ×50 y «4.000¥» ×13 en el mismo juego |
| AVISO | multichoice_ancho_vs_ingles | 28 | Unbound v1.28 (jugador, 1-dic): «Estás en: P1» cortado por la izquierda en la ventana del ascensor (en inglés cabe) |
| AVISO | nombre_en_ingles | 4 | SoulGold v0.76: «Wellspring Mask» en inglés dentro de su descripción (la tabla dice Máscara Fuente); Unbound «Magnolia Cafe» |
| AVISO | palabra_partida_guion | 21 | SoulGold «eléc-/trico» 0x1FFDCEC, Odyssey v0.21: palabra partida con guion a final de línea |
| AVISO | pegados | 3 | «rivalaudino», «hundidCharmander» |
| AVISO | pieza_pisada | 4 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | plural_cfru | 4 | Unbound v1.13 «Polvo Máx.s» y Radical Red v1.01 «Imánes»/«Pociónes»: el plural inglés del CFRU añade «s» a cualquier nombre de objeto |
| AVISO | poke_sin_tilde | 2 | «Poke Ball» sin tilde en Ghost Grey |
| AVISO | rotulo_tabla | 56 |  |
| AVISO | serie_incoherente | 1 | SoulGold v0.992 (jugadores, 30-nov): Carburantes Máx con «Maximiza…» y el de Velocidad con «Sube al máximo…» |
| AVISO | tabla_ancho | 8 | Rótulos de menú y ficha que no caben («Guardar partic…», Mandíb. Fuerte) |
| AVISO | tabla_ingles_suelta | 1 | Hyper Emerald v0.41: «Twinleaf», «Cool move», «Cleared the Dark Tower» en inglés (entradas de tablas traducidas, sin FF delante) |
| AVISO | tabla_registro_sin_caja | 5 |  |
| AVISO | termino_juego_incoherente | 19 | FFVI Dark Sorcerer (jugador, 26-nov): «corona esclava» en el prólogo con «corona de titiritero» en el resto |
| AVISO | unidades | 2 |  |
| AVISO | variante_pieza_grafica | 5 | Unbound v1.03: barra de vida 0xD11BC4, «HP» → «PS» en las piezas 1-2 y la variante de otra paleta (piezas 0 y 65) seguía «HP» |
| DUDOSO | espacios | 1 | Dobles espacios y palabras repetidas en RR |
| DUDOSO | flecha | 2 | Flecha cortada / cajas que no caben (todas las traducciones) |
| DUDOSO | ingles | 24 | Inglés visible en RR/Unbound/SoulGold (textos pegados a scripts, «Gible’s nickname?») |

## ERROR


## AVISO

### calcos (2)
- `0x15DCD0D` `#4848d46e` calco «Too»: palabra inglesa alargada o suelta dentro de texto castellano: «también», «tan»… con el mismo alargamiento si es un tic del personaje  
  ES: ¡¿Has sacado al CAPITÁN TOAD\ndel Mundo 5?!?!?\pPor favor, informa de este error\nen el Discord de Too Many Productions\ly explica cómo lo has conseguido.\pTe d  
  EN: You managed to get Captain Toad out of\nWorld 5?!?!?\pPlease report this bug to the Too Many\nProductions discord server with steps\lon how you accomplished it.
- `0x15F27A3` `#5bb830ba` calco «Too»: palabra inglesa alargada o suelta dentro de texto castellano: «también», «tan»… con el mismo alargamiento si es un tic del personaje  
  ES: Me llamo Lux Thornton, más conocido\nen internet como CannonsCreative\lo Cannons.\pTú lo llamas doxeo completo, yo lo llamo\nbranding. No es lo mismo.\pHe traba  
  EN: My name is Lux Thornton, better known\nonline as CannonsCreative or Cannons.\pYou call it a full dox, I call it branding.\nWe are not the same.\pI’ve been worki
### codigos (1)
- `0x160D527` `#6a528133` comodines distintos al inglés: faltan [], sobran ['SUPER_ER']  
  ES: 1.{SUPER_ER} turno: cava.\n2.º turno: ataca.  
  EN: Digs underground\nthe 1st turn, then\nstrikes next turn.
### combate_real (50)
- `0x1615410` `#5d0db854` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· está concentrándose!»  
  ES: ¡{PH_10} está concentrándose!  
  EN: {PH_10} is getting\npumped!
- `0x16155DC` `#4d243dc4` línea de 289 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 189 px): «¡· ha acumulado RESERVA ·!»  
  ES: ¡{PH_0F} ha acumulado RESERVA {PH_00}!  
  EN: {PH_0F} stockpiled\n{PH_00}!
- `0x16159D5` `#7fd6af29` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· sufre daño por las PÚAS!»  
  ES: ¡{PH_13} sufre daño por las PÚAS!  
  EN: {PH_13} is hurt\nby spikes!
- `0x1615AEE` `#2fa0e7c5` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha eliminado las PÚAS!»  
  ES: ¡{PH_0F} ha eliminado las PÚAS!  
  EN: {PH_0F} blew away\nspikes!
- `0x1615B7A` `#dfd9ef03` línea de 212 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· se ha convertido en»  
  ES: ¡{PH_10} se ha convertido en\nel centro de atención!  
  EN: {PH_10} became the\ncenter of attention!
- `0x1615C5A` `#c0b96d5d` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en la MOFA!»  
  ES: ¡{PH_10} ha caído en la MOFA!  
  EN: {PH_10} fell for\nthe Taunt!
- `0x161633E` `#1222422a` línea de 274 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 206 px): «¡· ha sufrido daño por ·»  
  ES: ¡{PH_0F} ha sufrido daño por {PH_00}\nde {PH_10}!  
  EN: {PH_0F} was hurt by\n{PH_10}’s {PH_00}!
- `0x1617713` `#026c5a61` línea de 223 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha aguantado el golpe»  
  ES: ¡{PH_10} ha aguantado el golpe\nusando {PH_19}!  
  EN: {PH_10} endured\nthe hit using {PH_19}!
- `0x1617781` `#b6561318` línea de 209 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 182 px): «¡· ha sido gravemente»  
  ES: ¡{PH_11} ha sido gravemente\nenvenenado por {PH_16}!  
  EN: {PH_11} was badly\npoisoned by the {PH_16}!
- `0x16177FE` `#9c899471` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha sido identificado!»  
  ES: ¡{PH_10} ha sido identificado!  
  EN: {PH_10} was\nidentified!
- `0x1617B87` `#ad015b65` línea de 237 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· ha quedado atrapado por»  
  ES: ¡{PH_10} ha quedado atrapado por\nun remolino de magma!  
  EN: {PH_10} became\ntrapped by swirling magma!
- `0x1617BF9` `#0e35d935` línea de 239 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su guardia»  
  ES: ¡{PH_0F} ha compartido su guardia\ncon el objetivo!  
  EN: {PH_0F} shared its\nguard with the target!
- `0x1617C27` `#2fe160a0` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha compartido su poder»  
  ES: ¡{PH_0F} ha compartido su poder\ncon el objetivo!  
  EN: {PH_0F} shared its\npower with the target!
- `0x1617CB4` `#ad847784` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 187 px): «¡· ha sido lanzado al aire!»  
  ES: ¡{PH_10} ha sido lanzado al aire!  
  EN: {PH_10} was hurled\ninto the air!
- `0x1617D1C` `#b70b882f` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 153 px): «¡· ha caído en picado!»  
  ES: ¡{PH_10} ha caído en picado!  
  EN: {PH_10} fell\nstraight down!
- `0x1617D34` `#b41527f7` línea de 225 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 197 px): «¡· se ha transformado en»  
  ES: ¡{PH_10} se ha transformado en\ntipo {PH_00}!  
  EN: {PH_10} transformed\ninto the {PH_00} type!
- `0x1617D57` `#617ef9f3` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 178 px): «¡· ha adquirido Simple!»  
  ES: ¡{PH_10} ha adquirido Simple!  
  EN: {PH_10} acquired\nSimple!
- `0x1617EFD` `#9699a2a4` línea de 264 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · se ha agotado!»  
  ES: ¡{PH_00} de {PH_0F} se ha agotado!  
  EN: {PH_0F}’s {PH_00}\nwore off!
- `0x161836E` `#133a7365` línea de 215 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· por fin se ha puesto»  
  ES: ¡{PH_0F} por fin se ha puesto\nlas pilas!  
  EN: {PH_0F} finally got\nits act together!
- `0x16185CC` `#773386e6` línea de 214 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «¡· ha sido envenenado!»  
  ES: ¡{PH_13} ha sido envenenado!  
  EN: {PH_13} was poisoned!
- `0x16185E4` `#0d581019` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 151 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_13} ha quedado atrapado en\nuna RED VISCOSA!  
  EN: {PH_13} was\ncaught in a Sticky Web!
- `0x16186C0` `#20fcba3b` línea de 288 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no puede subir más!»  
  ES: ¡{PH_00} de {PH_10} no puede subir más!  
  EN: {PH_10}’s {PH_00}\nwon’t go higher!
- `0x1618C6D` `#f9db754c` línea de 220 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 173 px): «¡· ha caído en el AMAGO!»  
  ES: ¡{PH_10} ha caído en el AMAGO!  
  EN: {PH_10} fell for\nthe feint!
- `0x1618DA1` `#bf2fe1ff` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 180 px): «¡· se cura gracias al CAMPO»  
  ES: ¡{PH_0F} se cura gracias al CAMPO\nDE HIERBA!  
  EN: {PH_0F} is healed\nby the grassy terrain!
- `0x1618EAB` `#0c142bff` línea de 227 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 205 px): «¡· ha usado el movimiento»  
  ES: ¡{PH_0F} ha usado el movimiento\nindicado por {PH_00}!  
  EN: {PH_0F} used the move\ninstructed by {PH_00}!
- `0x1617F16` `#dcdd4c03` línea de 211 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 155 px): «¡· puede volver a usar»  
  ES: ¡{PH_0F} puede volver a usar\nmovimientos de sonido!  
  EN: {PH_0F} can\nuse sound-based moves again!
- `0x1618FF2` `#92db0658` línea de 221 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· ha curado el problema»  
  ES: ¡{PH_0F} ha curado el problema\nde {PH_10}!  
  EN: {PH_0F} cured\n{PH_10}’s problem!
- `0x16190CD` `#d942f41e` línea de 235 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 191 px): «¡· se ha enamorado gracias»  
  ES: ¡{PH_13} se ha enamorado gracias\na {PH_16}!  
  EN: {PH_13} fell in love\nfrom the {PH_16}!
- `0x1619115` `#cfefbc97` línea de 257 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 202 px): «¡· de · no ha bajado!»  
  ES: ¡{PH_00} de {PH_10} no ha bajado!  
  EN: {PH_10}’s {PH_00}\nwas not lowered!
- `0x1619195` `#adcb2e1f` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura oscura!»  
  ES: ¡{PH_13} irradia un aura oscura!  
  EN: {PH_13} is radiating\na dark aura!
- `0x16191B1` `#d9536c6e` línea de 233 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· irradia un aura feérica!»  
  ES: ¡{PH_13} irradia un aura feérica!  
  EN: {PH_13} is radiating\na fairy aura!
- `0x16191CE` `#d228f2a7` línea de 240 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 196 px): «¡· ha invertido las auras de»  
  ES: ¡{PH_13} ha invertido las auras de\ntodas las demás CAPTURAS!  
  EN: {PH_13} reversed all\nother Pokémon’s auras!
- `0x1619206` `#ab11cd60` línea de 217 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· se está adormilando!»  
  ES: ¡{PH_13} se está adormilando!  
  EN: {PH_13} is drowsing!
- `0x16193BB` `#66b888f7` línea de 236 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 184 px): «¡· se ha librado de la MOFA!»  
  ES: ¡{PH_13} se ha librado de la MOFA!  
  EN: {PH_13} shook off\nthe taunt!
- `0x1619635` `#19a7b390` línea de 238 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 192 px): «¡· sale del combate gracias»  
  ES: ¡{PH_13} sale del combate gracias\na {PH_16}!  
  EN: {PH_13} is switched\nout with the {PH_16}!
- `0x161967A` `#e6710483` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 143 px): «¡· ya no está sometido»  
  ES: ¡{PH_0F} ya no está sometido\na TORMENTO!  
  EN: {PH_0F} is\ntormented no more!
- `0x1619AFD` `#141157af` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 166 px): «¡El tipo de · ha cambiado»  
  ES: ¡El tipo de {PH_13} ha cambiado\na {PH_00}!  
  EN: {PH_13}’s type\nchanged to {PH_00}!
- `0x1619B73` `#ab1602a1` línea de 224 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 169 px): «¡· se ha vuelto más débil»  
  ES: ¡{PH_10} se ha vuelto más débil\nal fuego!  
  EN: {PH_10} became\nweaker to fire!
- `0x1619B98` `#4b787835` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 179 px): «¡· está a punto de recibir»  
  ES: ¡{PH_10} está a punto de recibir\nel ataque de su {PH_00}!  
  EN: {PH_10} is about\nto be attacked by its {PH_00}!
- `0x16152F3` `#98639cec` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 195 px): «¡· ha quedado atrapado en»  
  ES: ¡{PH_10} ha quedado atrapado en\nun CEPO!  
  EN: {PH_10} got trapped\nby a snap trap!
- `0x1619CAF` `#37db8208` línea de 230 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 174 px): «¡· ha empezado a calentar»  
  ES: ¡{PH_0F} ha empezado a calentar\nsu pico!  
  EN: {PH_0F} started\nheating up its beak!
- `0x16193FB` `#23e0a3d4` línea de 232 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· se rodea de su Z-Power!»  
  ES: ¡{PH_0F} se rodea de su Z-Power!  
  EN: {PH_0F} surrounds\nitself with its Z-Power!
- `0x1619417` `#80018e88` línea de 229 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 185 px): «¡· desata su movimiento Z»  
  ES: ¡{PH_0F} desata su movimiento Z\ncon toda su fuerza!  
  EN: {PH_0F} unleashes\nits full-force Z-Move!
- `0x161951D` `#4ad3d3cb` línea de 219 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡· ha restaurado sus PS»  
  ES: ¡{PH_13} ha restaurado sus PS\ngracias a su Z-Power!  
  EN: {PH_13} restored its\nHP using its Z-Power!
- `0x1619D19` `#b0270a5b` línea de 231 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 190 px): «¡· ha conseguido expulsar»  
  ES: ¡{PH_0F} ha conseguido expulsar\nel veneno!  
  EN: {PH_0F} managed to\nexpel the poison!
- `0x161A056` `#1b96a15f` línea de 234 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 198 px): «¡El efecto de RESERVA de ·»  
  ES: ¡El efecto de RESERVA de {PH_0F}\nse ha agotado!  
  EN: {PH_0F}’s stockpiled\neffect wore off!
- `0x16174DC` `#fc580c84` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 208 px): «¡· de · ha curado»  
  ES: ¡{PH_16} de {PH_13} ha curado\nsu congelación!  
  EN: {PH_13}’s {PH_16}\nhealed its frostbite!
- `0x161A284` `#a555023f` línea de 242 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 186 px): «¡· ha copiado los cambios de»  
  ES: ¡{PH_13} ha copiado los cambios de\nestadísticas de su rival!  
  EN: {PH_13} copied its\nopponent’s stat changes!
- `0x161A34F` `#11212821` línea de 213 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 204 px): «· espera el movimiento»  
  ES: {PH_0F} espera el movimiento\nde {PH_0E}…{PAUSE 10}  
  EN: {PH_0F} is waiting for\n{PH_0E}’s move…{PAUSE 10}
- `0x161A40D` `#7d19a0b2` línea de 244 px > 208 con el nombre real más ancho («Kangaskhan»; inglés 177 px): «¡· ha sufrido daño por el mar»  
  ES: ¡{PH_0F} ha sufrido daño por el mar\nde fuego!  
  EN: {PH_0F} was hurt\nby the sea of fire!
### easychat (1)
- `0x82DF54` `#1bcfda09` palabra del Easy Chat exclusiva del hack igual que el inglés: traducir o confirmar que se dice igual en castellano  
  ES: TATTLEDEX
### espacios (5)
- `0x163520D` `#78f3054b` doble espacio  
  ES: Ésta es la FICHA de ENTRENADOR\nde {DYN_00} {DYN_01}…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIEMPO J.:    {DYN_04}:{DYN_05}\p  
  EN: This is {DYN_00} {DYN_01}’s\nTRAINER CARD…\l{DYN_02}\pPOKéDEX: {DYN_03}\nTIME:    {DYN_04}:{DYN_05}\p
- `0x16231E0` `#95403b2c` doble espacio  
  ES: {KEY_0A}EVOS  {KEY_00}VER  {KEY_04}FORMAS  
  EN: {KEY_0A}EVOs  {KEY_00}CHECK  {KEY_04}FORMs
- `0x16235ED` `#dc58e35c` doble espacio  
  ES: {KEY_00}MODO FORMA  {KEY_04}EVOS  
  EN: {KEY_00}FORM MODE  {KEY_04}EVOs
- `0x15D83D8` `#1fcd3dc2` palabra repetida: «EE ee»  
  ES: ¡EE ee aa! (Vas a tener que ganar\nCOMBATES SALVAJES si quieres llegar\la algún sitio en este reino.\p¡Y si no puedes mover una roca,\ngolpea el bloque “!” para  
  EN: EE ee aa! (You’re gonna have to win WILD\nBATTLES if you wanna get anywhere in\lthis kingdom.\pOh and if you can’t move a boulder, hit\nthe ! block to reset it!
- `0x15F3523` `#7d95f7a5` espacio antes de signo  
  ES: ¡Dato curioso número 4!\pAlgunos sprites shiny tienen referencias\no detalles secretos.\p¿Oh, esperas que te diga cuáles son?\nEso le quita la gracia.\p¿No me c  
  EN: Fun Fact Number 4!\pSome shiny sprites have references or\nsecret details!\pOh, do you expect me to say what they\nare? That takes away the fun of it\pDon’t bel
### ficha_huevo_ancho (1)
- `0x161DF79` `#9778e58a` texto del Huevo en la ficha de 138 px y 2 líneas; la caja admite lo del inglés más ancho (135 px, sin saltos automáticos): se corta («va a| tardar», SoulGold 30-nov). Acortar o partir  
  ES: Parece que a este HUEVO le\nva a costar mucho abrirse.  
  EN: It looks like this EGG will\ntake a long time to hatch.
### flecha (21)
- `0x163891D` `#6f7eb44a` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: Éste es el archiconocido\nHALL de las CLASIFICACIONES.\pAquí es donde inmortalizamos a los\nENTRENADORES que dejan récords\linolvidables en el FRENTE de BATALLA  
  EN: This is the RANKING HALL.\pThis is where we recognize the immortal\nTRAINERS who left great records in\lBATTLE FRONTIER events.
- `0x2B5C62` `#756d9ebb` línea de 230 px > 216 (caja): «SaveBlock1 size: ·b/·b.» (el inglés tampoco cabe con el comodín estimado: seguramente es un número o nombre corto; mirar en pantalla)  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x1583D71` `#c45376aa` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x1583D71` `#c45376aa` palabra suelta en la última línea: «“{STR_VAR_1}”.»  
  ES: La CAJA “{STR_VAR_3}” del PC del\nPROF. FESOR estaba llena.\p{STR_VAR_2} fue enviado a la CAJA\n“{STR_VAR_1}”.  
  EN: BOX “{STR_VAR_3}” on\nE. GADD’S PC was full.\p{STR_VAR_2} was transferred to\nBOX “{STR_VAR_1}.”
- `0x16435F3` `#2601b46c` palabra suelta en la última línea: «POKéMON.»  
  ES: ¡Saludos a nuestros telespectadores!\nEs la hora de las NOTICIAS POKéMON.\pEl chico más famoso de CIUDAD\nPORTUAL, el gran CURRO,\lvuelve a estar en portada.\pA  
  EN: Greetings!\nIt’s time for POKéMON NEWS.\pSLATEPORT’s most popular kind of guy,\nthe ENERGY GURU, is in the news again!\pHe promises to, “Stupendously go for\nit
- `0x1FB762C` `#dd10111f` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¿Eh? ¿Me hablas a mí?\nSoy el PROGRAMADOR.\pMe pregunto cómo serán las\nTRAGAPERRAS por aquí…\pPor cierto, la traducción al castellano\nes obra de {STR_VAR_1}.
- `0x163B6F7` `#487526ee` palabra suelta en la última línea: «equilibrada.»  
  ES: ¿Quieres un consejo?\pDebes entrenar POKéMON\nde distintos tipos de manera\lequilibrada.\pNo es buena idea tener un único\nPOKéMON fuerte.\pSi su tipo le pone e  
  EN: Want a tip for battling?\pI’d say it’s raising different kinds\nof POKéMON in a balanced manner.\pIt’s no good to make just one\nPOKéMON strong.\pIf it has a ty
- `0x163BA94` `#28f184f5` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¿Sabes que puedes luchar contra un\namigo en el COLISEO?\pCuando consigues un récord, lo ponen\nen la pared para que lo vean todos.\pImagínate el papelón si pie  
  EN: Did you know that you can link battle\nat the COLOSSEUM here?\pThey put up your record on the wall\nfor everyone to see.\pIt’s embarrassing if you lose more\nof
- `0x163D608` `#c5a99a64` línea que acaba en «del» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\pCon este METEORITO, lo del \nMONTE CENIZO va a…  
  EN: Hehehe!\pWith this METEORITE, that thing in\nMT. CHIMNEY will…
- `0x1642887` `#ee4a5b2d` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Eh!\n¡Tu cara me suena!\p¡Si estás por aquí, seguro que\npretendes volver a fastidiarnos!\pMequetrefe, ¿de veras piensas\nque puedes vencer al EQUIPO AQUA?\p¡P
- `0x163DF89` `#4ad19ba2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Aquí ponemos a prueba la valentía\nde los ENTRENADORES!\p¡Te doy la bienvenida\na la PIRÁMIDE BATALLA!\pYo soy el guía de las\nEXPEDICIONES de COMBATES.  
  EN: Where the courage of TRAINERS\nis put to the test!\pWelcome to the BATTLE PYRAMID!\pI am your guide to\nthe Battle Quest.
- `0x163E354` `#4c4e24f2` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Eh, qué tal! Si quieres saber algo sobre\nel FRENTE de BATALLA, yo soy tu hombre.\pSe puede decir que soy\nel FOROFO del FRENTE.\pSólo para asegurarme,\ntú ent  
  EN: Howdy! When it comes to news about\nthe BATTLE FRONTIER, I’m no. 1.\pYou can think of me as\nthe FRONTIER MANIAC.\pJust checking, but you are a TRAINER,\nisn’t 
- `0x163E48A` `#53940c3f` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: ¡Je, je, je!\n¡Yo puedo decirte lo que piensan los\lPOKéMON sobre esto de los combates!\pPorfa, ¿me dejas ver tus POKéMON?  
  EN: Ehehe!\nI can tell what POKéMON are thinking!\pPlease!\nCan I see your POKéMON?
- `0x163E82A` `#dbbd5cf1` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Antes ha estado aquí alguien con un \nPOKéMON que no había visto nunca!\pPor lo menos nadie me habló de él\nen la ESCUELA de ENTRENADORES.\pYa me gustaría sabe  
  EN: There was someone here using a \nPOKéMON I’ve never seen before.\pI never learned about it at\nTRAINER’S SCHOOL at least.\pI wonder where you can catch POKéMON\
- `0x163EB30` `#e6c04716` línea que acaba en «las» (corte tras artículo/pronombre)  
  ES: ¡Soy el BUSCATESOROS MARINOS!\pSoy ese increíble tipo que bucea en las\nprofundidades oceánicas en busca de\lfabulosos tesoros sumergidos.  
  EN: I’m the DIVING TREASURE HUNTER!\pI’m the awesome dude who makes\ndeep-sea dives to gather treasures\lresting at the bottom.
- `0x163EBDB` `#7e59ad7d` línea que acaba en «os» (corte tras artículo/pronombre)  
  ES: Hay una copia de SUPER MARIO BROS. 3\nen la NES.\pAl lado hay otra copia de\nSUPER MARIO BROS. 3 con una nota.\p“¡Enhorabuena, CAMPEÓN C.A.P. LUIGI!\n¡Espero qu  
  EN: There’s a copy of SUPER MARIO BROS. 3\nin the NES.\pThere’s another copy of SUPER MARIO\nBROS. 3 next to it with a note attached.\p’Congratulations C.A.P. CHAMP
- `0x163FD65` `#cd25ff6a` línea que acaba en «mi» (corte tras artículo/pronombre)  
  ES: ¿Qué es esto?\n¿Qué he hecho?\p¡Anda, qué guay! Me he construido mi\npropio cuartel general aquí gracias a\lun movimiento POKéMON.\p¡Tengo una idea! Te daré est  
  EN: What’s that?\nWhat am I doing?\pI’m thinking about making my own room\nhere using a POKéMON move.\pI know! I’ll give you this TM.\nWill you use it to make your 
- `0x163FE75` `#4352997d` línea que acaba en «un» (corte tras artículo/pronombre)  
  ES: ¡Hola! Tú has participado en un\nCONCURSO POKéMON, ¿verdad?\lSe ve por los POKéMON que tienes.\pSoy reportero. Trabajo en una historia\nsobre los CONCURSOS POKé  
  EN: Oh, hello! You were in a POKéMON\nCONTEST, weren’t you?\lIt’s easy to tell from your POKéMON.\pI’m a reporter. I’m working on a story\non POKéMON CONTESTS.\pIf 
- `0x16413EE` `#6f3abfe4` línea que acaba en «me» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x1641720` `#0927baeb` línea que acaba en «lo» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
- `0x1641720` `#0927baeb` línea que acaba en «tu» (corte tras artículo/pronombre)  
  ES: … … … … … ¡Pip!\p\n¿Hola? ¡Menos mal, alguien lo\nha cogido!\pSoy un príncipe de SOLTITLÁN y llamo\npara guardar mi oro en un sitio\lseguro. ¿Puedo confiar en t  
  EN: … … … … … Beep!\p\nHello? Oh thank goodness, someone picked up!\pI’m a prince from TOSTARENA, calling about storing my gold somewhere safe! Can I trust you?\p\l
### frase_variantes (1)
- `0x1616F9D` `#f19b1256` «{PH_20} sent out\n{RIVAL}!» tiene 3 traducciones: «¡{PH_20} envió\na {RIVAL}!» ×3 (0x1616F9D, 0x1616FF2, 0x1616FE2); «¡{RIVAL} es la CAPTURA enviada \npor {PH_1C} {PH_1D}!» ×2 (0x1616F3F, 0x161B94C); «¡{PH_1C} {PH_1D} ha sacado\na {PH_00}!» ×1 (0x1616F86)  
  ES: ¡{PH_20} envió\na {RIVAL}!  
  EN: {PH_20} sent out\n{RIVAL}!
### genero_escena (5)
- `0x157CF98` `#14748fe0` «soy bastante bueno»: el inglés no dice el sexo de quien habla; decidirlo MIRANDO EL SPRITE en la escena y no en masculino por defecto (FFVI v0.83: la madre «enferma», «esta humana»)  
  ES: ¡Recuerda, tienes que ganar al menos\n15 MONEDAS MORADAS!\pSi no lo consigues o te arruinas,\nbueno, digamos que hay otro juego\len el que soy bastante bueno.  
  EN: Remember, you need to earn at least 15\nPURPLE COINS!\pIf you can’t do it or go broke, well,\nlet’s just say there’s another game I’m\lpretty good at.
- `0x15802AB` `#84d722d3` «estoy harto»: el inglés no dice el sexo de quien habla; decidirlo MIRANDO EL SPRITE en la escena y no en masculino por defecto (FFVI v0.83: la madre «enferma», «esta humana»)  
  ES: Eh, hermano… Soy LUIGI. Te escribo esta\ncarta para decirte que estoy harto\lde que salgas de aventuras sin mí.\l¡Así que me largo! ¡Ya no seguiré\latrapado en   
  EN: Hey bro… This is LUIGI. I’m writing this\nletter to let you know that I’m sick of\lyou going out on so many adventures\lwithout me! And so I’m leaving! No\llong
- `0x15372E0` `#76f7e44d` «un humano»: el inglés no dice el sexo de esa persona; decidirlo MIRANDO EL SPRITE en la escena y no en masculino por defecto (FFVI v0.83: la madre «enferma», «esta humana»)  
  ES: Me estás poniendo los pelos de punta…\p¿Dices que han despertado tanto\na GROUDON como a KYOGRE?\pSe cuenta que el PRISMA AZUL\ny el PRISMA ROJO sofocaron la ir  
  EN: Oh, my goodness…\pYou say that both GROUDON and KYOGRE\nhave been awakened?\pIt is said that the BLUE ORB and\nthe RED ORB quelled the rage of\lthe two POKéMON…
- `0x15D71B4` `#63d81df0` «estoy atrapado»: el inglés no dice el sexo de quien habla; decidirlo MIRANDO EL SPRITE en la escena y no en masculino por defecto (FFVI v0.83: la madre «enferma», «esta humana»)  
  ES: ¡Soy CAPITÁN TOAD! Y no preguntes cómo,\npero estoy atrapado aquí.\p¿Crees que podrías encontrar la forma\nde salvarme? ¡Te lo compensaré!  
  EN: I’m CAPTAIN TOAD! And don’t ask how, but\nI’m stuck here.\pDo you think you could find a way to\nsave me? I’ll make it worth your while!
- `0x15EF91B` `#94346dc2` «Estaba tan cegado»: el inglés no dice el sexo de quien habla; decidirlo MIRANDO EL SPRITE en la escena y no en masculino por defecto (FFVI v0.83: la madre «enferma», «esta humana»)  
  ES: Estaba tan cegado por la competición\nque no me di cuenta de que también\lpodía tener mi propio deseo.\p¡Gracias por recordarme que TENGO OCHO\nESTRELLAS DE POD  
  EN: I was so blinded by competition that I\ndidn’t realize I could have my own wish.\pThank you for reminding me that I HAVE\nEIGHT POWER STARS AND YOU DON’T!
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
### guion_ingles_operando (9)
- `0x88F085` `#c960e605` el operando de guion de 0x134B23 apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: ET KEY. Isn’t there a door with this\nkeyhole somewhere in 1F?
- `0x296DDB` `#99b3767c` el operando de guion de 0x345355 apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: This is a sample message.
- `0x349CE7` `#0fe6ee97` el operando de guion de 0x3494AB apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: {48}{49}\n{47}\n{46}\n{49}\nTomorrow, you better not be late, or\nyou’ll be doing two-space jumps as\lpunishment.
- `0x349CEC` `#cd47a421` el operando de guion de 0x34950E apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: {46}\n{49}\nTomorrow, you better not be late, or\nyou’ll be doing two-space jumps as\lpunishment.
- `0x350599` `#f704320d` el operando de guion de 0x34F4DA apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: PARAPLONK, you need to stop listening\nto the kids in NEW DONK…
- `0x300110` `#f6961017` el operando de guion de 0x6294FD apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: ’t be laughing at other\npeople’s misfortune!\pOh, poor {STR_VAR_1}.\nWhat a shame!\pBIG BRO: That’s true!\nSorry for laughing.
- `0x29974A` `#d6792e8c` el operando de guion de 0xA40654 apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: When you are ready,\ntake one more step of courage!
- `0x35432B` `#2af817a1` el operando de guion de 0x1054923 apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: HIs. You can still eat\lthem to heal status ailments.
- `0x375627` `#32c733f3` el operando de guion de 0x10839E1 apunta a un texto idéntico al inglés que parece inglés: sin traducir aunque ni el inventario ni el diccionario lo recojan (Monomyth v0.4, 1-dic) (guion SIN ENTRADA: copia vieja que el hack dejó, no sale en el juego)  
  ES: ARIOMON! What’s\lthat? You’re the CHAMPION! Incredible!\lBut I think I could beat you in a battle,\lwhat do you say?
### hijo_genero (4)
- `0x15F3824` `#22aeee7d` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Dato curioso número 6!\pMi CAPTURA favorita es HEAVE-HO\n(mi amado) y mi POKéMON favorito es\lGRAFAIAI (mi hijo).  
  EN: Fun Fact Number 6!\pMy favorite CAPTURE is HEAVE-HO (my\nbeloved) and my favorite POKéMON is\lGRAFAIAI (my child).
- `0x1528373` `#fbeacd6a` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: Mi hijo está participando\nen el CONCURSO.  
  EN: My child is in this CONTEST.
- `0x1541169` `#a9615d7b` «hija» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¡Venga, hija mía!\n¡Vete y gana unos combates por papá!\pEres igualita a tu madre,\n¡contigo no va a poder nadie!  
  EN: Go on, my baby sweetie!\nGo rack up some wins for Daddy!\pYou’re just like your mother,\nso you’ll be dominating!
- `0x15F10DF` `#008a22e6` «hijo» con género fijo y el inglés es neutro: si habla un familiar del rival o del jugador y el sexo depende del protagonista, usar comodín de género (invertido para el rival)  
  ES: ¿Reconoces a {STR_VAR_1}? Es el que ni tú\nni LUIGI escogisteis en el 1-1.\lBueno, su hijo, para ser exactos.\lAnda, cógelo, ¡que te ayude en tu viaje!\pAhora t  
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
### moneda_formato_mixto (8)
- `0x161495C` `#0753298f` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: ¡MARIO ha conseguido ¥{PH_00} por ganar!\p  
  EN: MARIO got ¥{PH_00}\nfor winning!\p
- `0x16149D2` `#f015b91e` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: MARIO ha pagado ¥{PH_00} en concepto\nde premio…\p… … … …\p¡MARIO se ha desmayado!{PAUSE_UNTIL_PRESS}  
  EN: MARIO paid ¥{PH_00} as the prize\nmoney…\p… … … …\pMARIO whited out!{PAUSE_UNTIL_PRESS}
- `0x1614A7E` `#57e306bf` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: CAPITÁN TOAD ha pagado ¥{PH_00} en concepto\nde premio…\p… … … … ¡CAPITÁN TOAD se ha desmayado!{PAUSE_UNTIL_PRESS}  
  EN: CAPTAIN TOAD paid ¥{PH_00} as the prize\nmoney…\p… … … …\nCAPTAIN TOAD whited out!{PAUSE_UNTIL_PRESS}
- `0x1614B09` `#482c5ca4` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: MARIO se ha asustado y ha perdido ¥{PH_00}…\p… … … …\p¡MARIO se ha desmayado!{PAUSE_UNTIL_PRESS}  
  EN: MARIO panicked and lost ¥{PH_00}…\p… … … …\pMARIO whited out!{PAUSE_UNTIL_PRESS}
- `0x161D170` `#fb1af4f5` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: Has entregado {STR_VAR_2}\ny recibido ¥{STR_VAR_1}.  
  EN: Turned over the {STR_VAR_2}\nand received ¥{STR_VAR_1}.
- `0x161E889` `#9fb9166a` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: SUPERFRUTO{CLEAR_TO 48}¥300  
  EN: SUPER NUT{CLEAR_TO 48}¥300
- `0x161E89B` `#bfa9cbf7` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: ULTRAFRUTO{CLEAR_TO 48}¥350  
  EN: ULTRA NUT{CLEAR_TO 48}¥350
- `0x16358EA` `#36d9c172` formato de moneda minoritario símbolo+cifra («¥4.000») (8 textos) frente a cifra+símbolo («4.000¥») (14 textos) en el mismo juego: decidir el formato oficial (el de la vanilla castellana de su base) y unificar (Monomyth v0.4, 1-dic: ¥4.000 ×50 y 4.000¥ ×13)  
  ES: FRUTO{CLEAR_TO 48}¥200  
  EN: NUT{CLEAR_TO 48}¥200
### multichoice_ancho_vs_ingles (28)
- `0x1620EE8` `#180b84c9` etiqueta de ventana de 37 px («Tiempo:») frente a 25 px en inglés («Time:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Tiempo:  
  EN: Time:
- `0x15FFF2C` `#0f35d643` etiqueta de ventana de 52 px («Potencia:») frente a 35 px en inglés («Power:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Potencia:   
  EN: Power: 
- `0x16009AC` `#180b84c9` etiqueta de ventana de 37 px («Tiempo:») frente a 25 px en inglés («Time:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Tiempo:  
  EN: Time:
- `0x162069F` `#18bcbcda` etiqueta de ventana de 42 px («NOMBRE:») frente a 30 px en inglés («NAME:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: NOMBRE:   
  EN: NAME: 
- `0x161EF5D` `#dd20ea25` etiqueta de ventana de 48 px («Estás en:») frente a 36 px en inglés («Now on:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Estás en:  
  EN: Now on:
- `0x1622248` `#0bebf28a` etiqueta de ventana de 123 px («Realizando intercambio:») frente a 79 px en inglés («People trading:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Realizando intercambio:  
  EN: People trading:
- `0x16213E8` `#9b82fdce` etiqueta de ventana de 100 px («BAYAS conseguidas:») frente a 82 px en inglés («BERRIES picked:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: BAYAS conseguidas:  
  EN: BERRIES picked:
- `0x1621543` `#fcb4e1ad` etiqueta de ventana de 86 px («Saltos seguidos:») frente a 75 px en inglés («Jumps in a row:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: Saltos seguidos:  
  EN: Jumps in a row:
- `0x1621565` `#c89511ce` etiqueta de ventana de 112 px («EXCELENTES seguidos:») frente a 105 px en inglés («EXCELLENTS in a row:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: EXCELENTES seguidos:  
  EN: EXCELLENTS in a row:
- `0x1623105` `#e40b2848` etiqueta de ventana de 54 px («CAPTURA%:») frente a 42 px en inglés («CATCH%:»): el código pinta valor detrás en una ventana del ancho del inglés y se corta por un lado (Unbound 1.28, jugador 1-dic: «Estás en: P1» en la ventana del ascensor). Acortarla al ancho del inglés o ensanchar la ventana  
  ES: CAPTURA%:   
  EN: CATCH%: 
- `0x244A69` `#79cc4a32` multichoice de 0x244A69 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x24647B` `#79cc4a32` multichoice de 0x24647B (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x24CF4C` `#79cc4a32` multichoice de 0x24CF4C (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x252B4E` `#635afc34` multichoice de 0x252B4E (lista 12): la etiqueta más ancha «CARRERA» mide 42 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: CARRERA  
  EN: MACH
- `0x25B753` `#666ac60a` multichoice de 0x25B753 (lista 54): la etiqueta más ancha «Izquierda» mide 51 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: Izquierda  
  EN: Right
- `0x25B770` `#666ac60a` multichoice de 0x25B770 (lista 54): la etiqueta más ancha «Izquierda» mide 51 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: Izquierda  
  EN: Right
- `0x25B78D` `#666ac60a` multichoice de 0x25B78D (lista 54): la etiqueta más ancha «Izquierda» mide 51 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: Izquierda  
  EN: Right
- `0x285E19` `#79cc4a32` multichoice de 0x285E19 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x286088` `#79cc4a32` multichoice de 0x286088 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x28D2C4` `#79cc4a32` multichoice de 0x28D2C4 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x293B95` `#79cc4a32` multichoice de 0x293B95 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x293D23` `#79cc4a32` multichoice de 0x293D23 (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x294F3A` `#574abf7d` multichoice de 0x294F3A (lista 83): la etiqueta más ancha «MOCHILA PIRÁM.» mide 78 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: MOCHILA PIRÁM.  
  EN: BATTLE BAG
- `0x29B87C` `#79cc4a32` multichoice de 0x29B87C (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x29BA3F` `#79cc4a32` multichoice de 0x29BA3F (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x29DDDD` `#79cc4a32` multichoice de 0x29DDDD (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x29E23B` `#79cc4a32` multichoice de 0x29E23B (lista 104): la etiqueta más ancha «DESCANSO» mide 48 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: DESCANSO  
  EN: RETIRE
- `0x2AA5D1` `#5bdb892b` multichoice de 0x2AA5D1 (lista 95): la etiqueta más ancha «TIPOS Y N.º DE {PK}{MN}» mide 91 px y la ventana acaba en la tesela 29, pegada al borde de la pantalla (en inglés, 27): puede pisar otra ventana o cortarse (Unbound 1.28, jugador 1-dic)  
  ES: TIPOS Y N.º DE {PK}{MN}  
  EN: {PK}{MN} TYPE & NO.
### nombre_en_ingles (4)
- `0x161BFD6` `#48920336` «MYSTERY GIFT» se queda en inglés; la tabla del juego dice «REGALO MIST.» [nombre_en_ingles:MYSTERY GIFT]  
  ES: MYSTERY GIFT no se puede usar mientras\nel Adaptador inalámbrico esté conectado.  
  EN: MYSTERY GIFT can’t be used while\nthe Wireless Adapter is attached.
- `0x15D94DD` `#4f5da63a` «CHAMPION» se queda en inglés; la tabla del juego dice «CAMPEÓN» [nombre_en_ingles:CHAMPION]  
  ES: ¡UF! Sigo sin estar a tu altura,\nMARIO. ¡Es de lo más frustrante!\lParece que nunca voy a poder plantarle\lcara al CHAMPION, pero supongo que\llas reglas son l  
  EN: UGH! I’m still no match for you, MARIO.\nWhich is really frustrating! It feels\llike I’m never gonna be able to stand up\lto the CHAMPION, but I suppose rules\l
- `0x16413EE` `#6f3abfe4` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\nHa llamado a NEW DONK COMPUTING\lSOLUTIONS. Deje su mensaje.\p\l{FONT 00}Venga, tío, tú puedes.\p\l{FONT 01}¿Eres un Kong? ¡Porque me\ntienes  
  EN: … … … … … Beep!\p\nYou have reached NEW DONK COMPUTING SOLUTIONS, please leave a message.\p\l{FONT 00}Ok bro you got this.\p\l{FONT 01}Are you a Kong? Because I
- `0x16415EA` `#8db7e760` «NEW DONK» se queda en inglés; la tabla del juego dice «NUEVA DONK» [nombre_en_ingles:NEW DONK]  
  ES: … … … … … ¡Pip!\p\n¿H-hola? ¿Son las oficinas de\nNEW DONK THERAPY?\p¿No?\n¿Eres MARIO?\p\lTío… ¿Por qué contestas llamadas\nde un edificio de oficinas?\pPues s  
  EN: … … … … … Beep!\p\nH-Hello? Is this the\nNEW DONK THERAPY offices?\pNo?\nThis is MARIO?!\p\lBro… Why are you answering calls for\nan office building?\pWell, if 
### palabra_partida_guion (21)
- `0x160ABB5` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160AC50` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160ACAC` `#43d97524` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece algo los\nataques tipo AGUA.  
  EN: A hold item that\nslightly boosts\nWater-type moves.
- `0x160ACE1` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160AFCD` `#29da99dc` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo NORMAL.  
  EN: A hold item that\nraises the power of\nNormal-type moves.
- `0x160B002` `#c6949c38` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FUEGO.  
  EN: A hold item that\nraises the power of\nFire-type moves.
- `0x160B036` `#3c2a4bb3` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo AGUA.  
  EN: A hold item that\nraises the power of\nWater-type moves.
- `0x160B0A0` `#d310ce1b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo PLANTA.  
  EN: A hold item that\nraises the power of\nGrass-type moves.
- `0x160B0D5` `#9fad4bb5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo HIELO.  
  EN: A hold item that\nraises the power of\nIce-type moves.
- `0x160B13D` `#3d347908` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo VENENO.  
  EN: A hold item that\nraises the power of\nPoison-type moves.
- `0x160B172` `#9e96564b` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo TIERRA.  
  EN: A hold item that\nraises the power of\nGround-type moves.
- `0x160B1A7` `#e9ca5ce5` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo VOLADOR.  
  EN: A hold item that\nraises the power of\nFlying-type moves.
- `0x160B214` `#084da909` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo BICHO.  
  EN: A hold item that\nraises the power of\nBug-type moves.
- `0x160B248` `#fcd1c139` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarla, forta-\nlece los ataques\nde tipo ROCA.  
  EN: A hold item that\nraises the power of\nRock-type moves.
- `0x160B27B` `#2839a196` palabra partida con guion «forta-/lece»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, forta-\nlece los ataques\nde tipo FANTASMA.  
  EN: A hold item that\nraises the power of\nGhost-type moves.
- `0x160B6EA` `#5801c766` palabra partida con guion «ba-/ja»: llevarla entera a la línea siguiente  
  ES: Al llevarlo, lanza\nun destello que ba-\nja la PRECISIÓN.  
  EN: A hold item that\ncasts a glare to\nreduce accuracy.
- `0x160B722` `#367fc27c` palabra partida con guion «restau-/ra»: llevarla entera a la línea siguiente  
  ES: Al llevarla, restau-\nra características\ndebilitadas.  
  EN: A hold item that\nrestores any\nlowered stat.
- `0x160D0F3` `#72291967` palabra partida con guion «gra-/nizo»: llevarla entera a la línea siguiente  
  ES: Tormenta de gra-\nnizo dañina salvo\npara el tipo HIELO.  
  EN: Creates a hailstorm\nthat damages all\ntypes except Ice.
- `0x160D45C` `#7040048e` palabra partida con guion «eléc-/trico»: llevarla entera a la línea siguiente  
  ES: Duro ataque eléc-\ntrico que puede\nparalizar al rival.  
  EN: A powerful electric\nattack that may\ncause paralysis.
- `0x160D768` `#3dd32096` palabra partida con guion «tremen-/damente»: llevarla entera a la línea siguiente  
  ES: Ataque tremen-\ndamente rápido\ne ineludible.  
  EN: An extremely fast\nattack that can’t\nbe avoided.
- `0x1629C7B` `#15fcbc2b` palabra partida con guion «paraliza-/dos»: llevarla entera a la línea siguiente  
  ES: Afecta a rivales paraliza-\ndos, pero también los cura.  
  EN: Powerful against paralyzed\nfoes, but also heals them.
### pegados (3)
- `0x2B5C62` `#756d9ebb` palabras pegadas (¿marca de género o prefijo del motor?): «SaveBlock»  
  ES: SaveBlock1 size: {STR_VAR_1}b/{STR_VAR_2}b.\nFree space: {STR_VAR_3}b.
- `0x88CF42` `#0d5514b4` palabras pegadas (¿marca de género o prefijo del motor?): «WarioWare»  
  ES: WarioWare Inc.
- `0x15F27A3` `#5bb830ba` palabras pegadas (¿marca de género o prefijo del motor?): «CannonsCreative»  
  ES: Me llamo Lux Thornton, más conocido\nen internet como CannonsCreative\lo Cannons.\pTú lo llamas doxeo completo, yo lo llamo\nbranding. No es lo mismo.\pHe traba  
  EN: My name is Lux Thornton, better known\nonline as CannonsCreative or Cannons.\pYou call it a full dox, I call it branding.\nWe are not the same.\pI’ve been worki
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
- `0x161C91C` `#00f3a581` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has tirado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Threw away {STR_VAR_2}\n{STR_VAR_1}(s).
- `0x161C931` `#2f59a613` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Seguro que quieres\ntirar {STR_VAR_2}\n{STR_VAR_1}(s)?  
  EN: Is it okay to\nthrow away {STR_VAR_2}\n{STR_VAR_1}(s)?
- `0x161C83C` `#97f3bc14` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: ¿Cuántas unidades de\n{STR_VAR_1}(s) quieres dejar?  
  EN: Deposit how many\n{STR_VAR_1}(s)?
- `0x161C866` `#caae56d6` «{STR_VAR_1}(s)» copiado del inglés: con «Poción» sale «Poción(s)»; reescribir sin plural pegado («{STR_VAR_n} ×{STR_VAR_m}», «unidades de…»)  
  ES: Has depositado {STR_VAR_2}\n{STR_VAR_1}(s).  
  EN: Deposited {STR_VAR_2}\n{STR_VAR_1}(s).
### poke_sin_tilde (2)
- `0x157EE63` `#a9fd40b7` «POKEY» sin tilde: va «Poké…»  
  ES: ¡Debí imaginarlo, había un POKEY\nescondido ahí dentro!\pEn fin, gracias de todos modos\npor encargarte de él. Ahora mi arbusto\lpor fin se podrá podar como es   
  EN: I should have known a POKEY was hiding\nin there!\pWell, thanks anyway for taking care of\nit. Now my bush can be trimmed properly.
- `0x157EF07` `#6f4c5ccb` «POKEY» sin tilde: va «Poké…»  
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
### serie_incoherente (1)
- `0x160CD0A` `#f369635c` misma frase inglesa que otros 4 textos de la serie, que empiezan «objeto…»: usar la misma frase cambiando solo la estadística (SoulGold, Carburantes Máx, 30-nov)  
  ES: Al llevarla, subirá\nla VELOCIDAD en un\nmomento de apuro.  
  EN: A hold item that\nraises Speed in\na pinch.
### tabla_ancho (8)
- `0x15FE1F8` `#4149481f` 39 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Volador  
  EN: Flying
- `0x15FE219` `#80e9a56c` 48 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Fantasma  
  EN: Ghost
- `0x15FE255` `#a572b0af` 49 px y el inglés más ancho de su tabla mide 36 (tabla 0x3D9600): medir en pantalla  
  ES: Siniestro  
  EN: Dark
- `0x15FE1BE` `#9c8fd814` 158 px y el inglés más ancho de su tabla mide 150 (tabla 0x42AD14): medir en pantalla  
  ES: Fotodestrucción Apocalíptica  
  EN: Light That Burns The Sky
- `0x1602D62` `#ef086387` 247 px y el inglés más ancho de su tabla mide 231 (tabla 0x7EA918): medir en pantalla  
  ES: Tortuga que cabalga sobre una nube. Lanza\nhuevos de Pinchón para atacar; al eclosionar se\nconvierten en Pinchones. En gran número,\nabruman rápido a sus enemi  
  EN: A turtle riding a cloud. It throws\nSpiny Eggs to attack, which eventually\nhatch and turn into Spinies; in large\nnumbers, they quickly overwhelm foes.
- `0x161F47D` `#bedc9e15` 212 px y el inglés más ancho de su tabla mide 207 (tabla 0x7EFC94): medir en pantalla  
  ES: Guarda CAPTURAS del equipo en las CAJAS.  
  EN: Store CAPTURES in your party in BOXES.
- `0x161EE30` `#134689a2` 102 px y el inglés más ancho de su tabla mide 96 (tabla 0x81996C): medir en pantalla  
  ES: FOSO: EXPLORADORES  
  EN: PIT: EXPLORERS
- `0x161066C` `#adb741a7` 99 px y el inglés más ancho de su tabla mide 93 (tabla 0x81A930): medir en pantalla  
  ES: ACADEMIA DIAMANTE  
  EN: DIAMOND ACADEMY
### tabla_ingles_suelta (1)
- `0x7D889B` `#3c205858` entrada de la tabla 0x7EA0F0 (puntero 0x7EA8F4, junto a la tabla) sin inventariar (pegada a datos, sin FF delante) y en inglés: traducirla en su sitio si cabe o reapuntar ese puntero  
  ES: \nWhy is it looking at me like that?
### tabla_registro_sin_caja (5)
- `0x160F346` `#fda7ecbd` tabla de registros (paso 28, 68 nombres, 0x8187F0) sin caja medida: 3 nombres pasan del inglés más ancho (203 px), p. ej. «Se dice que la baya ha crecido llena de bultos» 236, «Una baya peculiar con una mezcla de sabores.» 232, «Crece más despacio que la Zreza y otras.» 209. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x8187F0": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Se dice que la baya ha crecido llena de bultos  
  EN: The Berry is said to have grown lumpy
- `0x160F1A5` `#827f5d9a` tabla de registros (paso 28, 68 nombres, 0x8187F4) sin caja medida: 5 nombres pasan del inglés más ancho (199 px), p. ej. «Cuanto más pequeña es la baya, más sabrosa.» 228, «La baya grande tiene un sabor equilibrado.» 220, «cambia; con cuidado, puede dar dos bayas.» 214. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x8187F4": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Cuanto más pequeña es la baya, más sabrosa.  
  EN: The smaller the Berry, the tastier.
- `0x161F8FE` `#cedae78e` tabla de registros (paso 24, 21 nombres, 0x82D2A4) sin caja medida: 4 nombres pasan del inglés más ancho (161 px), p. ej. «Busca palabras que describan tus» 174, «Busca palabras que describan tus» 174, «Busca palabras que describan tus» 174. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0x82D2A4": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: Busca palabras que describan tus  
  EN: Find words that describe your
- `0x1624F85` `#8a4f729d` tabla de registros (paso 8, 21 nombres, 0xE985B8) sin caja medida: 7 nombres pasan del inglés más ancho (129 px), p. ej. «ESCUELA DE COMBATE VILLA TOAD» 162, «ESCUELA DE COMBATE VILLA TOAD» 162, «ESCUELA DE COMBATE VILLA TOAD» 162. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0xE985B8": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: ESCUELA DE COMBATE VILLA TOAD  
  EN: TOAD TOWN BATTLE SCHOOL
- `0x16255C8` `#adb741a7` tabla de registros (paso 48, 20 nombres, 0xE98680) sin caja medida: 5 nombres pasan del inglés más ancho (87 px), p. ej. «ACADEMIA DIAMANTE» 99, «ACADEMIA DIAMANTE» 99, «CASTILLO de PEACH» 96. Medir la ventana más estrecha que los pinta (aviso emergente, lista, ficha) y declararla en cajas_tabla {"0xE98680": [px, 1, "0xGLIFOS"]} (SoulGold, trofeos 25-nov)  
  ES: ACADEMIA DIAMANTE  
  EN: DIAMOND ACADEMY
### termino_juego_incoherente (19)
- `0x151890D` `#4509ed5f` el inglés dice «GYM Badges» y el juego lo traduce «MEDALLAS de GIMNASIO» en los demás textos; aquí no sale  
  ES: PAPÁ: ¿Y eso? ¿No vas a ir al GIMNASIO\nPOKéMON de CIUDAD FÉRRICA?\pDesafiar a un ENTRENADOR novato no\ntiene ninguna emoción.\p{PLAYER}, si quieres desafiarme,  
  EN: DAD: Hm? Aren’t you going to the\nPOKéMON GYM in RUSTBORO CITY?\pThere’s no challenge for me to\nbattle a greenhorn TRAINER.\p{PLAYER}, I want you to challenge 
- `0x153F1CB` `#ed8c5c4e` el inglés dice «Battle Points» y el juego lo traduce «PUNTOS de BATALLA» en los demás textos; aquí no sale  
  ES: Las SALAS BATALLA de COMBATE\nDOBLE de la TORRE BATALLA son\linstalaciones para combates dobles con\lcuatro CAPTURAS.\pHay muchas SALAS BATALLA de COMBATE\nDOBL  
  EN: The BATTLE TOWER’s DOUBLE BATTLE\nROOMS are facilities for conducting\lDOUBLE BATTLES with four CAPTURES.\pThere are many DOUBLE BATTLE ROOMS\nin the BATTLE TOW
- `0x153F4AC` `#a93ed3b7` el inglés dice «Battle Points» y el juego lo traduce «PUNTOS de BATALLA» en los demás textos; aquí no sale  
  ES: Las SALAS BATALLA de COMBATE MÚLTIPLE\nde la TORRE BATALLA son instalaciones\lpara combates múltiples.\pPara los COMBATES MÚLTIPLES debes\nformar pareja con un   
  EN: The BATTLE TOWER’s MULTI BATTLE\nROOMS are facilities for conducting\lMULTI BATTLES.\pFor MULTI BATTLES, you must partner\nwith a TRAINER in the TOWER and enter
- `0x153F8BA` `#76a21dc9` el inglés dice «Battle Points» y el juego lo traduce «PUNTOS de BATALLA» en los demás textos; aquí no sale  
  ES: Las SALAS BATALLA de COMBATE MÚLTIPLE\nde la TORRE BATALLA son instalaciones\lpara combates múltiples con un amigo.\pTú y tu amigo debéis conectaros mediante\nA  
  EN: The BATTLE TOWER’s MULTI BATTLE\nROOMS are facilities for conducting\lMULTI BATTLES with a friend.\pYou must link with your friend using\nWireless Adapters or a
- `0x154BC88` `#22959c4a` el inglés dice «Power Points» y el juego lo traduce «PUNTOS de PODER» en los demás textos; aquí no sale  
  ES: Siento la tremenda presión de una ira\nno correspondida…\pEs una maldición…\p…Y veo a tu CAPTURA sin PP y sin más\nremedio que usar COMBATE…  
  EN: I sense the tremendous pressure of\nunrequited anger…\pIt is a curse…\p…And, I see your CAPTURE drained of\nPower Points and having no recourse\lbut to use STRU
- `0x156EF6D` `#2dd69cae` el inglés dice «Tostarena Tower» y el juego lo traduce «TORRE de SOLTITLÁN» en los demás textos; aquí no sale  
  ES: TORRE SOLTITLÁN - ¡Parada de descanso\npara viajeros!  
  EN: TOSTARENA TOWER - Rest stop for\ntravelers!
- `0x1605FD9` `#39aa26ba` el inglés dice «Gadd Science» y el juego lo traduce «GADD SCIENCE» en los demás textos; aquí no sale  
  ES: GORRA estándar de\nInventos Fesor, S.L.\npara reclutar.  
  EN: Standard issue\nGadd Science\nrecruitment CAP.
- `0x1612973` `#65b76d63` el inglés dice «Comet Observatory» y el juego lo traduce «PLANETARIUM DEL COMETA» en los demás textos; aquí no sale  
  ES: PLANETARIO COMETA  
  EN: COMET OBSERVATORY
- `0x1613195` `#4256da2c` el inglés dice «Tostarena Tower» y el juego lo traduce «TORRE de SOLTITLÁN» en los demás textos; aquí no sale  
  ES: TORRE SOLTITLÁN  
  EN: TOSTARENA TOWER
- `0x16257D7` `#4256da2c` el inglés dice «Tostarena Tower» y el juego lo traduce «TORRE de SOLTITLÁN» en los demás textos; aquí no sale  
  ES: TORRE SOLTITLÁN  
  EN: TOSTARENA TOWER
- `0x1625ED7` `#65b76d63` el inglés dice «Comet Observatory» y el juego lo traduce «PLANETARIUM DEL COMETA» en los demás textos; aquí no sale  
  ES: PLANETARIO COMETA  
  EN: COMET OBSERVATORY
- `0x1624FCB` `#4256da2c` el inglés dice «Tostarena Tower» y el juego lo traduce «TORRE de SOLTITLÁN» en los demás textos; aquí no sale  
  ES: TORRE SOLTITLÁN  
  EN: TOSTARENA TOWER
- `0x16250C7` `#65b76d63` el inglés dice «Comet Observatory» y el juego lo traduce «PLANETARIUM DEL COMETA» en los demás textos; aquí no sale  
  ES: PLANETARIO COMETA  
  EN: COMET OBSERVATORY
- `0x1634123` `#bb261c42` el inglés dice «Battle Points» y el juego lo traduce «PUNTOS de BATALLA» en los demás textos; aquí no sale  
  ES: Máx. Battle Points  
  EN: Max Battle Points
- `0x153EEEE` `#704c1f24` el inglés dice «Battle Points» y el juego lo traduce «PUNTOS de BATALLA» en los demás textos; aquí no sale  
  ES: Las SALAS BATALLA de COMBATE\nINDIVIDUAL de la TORRE BATALLA\lson instalaciones para combates\lindividuales con tres CAPTURAS.\pHay muchas SALAS BATALLA de COMB  
  EN: The BATTLE TOWER’s SINGLE BATTLE\nROOMS are facilities for conducting\lSINGLE BATTLES with three CAPTURES.\pThere are many SINGLE BATTLE ROOMS\nin the BATTLE TO
- `0x1574BC6` `#c3bc0b04` el inglés dice «Diamond Suburbs» y el juego lo traduce «DIAMOND SUBURBS» en los demás textos; aquí no sale  
  ES: Me encanta CIUDAD DIAMANTE,\npero no puedo decir lo mismo de\llas AFUERAS DIAMANTE.\pLas ciudades son motores de\ncreatividad y de creación de riqueza,\ly los s  
  EN: I love DIAMOND CITY but I don’t think I\ncan say the same about DIAMOND\lSUBURBS.\pCities are engines of creativity and\nwealth creation, and low-density\lsubur
- `0x158009F` `#03865b66` el inglés dice «Waffle Kingdom» y el juego lo traduce «WAFFLE KINGDOM» en los demás textos; aquí no sale  
  ES: Bueno, MARIO se ha vuelto a ir y me deja\naquí solo mientras emprende otra de\lsus aventuras. Quizá yo debería tener\luna aventura propia por una vez…\lHace poc  
  EN: Well, MARIO has up and left again,\nleaving me here all alone while he goes\lon another adventure of his. Maybe I\lshould go on my own adventure for\lonce… I di
- `0x15E6AFE` `#a57c7711` el inglés dice «Lady Pauline» y el juego lo traduce «SEÑORA PAULINE» en los demás textos; aquí no sale  
  ES: ¿Eh? ¿Por qué estoy aquí? ¡Porque LADY\nPAULINE es todo lo que aspiro a ser!\pBueno, al menos la mitad de lo que aspiro\na ser. ¡Su forma de cantar es increíble  
  EN: Hm? Why am I here? Because LADY\nPAULINE is everything I aspire to be!\pWell, half of what I aspire to be, at\nleast. Her singing is amazing!\pI’m here to study
- `0x15EC675` `#840dd198` el inglés dice «Bullet Bill» y el juego lo traduce «BILL BALA» en los demás textos; aquí no sale  
  ES: Ni hablar, no voy a pelear contigo.\nMientras el SEÑOR BOWSER nos siga\lponiendo justo delante\lde los CAÑONES BILL.  
  EN: Nah, I’m not gonna fight you. Not as\nlong as LORD BOWSER keeps stationing\lus directly in front of BULLET BILL\lblasters.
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
| editorial | 32 |
| funcional | 227 |
| visual | 21 |

Procedencia y cobertura: `barrido_procedencia.json`; detalle: `barrido_clasificado.json`.
