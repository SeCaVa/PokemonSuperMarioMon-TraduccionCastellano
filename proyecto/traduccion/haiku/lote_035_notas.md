# Lote 035: notas

129 textos (menús de depuración: `tabla` y `suelto`). Comprobación final: 0 ERROR, 6 AVISO, todos explicados abajo.
Códigos `{...}` y saltos `\n` idénticos al inglés en todos los textos.

## AVISO del barrido (no son errores de traducción)

- 0x140F00A, 0x140F150, 0x140F559, 0x140F5A7, 0x140F5C7: «palabra repetida XX XX». Es la estructura de códigos `{STR_VAR_n}{CLEAR_TO 5A}` seguidos; el inglés tiene la misma. Se mantiene.
- 0x140F05D: «SaveBlock» pegado. Término técnico que se queda en inglés (ver abajo).

## Términos técnicos dejados en inglés

- Scripts, Flag, Flag:, Var, Var:, Warp:, MapSec:, SaveBlock, ROM: técnicos (guía). «Flags» se mantiene dentro de «Flags Pokédex» y «Flags VUELO».
- RANDOMIZER: `glosario.json` lo tiene con `"es": null`. Se queda en inglés.
- NatDex, PokéNav, Nuzlocke, Pokédex: no hay forma oficial en los archivos (Pokédex se deja como el inglés del menú; en el hack el nombre de juego es TATTLEDEX, pero este menú dice Pokédex).
- Daycare (Huevo Daycare) y Battle Points (Máx. Battle Points): sin entrada en ningún glosario. Dudosos: en la versión española podrían ser GUARDERÍA y PUNTOS BATALLA. No los invento.

## Términos tomados de los archivos

- Running Shoes → DEPORTIVAS; Fly → VUELO; Frontier Pass → PASE del FRENTE; All badges → MEDALLAS (glosario).
- Baton Pass → RELEVO; Unaware → Ignorante; Stall → Rezagado (glosario).
- Shiny → Variocolor (glosario: «Pokémon variocolor»).
- Captain Toad → CAPITÁN TOAD (`terminos_mario.md`, en mayúsculas).
- Decisiones comunes de la guía: COINS → MONEDAS; Egg → HUEVO; Berries → BAYAS; TM/HM → MT/MO.
- Sp. Attack / Sp. Defense → ATAQUE ESP. / DEFENSA ESP. (misma decisión que en el lote 022).

## Dudosos

1. «Pkm (l,s,n,a,IV,mov)…» → «Capt. (Nv,e,n,h,IV,m)…». Abreviatura de la lista de campos (e = especie, n = naturaleza, h = habilidad, m = movimientos). Se acorta para que quepa antes de la flecha (110 px).
2. «Level Scaling OFF» → «Escalado OFF». Recortado para que la fila no sea mucho más ancha que el inglés.
3. «TrainerSee OFF» → «Visión ENT. OFF». Sin término oficial.
4. «BagUse OFF» → «Usar objetos OFF»; «Catching OFF» → «Capturar OFF»; «Jumping OFF» → «Saltos OFF».
5. «CHEAT Start» → «Iniciar TRAMPA». CHEAT no tiene entrada en los archivos.
6. «New Trainer Id» → «Nuevo ID EO» (EO = entrenador original, según la guía). «Trainer name» → «Nombre ENTRENADOR».
7. «Wall Clock» → «reloj» (sin término oficial): «Ver reloj», «Fijar reloj».
8. «Warp to map warp…» → «Teletransporte…». Ambiguo: no sé si el menú abre una lista de warps del mapa.
9. «Poison all mons» → «Envenenar CAPTURAS» (mons = CAPTURAS, en el hack).
10. Flags de IA (AI flags de la lista del motor, sin término oficial en los archivos; traducción libre): «Check bad move» → «Revisar mov. malo»; «Try to faint» → «Intentar KO»; «Check viability» → «Ver viabilidad»; «Setup first turn» → «Preparar turno 1»; «Risky» → «Audaz»; «Prefer strongest move» → «Prefiere mov. fuerte»; «Hp aware» → «Atento PS»; «Will suicide» → «Se sacrifica»; «Help partner» → «Ayuda aliado»; «Prefer status moves» → «Prefiere mov. estado»; «Screener» → «Pantallas»; «Smart switching» → «Cambio listo»; «Ace pokemon» → «Captura clave»; «Omniscient» → «Omnisciente».
11. Mov. 0 a Mov. 3 (de «Move 0…3»). Id objeto, Id sonido, Id música, Id natur., Nº hab. (AbilityNum): abreviaturas de etiquetas de depuración.
12. Terrenos: Pond → Charca, Underwater → Bajo agua, Long grass → Hierba alta (sin entrada en archivos).

## Anchura

- Filas con flecha `{CLEAR_TO 6E}`: todas por debajo de 110 px (la más ancha, 107 px, la del punto 1).
- Filas sin flecha: como máximo 135 px («Usar objetos OFF»). El inglés más ancho mide 127 px.
- Medidas hechas con la fuente de la ROM (`anchos.py`); no hay límite oficial de menú en los archivos, así que son aproximadas.
