# Lote 030: notas de traducción

Resultado del comprobador: 250 textos, 0 ERROR, 4 AVISO (explicados abajo).
`id`, `clase`, `en` y el orden no se han tocado. Sin `sugerencia` en este lote. Ninguna entrada lleva `"fija": true` (no hay columnas `{CLEAR_TO}` ni páginas fijas).

Criterio aplicado: nombres propios, movimientos, objetos, especies, tipos, tasas de crecimiento y grupos huevo solo si están en `glosario.json`, `oficial_terminos.json`, `terminos_vanilla.json` o `terminos_mario.md` (con entrada no pendiente). Lo que no aparece ahí se deja en inglés y se lista abajo. Las palabras comunes del texto (intercambio, sombrilla, alcantarillas...) sí se traducen y van en «decisiones dudosas».

## Términos dejados en inglés

Mecánica de juego sin forma oficial en los archivos (no se ha usado memoria):
- Etiquetas de la ficha: HATCH STEPS:, GROW:, FRIENDSHIP: (y «friendship» dentro de las condiciones de evolución: «Subida de nivel, mucha friendship»).
- Tasas de crecimiento: MED. FAST, ERRATIC, FLUCTUATING, MED. SLOW, SLOW.
- Grupos huevo: MONSTER, FIELD, FAIRY, HUMANE, MINERAL, AMORPHOUS. Ojo: el glosario solo tiene FAIRY = «Tipo Hada» (tipo, no grupo huevo).
- Menú: EVOs (y «EVOs» en las tres líneas de teclas).
- Objetos: UTILITY UMBRELLA, YOSHI WHISTLE, PlmbCap (abreviatura de Plumber Cap, pendiente en glosario).

Lugares (pendientes o sin entrada en los archivos):
- SHINY GALAXY (aparece en 8 textos, incluido «VOLCÁN de SHINY GALAXY», pendiente en glosario), MAIN STREET, CLOUD CAP, SMILE SQUARE, GLITTERING CAVE, KONG KAPITAL, DIAMOND ACADEMY (sin entrada; lo dejó igual el lote 024).

Personajes y nombres:
- FELONIUS (pendiente en glosario), EXOR (especie sin forma en glosario), SMITHY GANG (grupo), The Blue Blur (apodo de Sonic, sin entrada), SONIC THE HEDGEHOG (sale como «¡¿SONIC THE HEDGEHOG?!»; «hedgehog» no está en archivos, la frase de 0x88DBFD usa «erizo» como palabra común).
- Nombres que se quedan igual según `terminos_mario.md`: MARIO, LUIGI, BOWSER, PEACH, WARIO, PAULINE, TOAD, TOADETTE, PYORO, GOOMBA, KOOPA (no aparece suelto), LAKITU, JIMMY T., PENNY, ASHLEY, CRANKY KONG, YOSHI.

## Decisiones dudosas (revisar)

