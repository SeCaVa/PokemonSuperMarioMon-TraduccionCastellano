# Lote 018: notas

Textos: 250. Comprobación final: 1 ERROR (falso positivo, ver abajo), 3 AVISO (nombres del hack).

## ERROR y AVISO que quedan

- ERROR `posesivo` 0x42AC67 «Let’s Snuggle Forever»: nombre de Z-movimiento que no está en ningún archivo. Se deja en inglés. El ERROR viene de la contracción «Let’s», no de un posesivo. Falso positivo.
- AVISO `pegados` 0x4124B8 «BeanBuddie», 0x412C90 «BeanyBuddy», 0x414C63 «RoyalScare»: nombres del hack sin glosario, se dejan tal cual. El aviso es por la mayúscula interna, no hay error.

## Términos dejados en inglés (no están en ningún archivo)

Z-movimientos (tabla):
- Acid Downpour, Tectonic Rage, Savage Spin Out, Never Ending Nightmare, Supersonic Skystrike, Corkscrew Crash, Inferno Overdrive, Hydro Vortex, Twinkle Tackle, Catastropika, Pulverizing Pancake, Genesis Supernova, Malicious Moonsault, Let’s Snuggle Forever, Clangorous Soulblaze, Searing Sunraze Smash, Menacing Moonraze Maelstrom, Soul Stealing 7 Star Strike.
- Posibles pistas no usadas: el glosario tiene «Overdrive» (Amplificador), «Nightmare» (Pesadilla), «Spin Out» (Quemarrueda), «Rage» (Furia) e «Inferno» (Infierno), pero son nombres de movimientos base, no de los Z-movimientos. No se usan.

Especies y personajes:
- Jerry, Blooey, Bitey, Chuckstack, Private, Sgt.Pickle, Bubbles, BeanBuddie, Chuck, Cheepers, BeanyBuddy, Stu’in, Yoshiceros, Choropu, SuperPYORO, Unbaba, Mr. Fish, RoyalScare, Hayzee, Buddy, Gru, F. OTTO, FRANK (glosario: FRANK y FRANK OTTO sin traducción), «Ç{NAME_END} {NAME_END}Gru». Igual que en lote_003 (Chuck, Private).
- SUPER FLY: glosario «pendiente».

Objetos y lugares:
- Sturdy Shell, Goomba Boots (glosario: pendientes). Max Beans / Bean (sin traducción en el glosario).
- GLITZVILLE (lugar, sin glosario), Battle Challenge (nombre de la instalación, sin glosario), Golden Grandstander (título de RAWK HAWK, sin glosario), GONZALES (alias del jugador, sin traducción en glosario; igual que lote_010), 2-TOR (juego de palabras con TUTOR, sin glosario).

## Términos del glosario con clave truncada (revisar)

- glosario.json tiene claves de Z-movimientos con el inicio cortado (bug de generación). Se han asociado por la cola del nombre, que identifica el movimiento sin ambigüedad:
  - «ll Out Pummeling» → All Out Pummeling = RÁFAGA DEMOLEDORA
  - «ntinental Crush» → Continental Crush = APLASTAMIENTO GIGALÍTICO
  - «lt Havoc» → Gigavolt Havoc = GIGAVOLTIO DESTRUCTOR
  - «d Psyche» → Shattered Psyche = DISRUPTOR PSÍQUICO
  - «ng Drake» → Devastating Drake = DRACOALIENTO DEVASTADOR
  - «le Eclipse» → Black Hole Eclipse = AGUJERO NEGRO ANIQUILADOR
  - «t Thunderbolt» → 10000000 Volt Thunderbolt = GIGARRAYO FULMINANTE
  - «ked Sparksurfer» → Stoked Sparksurfer = SURFEO GALVÁNICO
  - «xtreme Evoboost» → Extreme Evoboost = NOVENA POTENCIA
  - «ed Stormshards» → Splintered Stormshards = TEMPESTAD ROCOSA
  - «f Alola» → Guardian Of Alola = CÓLERA DEL GUARDIÁN
  - « Burns The Sky» → Light That Burns The Sky = FOTODESTRUCCIÓN APOCALÍPTICA
- Claves de una palabra que son cola de un Z-movimiento (no hay movimiento base con ese nombre). Verificar:
  - «Slammer» → Subzero Slammer = CRIOALIENTO DESPIADADO
  - «Operetta» → Oceanic Operetta = SINFONÍA DE LA DIVA MARINA
  - «Raid» → Sinister Arrow Raid = ALUVIÓN DE FLECHAS SOMBRÍAS
- Clave completa, sin problema: Breakneck Blitz = CARRERA ARROLLADORA; Bloom Doom = MEGATÓN FLORAL.

## Decisiones dudosas

