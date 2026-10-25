# Lote 011: notas de traducción

Resultado del comprobador: 250 textos, 0 ERROR, 1 AVISO (explicado abajo).
Sin campo `sugerencia` en este lote. `id`, `clase`, `en` y el orden no se han tocado.
Entradas con `"fija": true`: `0x352704` (usa `{CLEAR_TO 50}`, mismas líneas que el inglés) y `0x3518F7` (usa `{FONT}`, el script no la reparte; líneas puestas a mano).

## Términos dejados en inglés (no están en glosario)

Mario y nombres propios, tal como pide la guía, con el artículo que pegaría en castellano:
- Personajes: MARIO, LUIGI, BOWSER, DAISY, KAMEK, FOTTO / FRANK OTTO, PARAPLONK, GOOMP, MINION 2, LAKITU (los LAKITU), TOAD / Toad / toad (se mantiene la capitalización del original), CAPTAIN TOAD / Captain Toad, HAMMER BRO (mi compañero), DONKEY KONG, KONG (los KONG), DAI-SY, MA-RI-O.
- Mundos y lugares: CLOUD KINGDOM (el), CLOUD CAP (en), KONG KAPITAL (la), JUNGLE KINGDOM (el), JUNGLE VILLAGE (la), NATURE RESERVE (la), MAIN STREET (la), C.A.P. CHALLENGE (el), Cloudcutter, Striker Stadium (el).
- Objetos y términos Mario: POWER STAR / POWER STARS (la / las), CLOUD KINGDOM POWER STAR (la), BULLET BILL (el), BILL BLASTER (el), KOOPA SHELL (un), KOOPA TROOP (la), KOOPAs / GOOMBAs (los), 1-UP MUSHROOM (un), GOLDEN BANANA (la), YOSHI / YOSHIs / YOSHI COOKIES (las), POWER GLOVES (los), PURPLE COIN (las), GO SOLO (opción de menú), CHAMPION (el).
- Sin glosario y sin decidir si son Pokémon u objetos del hack: TIPTRON / Tiptron, PYORO, FOO, TOADY, GUSHEN (este GUSHEN). Revisar cuando exista glosario de Mario o de las capturas.
- Otros nombres: Too Many Productions, fottocap.bsky.social, The Lizard Wizard (ver dudosos).
- Nombres de sonido o del hack en el texto: asdf (texto de prueba), MINION 2 (suelto), Ooo aa / Eeeee / Aeee (balbuceos de PNJ, sin traducir; solo se añadieron signos de apertura).

## Decisiones dudosas (para revisar)

- PARTY → EQUIPO (término común, no está en glosario). Aparece en varias frases.
- World → Mundo / Mundos (no está en glosario).
- BOULDER(S) → ROCA(S) (en el glosario, rock = ROCA; boulder no aparece). Dos usos.
- BLASTER → cañón (no está en glosario). Varios usos (0x350D53, 0x350F1B, 0x351A5C…).
- GOAL → PORTERÍA o gol según la frase (no está en glosario).
- GAME! SET! MATCH! → ¡JUEGO, SET Y PARTIDO! (en easychat, GAME = CANICAS y MATCH = CÓLERA: no sirven aquí, no se usaron).
- CAPTAIN a secas (como título del amigo, «el CAPITÁN») → CAPITÁN por terminos_vanilla (CAPTAIN = CAPITÁN). El nombre CAPTAIN TOAD se deja en inglés. Comprobar la consistencia.
- EXPLORER CAP → GORRA EXPLORER / GORRAS EXPLORER (CAP → GORRA por decisión común; EXPLORER no está en glosario y queda en inglés). Dos entradas: 0x350E7A y 0x350E9C.
- COINS → MONEDAS (decisión común). El glosario vanilla dice «MONEDAS (en el casino: FICHAS)», pero en este lote es una transacción de objetos, no el casino.
- 5,000 coins → 5.000 MONEDAS (punto de millar).
- ANY LIFT → ALGO DE ELEVACIÓN; wild battle(s) → COMBATE(S) SALVAJE(S) (decisión común); LORD BOWSER → SEÑOR BOWSER; PRINCESS DAISY → PRINCESA DAISY (decisiones comunes).
- GROUND-type → tipo TIERRA (oficial.json: ground = TIERRA).
- SANDSTORM → TORM. ARENA; REFLECT → REFLEJO; LIGHT SCREEN → PANTALLA LUZ (glosario movimiento). LAX INCENSE → INCIE. SUAVE (glosario objeto).
- STRATEGY → ESTRATEGIA (viene de easychat; el resto de easychat se ignoró porque tiene entradas poco fiables).
- BULLET BILL con «el»: se ha asumido por «Bill». No confirmado; si la forma española es «la», cambiar los artículos de todo el lote.
- The Lizard Wizard and the Superbug! → ¡El Mago Lagarto y el Superbicho! El comprobador da ERROR si queda igual que el inglés. Dudoso: puede ser un nombre propio. Revisar con el original.
- Cookies → galletas (genérico, en YOSHI COOKIES se mantiene la forma inglesa).
- red guy → tipo rojo; shorty → bajito (coloquial).
- Concordancia de cortesía: 0x350C88 y 0x350825 usan «tenéis» y «os» porque se dirigen a MARIO y CAPTAIN TOAD a la vez (plural tuteo).
- Pronombres de jugador: se evitan marcas de género («tener todo a punto», «cuando quieras»).

## AVISO del comprobador (no corregido)

- 0x351342 (Eee eee eeeee!): «palabra repetida: Eee eee». La repetición es del original (balbuceo de PNJ) y en el inglés también aparece. Se deja.
