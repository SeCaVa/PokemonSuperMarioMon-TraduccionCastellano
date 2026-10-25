# Lote 034: notas de traducción

Resultado del comprobador: 125 textos, 0 ERROR, 5 AVISO (explicados abajo).
Sin campo `sugerencia` en este lote. `id`, `clase`, `en` y el orden no se han tocado.
Comprobado por script: los códigos `{...}`, los `\n`, `\p` y `\l` de cada entrada coinciden con el inglés.

Entradas con `"fija": true`: `0x118C900`, `0x118C901`, `0x118C902`, `0x118C903` y `0x1382CD0`. No son lenguaje (espacios y símbolos sueltos), así que quedan idénticas al inglés. Sin la marca, el reparto automático de clase `dialogo` quitaba los espacios iniciales y, en `0x1382CD0`, el `\l` y el `\n` final.

## Términos dejados en inglés (no están en ningún archivo)

- NUZLOCKE (menús y textos; modo de desafío de la comunidad, mismo criterio que lotes anteriores).
- RANDOMIZER (nombre de la función del hack; sin término oficial en glosario).
- LUIGIMON (nombre de la versión de Luigi del hack, como SUPER MARIOMON en el glosario).
- BST (total de estadísticas base; sigla no incluida en la guía).
- WARIO, GONNA y Won: palabras sueltas en mayúsculas o mixtas. WARIO y GONNA aparecen como palabras de contraseña en el lote 005, que las dejó en inglés; aquí se mantiene el mismo criterio. Ver dudosos.
- ON (en las opciones de interruptor; mismo criterio que lote_010, «ON/OFF» sin cambios). NO sí va en castellano.
- DUMMY, LIST-END, SE-PC-ON, SE-A, SE-I, SE-U, SE-E, SE-O, SE-N: identificadores internos (tabla de sonidos y marcadores), idénticos al inglés.
- Texto no lingüístico, idéntico al inglés: `DÍ`, `t{MN}á`, `Ó z`, `E\nE`, `Œ Á  í{ZWS}`, `♂ É Ó`, `v w x y z ▶ \l \p {NAME_END}{PH_00}\n`, y las cuatro cadenas de espacios con `:EA`.

## Decisiones dudosas (para revisar)

- CEMETERY → CEMENTERIO: opción de Nuzlocke; sentido supuesto, sin término oficial.
- DEFAULT → ESTÁNDAR y RANDOM → ALEATORIO: parecen opciones de inicial («Solo válido con inicial aleatorio»). Sin confirmar en el juego.
- Found → Encontradas: orden o filtro del TATTLEDEX; género supuesto por CAPTURAS.
- Start for more details. → Pulsa START para más detalles.: se supone que START es el botón del juego. Sin confirmar.
- Battle! → ¡Combate!: fragmento suelto, sin contexto. Si pertenece a la palabra de contraseña, dejarlo en inglés como WARIO y GONNA.
- Won: dejado en inglés por el mismo motivo (posible palabra de contraseña). Si es un estado («Ganada»), cambiar.
- GONNA y WARIO: como en lote_005 (contraseña, en inglés).
- BATTLE SPEED → VEL. COMBATE: abreviatura nueva; el ancho del rótulo lo obligó. Revisar en el menú del juego.
- NEXT / NEXT PAGE / PREVIOUS PAGE → SIGUIENTE / PÁG. SIGUIENTE / PÁG. ANTERIOR: abreviado por ancho del rótulo.
- CUSTOM → PERSONAL: rótulo corto; no está en los archivos.
- MAX → MÁX.: abreviatura del estilo de los objetos oficiales (MÁX. POCIÓN).
- Pestañas del libro de misiones: All Missions → Todas, Inactive Missions → Inactivas, Active Missions → Activas, Reward Available → Con premio, Completed Missions → Completadas (acortadas para caber). Active → Activa (fem., por MISIÓN). Reward → Premio. Done → Hecha (fem., por MISIÓN).
- Fainted → debilitada/debilitadas, released → liberadas, nickname → apodo, legendary → legendarias, evo stage → etapa evolutiva, base stat → estadística base: términos comunes que no están en glosario ni en oficial.
- shiny → variocolor (glosario, «SHINY» → «Pokémon variocolor»): en plural «CAPTURAS variocolor».
- SAVE → PARTIDA («borra la PARTIDA»; no hay término en los archivos). Autosave → «Guardado automático» / «Guarda automáticamente».
- Effort values → EV y lvl → Nv (siglas de la guía, decisión de lotes anteriores).
- PARTY → equipo (decisión común de lote_011). Party slot → «puesto en el equipo».
- Maximum level is based on the next gym's… → «Nivel máximo según el nivel más alto de CAPTURAS del próximo GIMNASIO» (GYM → GIMNASIO, según vanilla).
- Enemy trainer levels are their default. → «Niveles de ENTRENADORES: por defecto.» Resumido por ancho; el sentido queda aproximado.
- ON / NO (en las opciones de interruptor): ON sin cambios; NO = NO.
- Erratas del inglés corregidas: «recieve» → recibir; «seperatly» → por separado; «are send to» → se envían.
- «Show the CAPTURE battle animations» → «animaciones de combate de CAPTURAS» (en singular en el inglés; se pasa a plural por el sentido general).
- «NOT DEFINED!!!» (texto de depuración) → «¡NO DEFINIDO!!!».
- «The players CAPTURES…» → «Las CAPTURAS del jugador…» (sin marca de género para el jugador).
- Frase «Choose whether holding {KEY_00}/{KEY_01} & {KEY_07} DOWN…»: los códigos de botón se conservan tal cual; «ABAJO» en mayúsculas como el original.

## AVISO del comprobador (no corregidos)

- 0x118C900, 0x118C901, 0x118C902, 0x118C903: «espacio antes de signo» en `:EA`. Las cadenas son idénticas al inglés (espacios del original, no son lenguaje). Se dejan así.
- 0x13337C4: «doble espacio» en `Œ Á  í{ZWS}`. Idéntica al inglés (no es lenguaje). Se deja así.
