# Guía para traducir un lote de Pokémon SuperMarioMon al castellano

Juego: hack de Pokémon Esmeralda en el universo de Super Mario. Los «Pokémon» se llaman CAPTURES
(CAPTURAS), se atrapan con CAPS (gorras, como Cappy de Super Mario Odyssey) y la Pokédex es la TATTLEDEX.
Tono: humor de Mario, PNJ con mucha personalidad. Traduce el sentido y el chiste, no palabra por palabra.

## Formato
- Entrada: `lote_NNN.json` = lista de `{id, clase, en, sugerencia?}`.
- Salida: `lote_NNN_es.json` = la misma lista, mismo orden, con el campo `es` añadido a cada entrada.
  No quites ni cambies `id`, `clase`, `en`. Puedes añadir `"fija": true` (ver abajo).
- Si `en` no es lenguaje (símbolos sueltos como `♂ É Ó`, `ÉÁÁ`), pon `es` idéntico a `en`.
- `sugerencia` (si existe) es la traducción oficial de la vanilla española de un texto parecido. Úsala si encaja.

## Códigos (obligatorio)
- Copia EXACTOS todos los códigos `{...}`: `{PLAYER}`, `{STR_VAR_1}`, `{KUN}`, `{COLOR 02}`, `{PAUSE 0F}`,
  `{PK}{MN}`, `{DYN_xx}`, `{PH_xx}`, `{CLEAR_TO 5A}`, etc. Mismo número de cada uno. No inventes códigos.
- Si el inglés empieza o acaba con caracteres raros o códigos (`Á\p`, `{FC_..}`, `{0A}`), cópialos igual.
- `\p` = caja nueva. Conserva el mismo número de `\p` que el inglés y en el mismo orden de ideas.
- `\n` y `\l` = salto de línea. En diálogos normales (clase dialogo/combate) no te preocupes por ellos:
  el script reparte las líneas solo. Escribe cada caja como una frase seguida.
- Excepción: si el texto es de página fija (carta, cartel, inscripción, intro, créditos, poema) o usa
  columnas (`{CLEAR_TO}`), mantén las mismas líneas que el inglés y marca `"fija": true`.
- Clases `tabla` y `suelto` (menús, descripciones, rótulos): mismas líneas `\n` que el inglés y largo
  parecido o menor. Un rótulo de menú no puede ser más largo que el inglés salvo 1-2 letras.

## Castellano
- Castellano de España, tuteo. Tildes modernas (solo, este, guion). Signos de apertura ¡ ¿ siempre.
- Posesivo inglés «X’s Y» → «Y de X». Nunca dejes «’s».
- Participio tras «haber» sin género: «he llegado», nunca «he llegada».
- El jugador puede ser chico o chica: evita marcar su género («¡Qué rapidez!» mejor que «¡Qué rápido eres!»).
- Mayúsculas: el hack escribe en MAYÚSCULAS los nombres y términos de juego (MARIO, BOWSER, CAPTURE,
  TATTLEDEX, TRAINER, GYM, POKéMON CENTER…). Mantén ese estilo en castellano (MARIO, CAPTURA, ENTRENADOR,
  GIMNASIO). El resto de la frase en minúscula normal.
- Siglas: PS (no HP), Nv (no Lv), EO (no OT), MT (no TM), MO (no HM), PC, EV, IV, PP.
- Términos oficiales: usa SIEMPRE `glosario.json` y `oficial_terminos.json` (NUNCA la lista del Easy Chat) (en `/home/user/supermariomon/traduccion/`).
  Pokémon/Esmeralda: oficial de la versión española. Mario: nombre oficial de España del glosario.
  `terminos_vanilla.json` = términos oficiales del Esmeralda ES sacados de sus frases (DEPARTMENT STORE →
  CENTRO COMERCIAL, MATCH CALL → AGENDA del MÓVIL, ELITE FOUR → ALTO MANDO…): úsalos.
  Si un nombre propio o un nombre de movimiento/objeto/habilidad no está en ningún glosario, déjalo como en
  inglés y apúntalo en `lote_NNN_notas.md`. NUNCA pongas un nombre oficial de memoria: si no está en un
  archivo, no lo sabes. No inventes nombres propios.
- Términos de Mario: `terminos_mario.md` (obligatorio) y `glosario.json`.
- Decisiones comunes entre lotes (obligatorias): CAPTURE(S) → CAPTURA(S); CAP(S) → GORRA(S);
  COINS → MONEDAS; MART → TIENDA; LOAN SHARK → PRESTAMISTA;
  QUEST BOOK → LIBRO DE MISIONES; TRAINING MODULE → MÓDULO DE ENTRENAMIENTO; WILD BATTLE → COMBATE SALVAJE;
  LORD BOWSER → SEÑOR BOWSER; PRINCESS → PRINCESA; BWAHAHA/BAHAHA → ¡BUAJAJAJÁ!; WAHAHA (WARIO/WALUIGI) → ¡WAJAJAJÁ!
  Cifras con punto de millar: 3.000, 10.000.
- Erratas del inglés (MAIRO, TOADETE): corrígelas en castellano.
- Onomatopeyas y risas: adapta (BWAHAHA → ¡BUAJAJA!, Mamma mia → Mamma mia).
- No traduzcas nombres de canciones/sonidos ni nada que parezca interno (`MUS-…`).

## Comprobación (obligatoria, repetir hasta 0 ERROR)
```
python3 -X utf8 /home/user/supermariomon/tools/comprobar_lote.py NNN
```
Imprime cada ERROR/AVISO con ES y EN. Arregla `lote_NNN_es.json` y vuelve a correrlo hasta «0 ERROR».
Los AVISO: arréglalos si son reales; si no, explícalos en `lote_NNN_notas.md`.
No toques otros archivos ni repos. Al acabar responde: ERROR/AVISO finales y términos dudosos.
