# Notas del lote 031

250 textos (clases suelto y tabla). Comprobación final: 0 ERROR, 9 AVISO (explicados abajo).

## Términos dejados en inglés (no están en ningún archivo)

- THE PIT (lugar; en el lote 001 ya quedó PIT en inglés).
- BULLET KEY, BUBBLE KEY, BOWSER KEY (nombres de objetos llave).
- MAIN STREET (igual que en lote_007).
- WARIO WARE (nombre del estudio/serie en el lugar de Ashley).
- FELONIUS (personaje).
- OVER USED (término de competición; en la frase «su equipo OVER USED»).
- GONNA y WIN (palabras de la contraseña de PENNY y ASHLEY).
- VGC (igual que en lote_002).
- Bonetail (ver decisión dudosa 1).

## Decisiones dudosas

1. **BONETAIL**: `glosario.json` lo da como «Zombaba» y el lote_018 ya lo tradujo como ZOMBABA. Aquí he aplicado la regla de los Pokémon de 4.ª generación en adelante («se escriben igual en castellano») y he dejado «Bonetail». Hay que decidir y unificar con lote_018.
2. **JUNGLE CITY → CIUDAD JUNGLA** y **DAISY'S CRUISER → CRUCERO de DAISY**: palabras comunes traducidas, no nombres de glosario. Si se quiere la regla estricta de MAIN STREET, dejarlos en inglés.
3. **DIAMOND ACADEMY / DIAMOND CITY ACADEMY → ACADEMIA de CIUDAD DIAMANTE**: como en lote_005. Se usa la misma forma para las dos entradas.
4. **Objetos de la misión de FELONIUS**: «A Long Thingy-Thing» → «Un chisme largo», «A Short Gizmo-Gadget» → «Un cacharro corto», «A Secret Ingredient» → «Un ingrediente secreto». No hay glosario; son frases comunes.
5. **Berry Program Update → Actualización de bayas**: sin glosario, traducción libre.
6. **Créditos** (sin glosario, forma común): Midi Sources → Fuentes MIDI; Playtesters → Probadores; Sprite Artists → Artistas de sprites; Braille Code Check → Revisión del braille; Special Thanks → Agradecimientos especiales; Supporting Programmers → Programadores de apoyo.
7. **RELEARN → REAPRENDER** (tabla): no está en la vanilla. Puede ser más largo que el inglés; el barrido no ha dado aviso, pero conviene mirarlo en pantalla.
8. **Who am I → ¿Quién soy?**, **Fun Fact → Dato curioso** (igual que lote_016), **NICKNAME → APODO** (igual que lote_002).
9. **Píldoras** (Red/Yellow/Blue Pill → Píldora roja/amarilla/azul): sigue el precedente de lote_008 y lote_010.
10. **Ruby/Sapphire → Rubí/Zafiro** (de `glosario.json` y `oficial_terminos.json`). **Emerald → Esmeralda**.
11. **Nombres de Mario** (terminos_mario.md): se quedan igual Jimmy T., Penny, Ashley, Toadette, Pauline, Donkey Kong, Wario, Waluigi y Bowser. Cambian Rosalina → Estela y Bowser Junior → Bowsy.
12. **Passcode**: GONNA y WIN se quedan en inglés, por si el juego pide escribirlas tal cual. Si la contraseña se escribe en castellano, cambiarlo.

## Avisos del barrido (no son errores)

- **Ú ú &** (0x8B0860): texto de símbolos con dobles espacios; es idéntico al inglés, así que se deja igual.
- **{SUPER_ER}** en 8 textos (0x8CE51B, 0x8CE63C, 0x8CF0EB, 0x8CF3CC, 0x8CF510, 0x8CFB20, 0x8D1A21, 0x8D239E): son las sugerencias oficiales de la vanilla («1.{SUPER_ER} turno»), que usan el superíndice «er» del juego. El comodín existe en la ROM (aparece en el inglés del lote 001), así que se mantiene. Si se quiere eliminar el aviso, cambiarlo por «1.er».