Nombres y términos:
- CAP TRAINER → ENTR. GORRA. Aplica CAP → GORRA y acorta ENTRENADOR por el ancho del rótulo.
- CPT. TOAD → CAPITÁN TOAD (terminos_mario: CAPTAIN TOAD → CAPITÁN TOAD); cabe en el rótulo.
- Single / Double → SENCILLO / DOBLES. No hay término oficial en los archivos; traducción propia.
- Attack / Defense / Speed Mints → MENTAS de ATAQUE / DEFENSA / VELOCIDAD. «Menta» viene del glosario (Menta firme…), los stats de terminos_vanilla. Forma compuesta, no oficial.
- Special Attack / Special Defense Mints → MENTAS de ATAQUE ESPECIAL / DEFENSA ESPECIAL. Composición con «Ataque Especial X» y «Defensa Especial X» del glosario.
- Ability Capsules → CÁPSULAS HABILIDAD (glosario: abilitycapsle = «Cápsula habilidad»). Patches → PARCHES HABILIDAD (glosario: abilitypatch = «Parche habilidad»).
- 1-Up DX → CHAMPIÑONES CURA (glosario). La nota del glosario menciona una forma corta alternativa («or Champi cura»).
- Expert Belt → CINTURÓN DE EXPERTO; Comet Shard → FRAGMENTO DE COMETA (glosario).
- Vs. Recorder → CÁMARA LUCHA (glosario). Inconsistencia: lote_001 y lote_008 dejan «Vs. Recorder» en inglés. Decidir y unificar.
- 99 Yoshi Cookies → GALLETAS de YOSHI (glosario: «La Galleta de Yoshi»). Inconsistencia: lote_011 deja «YOSHI COOKIES» en inglés.
- SPACE → ESPACIO (sin glosario, traducido como palabra común; el inglés lo escribe en mayúsculas).
- UNION ROOM → SALA UNIÓN (como en lote_009).
- Golden Grandstander: se deja en inglés (es un título propio, no está en el glosario).
- Tutor {STR_VAR_1}? → ¿Enseñar {STR_VAR_1}?
- PHANTO → FANTASMÁSCARA (terminos_mario), 13 letras en un rótulo de 6. El checker no lo marca; revisar en pantalla.
- BONETAIL → ZOMBABA (glosario: Bonetail = Zombaba, «nombre literal»).
- TEMPER FLARE → CÓLERA ARDIENTE (glosario, WikiDex). Movimiento de otra generación, no de Esmeralda.
- Tipos (tabla): NORMAL, LUCHA, VOLADOR, VENENO, TIERRA, ROCA, BICHO, FANTASMA, ACERO, FUEGO, AGUA, PLANTA, HIELO, DRAGÓN (oficial easychat, en mayúsculas); SINIESTRO (glosario: «Disco Siniestro»); HADA (glosario: «Tipo Hada»); PSÍQUICO (oficial, movimiento psychic). ELÉCTR y PSÍQUI son cortes de 6 letras de los tipos Electr y Psychc: no hay precedente. LUCHA viene de «¡LUCHA!» del easychat, no de un tipo oficial. Revisar.
- Especies (oficial en mayúsculas): JOLTEON, PORYGON, OMANYTE, OMASTAR, KABUTO, KABUTOPS, SNORLAX, ZAPDOS, MOLTRES, QUILAVA, FURRET, UNOWN, KAMEK.
- Movimientos (oficial): VUELO, VENTISCA, EXCAVAR, TELETRANSP, AMORTIGUADOR, COME SUEÑOS, AZOTE, MISMODESTINO (oficial, sin espacio), BATIDO, DULCE AROMA, LUZ LUNAR, DAÑO SECRETO. Glosario: ABRECAMINOS (TRAILBLAZE).
- Sugerencias usadas (del campo sugerencia): MODO DE N JUGADORES, {KEY_01}SALIR, ENCUENTR., SALIR, INFO., A POR BAYAS; diálogo de cambio por intercambio y de cancelar el registro (ajustadas a las líneas del inglés).
- Textos sin sugerencia: los sueltos y tablas de descripción (habilidades y movimientos) se traducen por analogía con lote_019. No hay fuente oficial para esas descripciones.
- Minus → Menos y Plus → Más (glosario, habilidad).

Mario y palabras de juego:
- RAWK HAWK → HAWK HOGAN; GLITZ PIT → ARENA DOJO; TOSTARENA → SOLTITLÁN; PURPLE COINS → MONEDAS MORADAS; CHAMPION → CAMPEÓN (como en lotes 004, 006 y 008); coins en minúscula → monedas.
- Juegos de palabras intencionados: RAWKED / RAWKING → MACHACADO / MACHACADA (con la alargada de la A); «POWEring down» → APAGÁN{FONT 00}DOSE; lisp de «Weck-come / thtupid / muth» → «zaber» y «tonta»; «divorced» → «se divorció» (juego con el nombre de la sala). Dudoso: son adaptaciones de humor.
- 2-TOR: se deja. Es un juego con «tutor»; la versión castellana no tiene equivalente. Aparece en 0x38481B, 0x384869, 0x384890.
- Cifras con punto de millar: 50.000, 5.000 (5.000 MONEDAS MORADAS).

## Fijas (marcadas "fija": true)

Nombres con espacios de centrado al inicio. Se mantienen los espacios del inglés para que queden alineados:
- 0x420025 « OMANYTE», 0x422D6B «     UNOWN», 0x426154 «    FRANK», 0x427E4B «        AZOTE», 0x42825F « LUZ LUNAR».
