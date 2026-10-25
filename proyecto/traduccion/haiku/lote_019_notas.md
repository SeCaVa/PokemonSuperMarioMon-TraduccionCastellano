# Lote 019: notas de traducción

Resultado del comprobador: 250 textos, 0 ERROR, 0 AVISO.
Sin campo `sugerencia` en este lote ni entradas `"fija"`. `id`, `clase`, `en` y el orden no se han tocado.
Contenido: 176 descripciones de habilidades (tabla), 66 etiquetas de depuración de combate (tabla, 0x430AD0–0x430D60) y 8 rótulos sueltos (suelto).

## Términos dejados en inglés (no están en glosario)

- Dondozo (0x42CE1F): «Órdenes de Dondozo». Especie sin entrada en `glosario.json` ni en `oficial.json`.
- Chaos Emeralds (0x42C7FE): «Chaos Emeralds en apuros». El glosario solo tiene CHAOS EMERALDS → «Chaos Emerald» (singular); la forma plural se deja en inglés.
- Status1, Status2, Status3, Status4 (0x430AF0, 0x430AF8, 0x430B00, 0x430B08): nombres de campo internos de la pantalla de depuración. Se dejan tal cual.
- PP (0x430D01): sigla que la guía mantiene.

## Decisiones dudosas (para revisar)

- Etiquetas de depuración (66 entradas): parecen de la pantalla de depuración de combate; no sé si se ven en el juego normal. Los rótulos que son nombres de movimiento usan el glosario: Rizo Defensa (Defense Curl), Profecía (Foresight), Tormento, Sellado, Velo Sagrado, Trampa Rocas, Acua Aro, Gran Ojo, Bilis, Viento Afín, Conjuro, Aguzado (Laser Focus), Red Viscosa, Púas Tóxicas, Mismo Destino, Sustituto, Furia, Pesadilla, Foco Energía, Alboroto, Venganza, Señuelo, Recarga.
- Estados y rótulos sin nombre oficial en los archivos (traducción genérica):
  - Congelado (Freeze) y Congelación (Frostbite).
  - Envenenado grave (Toxic Poison) y Contador tóxico (Toxic Counter).
  - Retroceso (Flinch).
  - Bloqueo (Lock Confuse): recortado; el inglés es bloqueo de movimiento y confusión.
  - Derribado (Smacked Down). Ojo: el glosario da Smack Down → Antiaéreo, que es el nombre del movimiento y no del estado.
  - Acierto seguro (Sure Hit), No puede huir (Cant Escape), Maldito (Cursed), Arraigado (Rooted), Bostezo (Yawned), Reducido (Minimized), Sellado (Imprison), Electrificado, Cargado (Charged Up), Sin crítico (No Crit).
  - Objeto equipado (Held Item), Estado de bando (Side Status), PS máx. y PS actuales (HP Max / HP Current), Modificadores (Stat Stages), PS del sustituto (Substitute HP), Tipos (Types), IA (AI), Evita malos movs. (No Bad Moves), Buscar KO (Try Faint), Preparar 1 turno (Setup 1 turn), Arriesgado (Risky), Más daño (Most dmg move), Viabilidad (Viability), Varios turnos (MultipleTurns).
- Rótulos sueltos: «+ All Stats» y «++ All Stats» → Todas las estadísticas. «+ Critical Hit Chance» → Probabilidad de crítico. «Recover HP» → Recupera PS. «Heal Replacement HP» → Cura PS del relevo (Replacement no está en glosario; «relevo» es genérico). «Power: » → «Potencia: » (espacio final conservado).
- «Stats» se traduce como «estadísticas»: no hay término oficial para «stats» en los archivos.
- Clima y terreno. Con glosario: Granizo (Hail), Campo Eléctrico, Campo de Niebla, Campo de Hierba (los tres terrenos). Sin glosario como nombre: «heavy rain» → lluvia intensa, «intense sunlight» → sol intenso, «strong winds» → vientos fuertes, «Snowstorm» → ventisca (genérico; el glosario tiene Blizzard → Ventisca, no Snowstorm).
- «Field becomes weird.» → «El campo se vuelve extraño.» Se traduce literal por el chiste. El efecto real es el de Campo Psíquico (glosario). Si se prefiere la forma oficial: «Crea Campo Psíquico.».
- «not very effective» → «no es muy eficaz» y «supereffective» → «muy eficaz», en comillas curvas. Es el sentido de los mensajes de combate, pero no lo he comprobado contra la vanilla ES (no hay frase en los archivos).
- Habilidades nombradas en el texto (glosario habilidad): Unnerve → Nerviosismo, Chilling Neigh → Relincho Blanco, Grim Neigh → Relincho Negro.
- Tipos (glosario): Hada, Volador, Psíquico, Eléctrico, Hielo, Acero, Roca, Siniestro, Dragón, Planta, Fantasma, Agua, Fuego, Normal.
- Plate → Tabla (glosario: Flame Plate → Tabla llama). Honey → miel (glosario objeto). Berries → «bayas» en minúscula, porque es descripción y no diálogo.
- Poké Ball se escribe como en la vanilla («POKé BALL» en mayúsculas), en minúscula en la frase, como en el original.
- Sp. Atk / Sp. Def → «Ataque Esp.» / «Defensa Esp.». No hay abreviatura oficial en los archivos; la guía solo fija PS, Nv, EO, MT, MO, PC, EV, IV, PP.
- «CAPTURE» → «CAPTURAS» en mayúsculas, como en el original (decisión común).
- Textos repetidos con el mismo inglés en distintos ids (Ignores foe’s redirection, Spreads with contact, Field becomes Electric, KOs raise Attack, KOs raise Sp. Atk, Protects from priority): misma traducción en todos.

## AVISO del comprobador

Ninguno.
