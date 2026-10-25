# Notas del lote 023 (250 textos)

Comprobación final: 0 ERROR, 1 AVISO (`comprobar_lote.py 23`).
El AVISO es `espacios` en 0x80E204 («ì   Poké Toy»): es idéntico al inglés (símbolo «ì» y espacios del original), no se cambia.

Contenido: 230 de clase tabla (descripciones de objetos y movimientos), 19 sueltos (fragmentos de descripciones de bayas, rótulos) y 1 diálogo (0x812088, «Nanab Berry»).

## Términos dejados en inglés (no están en ningún archivo)
- Mecánicas: Mega Stone, Mega Evolve (0x80BBC2), Z-Move (0x80BBF6), Wishing Star (0x80BC20), Terastallization (0x80C959), Tera / Pokémon Tera (0x80C9C6), Dynamax se escribe «Dinamax» (0x80BC20, forma de «Cañón Dinamax» en glosario).
- Objetos y lugares: kart (0x80BC90), SURFBOARD (0x80CCFE), GADD SCIENCE (0x80CC43), Sevii Islands (0x80C5B1), Devon Corp. (0x80C164), Prof. Oak (0x80C420), Warden (0x80C4B9), Poké Toy (0x80E204).
- Personajes y especies: MONKEESE y KONGs (0x80CAF0), Kyurem (0x80BA9A), Zygarde (0x80BACB), Solgaleo / Lunala / Necrozma (0x80BB27, 0x80BB5D), Calyrex (0x80BB91), Gimmighoul (0x80C826), Bisharp (0x80C859), Dialga / Giratina / Palkia (0x80C9F8, 0x80CA2B, 0x80CA60).
- Rotom aparece como «Catálogo Rotom» en glosario; se deja «Rotom» (igual en castellano).
- Código `{PO}{KE}{BL}{OC}{K}` (Poké Block) se mantiene tal cual; no hay forma oficial en archivos.

## Decisiones dudosas (no estaban en archivos o hay dos fuentes)
1. «Sp. Atk» / «Sp. Def» → «Ataque Especial» / «Defensa Especial» (glosario: «X Sp. Atk» = «Ataque Especial X»). Sin abreviatura en archivos. «Attack/Defense/Speed» → Ataque/Defensa/Velocidad (terminos_vanilla).
2. «Storage System» → «Sistema de almacenamiento» (no está en archivos; lote_004 ya usó «SISTEMA DE ALMACENAMIENTO»).
3. «Sandstorm» → «Tormenta de Arena» (glosario). El oficial es «TORM. ARENA» (abreviatura de nombre de movimiento). Se usa la forma completa en la descripción.
4. «hold item» → «objeto equipable» (genérico, no en archivos). «super effective» → «supereficaz» (genérico, sin precedente).
5. «exp.» → «EXP.» (lote_004 usó «REPARTIR EXP»). «critical» → «crítico» (glosario: Dire Hit = «Crítico X»). «Shiny» → «variocolor» (glosario).
6. «Bike Shop» → «tienda de bicis» (genérico; «shop» no está en archivos). «Scope» → «visor» (genérico; glosario tiene «Visor Silph»). «Silph Co» → «Silph S.A.» (oficial lugar).
7. «CASTLE» → «CASTILLO» (precedente lote_003; no está en archivos).
8. «Steven» → «Máximo» (terminos_vanilla). «President» → «presidente» (genérico, con PRESIDENT = PRESIDENTE de terminos_vanilla).
9. «Pokémon Mart» → «Tienda Pokémon» (POKéMON MART = TIENDA POKéMON; MART → TIENDA).
10. «Contests» → «Concursos Pokémon». «Running Shoes» → «Deportivas» (terminos_vanilla). «Berry Crusher» → «Machacabayas», «Berry Blender» → «Licuabayas», «Berry Powder» → «polvo de baya» (terminos_vanilla, capitalizado según el inglés).
11. Bayas en ingredientes: se usa el nombre corto de glosario/oficial («Baya Frambu» → «Frambu», etc.). «Cheri» → «Zreza», «Oran» → «Aranja» (glosario).
12. «Trainers» (título, minúscula en inglés) → «entrenadores»; «ENTRENADOR» solo donde el inglés va en mayúsculas.
13. «water path» → «vía acuática» (el checker lo exige; oficial). «dark path» → «vía oscura» (patrón de VÍA ACUÁTICA / VÍA VERDE; no está en archivos).
14. «base points» (0x814E50) → «puntos base», literal (podría ser EV).
15. «gourmets» (genérico), «Rocío Bondad» (glosario y oficial).
16. Erratas del inglés: «items’s holder» → «este objeto» (0x80C67C, 0x80C6B3). «lvl cap» → «límite de nivel».
17. Sugerencias de 0x80B059, 0x80B19F, 0x80B7B5, 0x80B8F0: no se usan. Contienen {SUPER_ER}, que no está en el inglés y el barrido lo marcaría. Se escribe «1.er turno» / «2.º» con las mismas líneas.
18. Fragmentos de bayas (sueltos 0x81759D–0x817886): se traducen línea a línea. Donde el inglés empieza frase con mayúscula (0x8176AE, 0x8177C4–0x8177E7, 0x817847) se reagrupa para que la línea española también empiece con mayúscula.

## Dato de archivos (fuera de este lote)
- `oficial.json` tiene `"dark": "PSÍQUICO"`. Parece un error: el tipo Siniestro aparece como «SINIESTRO» en el diálogo oficial (`traduccion/oficial/lote_oficial.json`). En este lote se usa SINIESTRO. No se ha tocado el archivo.