Palabras comunes traducidas sin entrada en archivos:
- LvlUp → «Subida de nivel» (en vez de «Nv», por la regla de siglas). «Trading» → «Intercambio»; «Traded for» → «Intercambiado por»; «Method unknown» → «Método desconocido»; «has no evolution» → «no tiene evolución».
- Tipo oscuro (dark type) → «tipo Siniestro». No hay entrada de tipo; se ha inferido de «Gema siniestro» y «Disco Siniestro» (glosario objeto).
- Atk > Def → «Ataque > Defensa» (sin abreviatura, por si no es la siglas oficial).
- «dusk (5-6PM)» → «al atardecer (17-18 h)»: conversión a 24 h.
- «1-2», «1-1», «5-2», «7-1» y «7-2» se dejan tal cual.
- FORM MODE / FORMs / CHECK → «MODO FORMA» / «FORMAS» / «VER» (menú de teclas; «VER» es palabra común).
- party (en condiciones de evolución) → «equipo». Igual que el lote 011 con «EQUIPO».
- UMBRELLA como palabra común → «sombrilla» (en Parasol Predicament, en la búsqueda del paraguas). El nombre UTILITY UMBRELLA se deja en inglés.
- SEWER(S) → «ALCANTARILLAS» y SEWER SYSTEM → «SISTEMA DE ALCANTARILLADO» (no hay entrada en glosario; igual que el lote 013).
- Lugares genéricos: SPACE → «ESPACIO»; EVERYWHERE → «EN TODAS PARTES»; SAND PIT → «FOSA DE ARENA»; GALAXY (en GALAXY 7-x y Silver Stars Galaxy) → «GALAXIA».
- MART → «TIENDA» (decisión común): «TIENDA de VILLA TOAD». El glosario tiene «Tienda Pokémon» para MART; no se ha usado.
- Royal Guard → «Guardia Real» (no está en glosario).
- Plumber (SUPER MARIO Fontanero) → «Fontanero» (Plumber Cap pendiente en glosario).
- MINIONS → «SECUACES» (glosario: pendiente). Coincide con «¡SECUACES!» de los lotes 010 y 014 (el glosario lo tiene pendiente; conviene decidirlo de forma global); en FELONIUS’s plans sale «con sus SECUACES».
- PRINCESS PEACH → «PRINCESA PEACH» (decisión común). El glosario dice «Peach»; no se ha usado.
- PROFESSOR → «PROFESOR» (genérico).
- Título «Master Toadsworth» → «Maestro Kinopio» (forma en mayúsculas/minúsculas del título original).
- Koopa Troopa (en un Goomba y un Koopa Troopa) → «Koopa» (glosario: KOOPA TROOPA = Koopa).
- Silver Star N → «Estrella de Plata N»; Green Luma. → «Destello Verde.»; Green/Blue/Yellow Toad → «Toad Verde/Azul/Amarillo» (se mantiene la capitalización del original).
- Hooktail → «Gombaba» y Gloomtail → «Bumbaba» (glosario especie). En diálogo, MAYÚSCULAS: GOMBABA y BUMBABA.
- SILCOON / CASCOON en las condiciones de evolución: nombre oficial de `oficial_terminos.json`, en mayúsculas.
- ANTASMA → «CONDE PESADILLA» (glosario, clave SpaE).
- E. GADD → «PROFESOR FESOR» (terminos_mario). LAB → «LABORATORIO» (terminos_vanilla): «LABORATORIO de PROFESOR FESOR».
- GOTA DE LAVA (LAVA DROP, glosario especie), REPARTIR EXP. (exp. share, oficial_terminos), BELLEZA (concurso beauty, oficial_terminos), ALTO MANDO (ELITE FOUR, terminos_vanilla).
- PARAPLONK → «CABO PARATROOPI» y PRIVATE GOOMP → «RECLUTA GOOMBILÓN» (terminos_mario).
- Frases Pegadizas (Catchy Phrases), «¡Hay que reclutarlos a todos!» (Gotta recruit ’em all!) y «Ayúdalos» son traducción libre.
- Tuteo: en 0x88E03B «¿Quizá os volváis a ver en el MUNDO 5?» usa plural porque se dirige a MARIO y CAPITÁN TOAD (igual que el lote 011). Revisar si se prefiere «te».
- «’IT’S A ME MARIO’» se deja en inglés (es la frase que el jugador escribe en el cuestionario).
- Comillas: se usan ’ y no « », porque el glifo « » no existe en la fuente (el comprobador da ERROR).
- Signos de exclamación en frases que empiezan con mayúscula: se ha puesto ¡ de apertura en todas las exclamaciones.

## AVISO del comprobador (no corregidos)

- 0x88C9FE y 0x88CD18: «doble espacio». El inglés tiene el mismo doble espacio como separador de columnas en la franja de teclas (`{KEY_0A}EVOs  {KEY_00}CHECK  {KEY_04}FORMs`). Se mantiene para no mover la distribución del menú.
- 0x88CB6E: «PlmbCap» (palabras pegadas). Es el nombre en inglés del original («1x PlmbCap»), abreviatura de un objeto del hack pendiente en glosario. Se deja.
- 0x88D745: «his/him» → «su / él». Falso positivo: BOWSER es masculino, así que «su trono», «hasta él» y «vencerlo» son correctos.
