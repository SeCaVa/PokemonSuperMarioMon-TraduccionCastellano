# Lote 020: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO (`comprobar_lote.py 20`).

## Términos dejados en inglés (no están en glosario.json, oficial.json ni terminos_vanilla.json)
- Objetos de tipo («X Power»): Bug, Steel, Ground, Rock, Grass, Dark, Fighting, Electric, Water, Flying, Poison, Ice, Ghost, Psychic, Fire, Dragon, Normal y Fairy Power. Power Item.
- Objetos: Deep Sea Tooth, Deep Sea Scale, Resist Berry, Drive, Gems, Plate, Memory, Seeds, Z-Crystal, Mega Stone, Safety Goggles, Weakness Policy, Primal Orb, Protective Pads, Terrain Extender, Adrenaline Orb, Utility Umbrella, Blunder Policy.
- Especie u objeto de Mario en la Pokédex: Bill Blaster («nacen nuevas de un Bill Blaster»), Spiny Eggs («lanza Spiny Eggs»).
- Etiquetas internas: EVO TYPE 0, RESET (anglicismo usado también en castellano).

## Decisiones dudosas (revisar)
- Etiquetas de IA (tabla, primeras 17): no están en ningún glosario; traducción genérica: Varios, Mostrar PS, En dobles, Consciente de PS, Anular Ignorante («Unaware» = IGNORANTE del glosario), Suicidio, Ayuda al compañero, Movs. de estado, Rezagado («Stall» del glosario de habilidades), Pantallas, Cambio inteligente, As, Enamorado, IA Pts/Daño, Info IA, Equipo IA.
- Efectos de objeto con nombre de objeto del glosario: Cure Par → Antiparalizador, Cure Slp → Despertar, Cure Psn → Antídoto, Cure Brn → Antiquemar, Cure Frz → Antihielo, Cure Status → Cura Total. Attack Up / Defense Up / Speed Up / Sp Attack Up / Sp Defense Up → Ataque X / Defensa X / Velocidad X / Ataque Especial X / Defensa Especial X (sacados de «X Attack» etc. del glosario).
- Efectos sin nombre oficial (genéricos): Confuse Spicy/Dry/Sweet/Bitter/Sour → Confunde (Picante/Seco/Dulce/Amargo/Ácido) (Picante sale de «Spicy Extract»; los otros sabores son dudosos); Critical Up → Crítico +; Random Stat Up → Stat aleatorio +; Evasion Up → Evasión +; Restore Stats → Restaura stats; Friendship Up → Amistad +; Double Prize → Premio doble; Can Always Run → Siempre puede huir; Prevent Evolve → Impide evolucionar; Flinch → Amedrentar.
- Exp Share → Repartir Experiencia: el glosario tiene «Exp. Share» (con punto); se asume el mismo objeto.
- Heavy Duty Boots → Botas gruesas: el glosario tiene «Heavy-Duty Boots» (con guion); se asume el mismo objeto.
- Gems, Drive, Plate, Seeds y Memory se dejan en inglés por ser categorías de objeto, no por falta de sentido.
- Time: → Tiempo:. La sugerencia («BAYA {STR_VAR_1}») no encaja con el inglés; no se usa.
- RANKING: se deja igual (anglicismo habitual; la sugerencia «VELOC. MÁXIMA» no encaja con «ranking»).
- MISTER / LADDIE / LASSIE → SEÑOR / CHICO / CHICA (sugerencias).
- SUMMARY → DATOS (sugerencia y glosario).
- QUESTS → MISIONES (sigue QUEST BOOK → LIBRO DE MISIONES).
- Baton Pass → Relevo (glosario de movimientos).
- ’s {PO}{KE}{BL}{OC}{K} CASE is full. → El TUBO de {PO}{KE}{BL}{OC}{K}S está lleno. El inglés empieza por «’s», así que el nombre del jugador va antes en el juego. La sugerencia añadía {STR_VAR_1} al final, pero ese código no está en el inglés y se omite.
- Pokémon (en la Pokédex y en «newly discovered Pokémon») → CAPTURA, según la decisión de lotes anteriores.
- Especies de Mario del glosario de especies: Monty Mole → Topo Monty; Biddybud(s) → Marchimotas; Crazee Dayzee → Margaloca; Spiny / Spinies → Pinchón / Pinchones; Bald Cleft → Cleft Calvo; Horned Ant Trooper (la «Ant CAPTURE» con casco) → Hormigoide Picudo; Koopa Troopa → KOOPA (glosario: «Koopa»). Tostarenan → Soltitleco (terminos_mario). Spike, Shy Guy, Boo, Toads, GOOMBA, YOSHI y BOB-OMB no cambian.
- «A bro that can adapt…» (entrada 0x7D90C5): no se sabe qué especie es, así que se traduce como «Un hermano». «Frat» → fraternidad.
- Correcciones de erratas del inglés: «volcanos» → volcanes; «It’s body» → su cuerpo; «deposition» → tendencia («a lanzar piedras a quien le caiga bien»).
- «1,000 yards» → casi un kilómetro (conversión de unidades).
- «synergize ABILITIES» → «sinergias entre HABILIDADES» (ajuste de frase, sin término oficial).
- «I expected no less.» → Como era de esperar. «yummy» → riquísimas.
- Símbolos sin lenguaje (É K , ▶zzz, È Á Á Á É Á Á Á \n): es = en.
- Columnas y líneas: en las entradas con \n (tabla), se mantienen las mismas líneas que el inglés; ninguna línea de la Pokédex pasa de 44 caracteres.
