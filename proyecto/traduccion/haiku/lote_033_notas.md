# Lote 033: notas

250 textos. Comprobación final: 0 ERROR, 0 AVISO (`comprobar_lote.py 33`, código de salida 0).

## Términos dejados en inglés (no están en ningún archivo)

- Splinters (096 y 110, descripciones de movimientos de trampa de rocas). Nombre de peligro del hack, sin entrada en glosario ni en oficial. Puede ser la trampa de Púas o la de Rocas: revisar en el juego.
- Terastallized (116). Verbo de Teracristalización; el glosario solo trae «Orbe Teracristal», no el verbo. «Tera-type» sí va como «tipo Tera».
- Docile (177), Bashful (189), Quirky (195). Naturalezas sin «Menta» en el glosario (no hay Docile Mint, Bashful Mint ni Quirky Mint). Ver «Decisiones dudosas», punto 1.
- TIERS (222, «EQUILIBRIO TIERS»). Término de competitivo, sin entrada en ningún archivo.
- STATS (237, «IGUALAR STATS»). Anglicismo de menú, sin entrada en ningún archivo.

Nombres de Pokémon de 4.ª generación o posteriores (Eternatus, Tatsugiri): se escriben igual en castellano; se dejan tal cual. Pikachu y Eevee se escriben igual también.

## Decisiones dudosas

1. Naturalezas (172-195): se han tomado del nombre de la Menta de cada una en glosario.json («Lonely Mint» → «Menta huraña» = Huraña, etc.). Supuesto: la naturaleza usa el mismo adjetivo que su Menta. Revisar en la pantalla de datos del juego. Docile, Bashful y Quirky no tienen Menta en el glosario y quedan en inglés.
2. «Memories» (010) → «Discos» (glosario: «Fire Memory» → «Disco fuego»). Aviso: en lote_019 «Memories change its type.» quedó como «Los recuerdos cambian su tipo.». Conviene unificarlo en «Discos» al revisar ese lote (no se ha tocado).
3. «I must swim over 6 miles» (197) → «Debo nadar más de 9,6 km». 6 millas son unos 9,66 km; se redondea a la baja. Si se prefiere «10 km», cambiar en 197.
4. Randomizer (225, 226). «DUPES CLAUSE» → «NO REPETIDOS» y «SHINY CLAUSE» → «SIN VARIOCOLOR»: traducción por significado, no por el texto del juego. Comprobar qué hace cada opción y ajustar si el sentido es el contrario.
5. Abreviaturas y recortes de menú, por ancho de pantalla: «CAPT. INICIALES» (219) y «CAPT. SALVAJES» (220) abrevian CAPTURAS; «OBJ. JUGADOR» (231), «NIVEL MÁX.» (229), «ESCALA NIVEL» (230), «IGUALAR STATS» (237). «AUTOGUARDADO» (235) se pasa de la longitud del inglés en 4 letras (cabe en píxeles).
6. «Frostbite» → «congelación» (087, 106, 163). No está en el glosario; es el mismo término que usan lote_019 y lote_025.
7. «Splinters» se deja en inglés (ver arriba). «Terastallized» se deja en inglés, así que el texto de 116 queda mixto.
8. «supereffective» (141, 142) → «muy eficaz». Término genérico; no hay «supereficaz» en ningún archivo.
9. Entrada 198: el inglés trae «POKéMON» literal (131 px de ancho). Se usa la sugerencia de la vanilla («Nos gustan los mismos {PK}{MN},»), que da el mismo texto en el juego, pero añade el código {PK}{MN} que el inglés no tiene. El literal «Nos gustan los mismos POKéMON,» mide 161 px, por encima del inglés, por eso se usa el código (135 px). Si se prefiere no añadir códigos, cambiar a la forma literal y ajustar el texto para bajar de 135 px.
10. Diálogo 213: se ha usado el nombre de la vanilla para «WIRELESS COMMUNICATION SYSTEM» («SISTEMA de COMUNICACIÓN INALÁMBRICA») y ARRECÍPOLIS para «SOOTOPOLIS CITY» (glosario). La contraseña «GIVE ME AWESOME TRAINER» se traduce como «DAME UN ENTRENADOR GENIAL»: es una frase, no un nombre. Los saltos de línea los reparte el script, como indica la guía.
11. Términos del glosario empleados: Dinamax (Cañón Dinamax, Caramelo Dinamax), Campo de Niebla, Campo Eléctrico, Campo Psíquico, Campo de Hierba, Hora del Té (teatime), Polvo Mágico, Cepo (snap trap), Ácido Málico (apple acid), Drenadoras (leech seed), Sustituto, Protección, Ventisca, Placaje, Clorofila, Discos (Memory), Siniestro (tipo, en «estilo Siniestro»). Nombres de tipo en minúscula dentro de frase («tipo Psíquico», «tipo Eléctrico»).
12. Erratas del inglés corregidas en castellano: «users’s» (103, «sus defensas»), «adjecent» (131, «rivales cercanos»), «Sp.Atk» (043, «Ataque Esp.»).
13. «2x» (028, 047, 048) se mantiene como en el inglés.
14. Entradas idénticas al inglés, a propósito: 202-212 (letras de teclado), 214-217 (símbolos y restos de texto), 212 «E{PH_6F}\ní». No son lenguaje.
15. Mayúsculas de especies en descripciones: «Pikachu», «Eevee» y «Eternatus» se escriben con la capitalización del inglés del texto. El glosario (especie) las trae en mayúsculas; en estas descripciones no se han pasado a mayúsculas.
