# Lote 026: notas de traducción

Resultado del comprobador: 250 textos, 0 ERROR, 0 AVISO.
Sin campo `sugerencia` en este lote. `id`, `clase`, `en` y el orden no se han tocado.
Ninguna entrada lleva `"fija": true`: los diálogos y combates los reparte el script; las de clase `tabla` mantienen los mismos saltos `\n` que el inglés.
Los fragmentos `drastically ` y `severely ` (0x863AE4, 0x863AF1) conservan el espacio final del original.

## Términos dejados en inglés (no están en ningún archivo)

- Primal Reversion (0x864716): ni en glosario ni en vanilla. Se deja en inglés.
- Ultra Burst (0x864DE1): idem.
- Z-Power (0x86421E, 0x864268, 0x8642A5, 0x8642D4, 0x864309, 0x86432F, 0x864357): el glosario solo tiene «Superpulsera Z» (Z-Power Ring), no el efecto. Se deja en inglés. Movimiento Z sí se usa (decisión del encargo).
- Chuck (0x86524F, 0x865285) y Chuckstack (0x8652D7, 0x86535C): nombres de la tropa de Chargin' Chuck. El glosario tiene CHARGIN C. = Placapum (especie), pero no consta que el apodo «Chuck» sea esa especie. Se deja en inglés. Revisar.
- Bitey (0x8651AE), Blooey (0x8651CF) y Jerry (0x8651F1): apodos de Luigi (en textos.json: Bitey = PIRANHA PLANT, Blooey = BLOOPER, Jerry = BOB-OMB). Se dejan como nombres propios.
- Ash- (0x8644BB): forma de Greninja. No está en ningún archivo. Se mantiene «Ash-{PH_00}».
- Hoopa (0x864768): no está en glosario. Es un Pokémon de 6.ª generación: se escribe igual en castellano.
- CHAOS EMERALDS (0x86508D, 0x8650B9): el glosario tiene «es» igual al inglés («Chaos Emerald»), así que se mantiene.
- SONIC (0x86508D): personaje «Sonic» en glosario. En mayúsculas como en el hack.

## Decisiones dudosas (para revisar)

- «Pokémon» (siempre en minúsculas en el inglés de este lote) → CAPTURA / CAPTURAS, decisión común.
- «bro» → «hermano» (como en el lote 002). Aquí es apelativo entre amigos, no el término oficial de BIG BRO (PIBE).
- «Ok» → «Vale».
- «infatuation» → «enamoramiento» (0x864201, 0x86442B). No hay término en ningún archivo. «fell in love» → «se ha enamorado» (0x863F8A).
- «bursting aura» → «aura explosiva» (0x8633B5); «blazing aura» → «aura ardiente» (0x8633D6); «bursting flames» → «llamas explosivas» (0x863B44). Son descripciones de efectos que no aparecen en los glosarios.
- «was taken over» (0x863F25) → «ha sido arrebatada», en femenino porque {PH_1A} se toma como habilidad. Si no es una habilidad, cambiar la concordancia.
- «EXP. Points» → «PUNTOS EXP.» (0x864E11). No hay término oficial. En el lote 003, EXP. SHARE está como «REPARTIR EXP.».
- «sticky candy syrup» → «almíbar pegajoso» (0x864EB2). No está en glosario.
- «shed its tail» (0x864ED8) → traducción descriptiva («soltó su cola para crear un señuelo»). El movimiento Shed Tail es AUTOTOMÍA en glosario, pero aquí no aparece con su nombre.
- «mysterious air current» y «mysterious strong winds» (0x864617, 0x864653, 0x864683, 0x8646B3): descripciones de efectos de clima sin nombre oficial en los archivos. Se traducen en genérico («corriente de aire misteriosa», «vientos fuertes misteriosos»).
- «drastically » / «severely » (0x863AE4, 0x863AF1): fragmentos sueltos con espacio final. Se traducen «drásticamente » / «gravemente ». En 0x864142 el adverbio va detrás del stat, igual que en el inglés. Si el juego inserta estos fragmentos en otra posición, habrá que revisar la frase.
- «The healing wish came true» → «El DESEO CURA se ha hecho realidad» (glosario: Healing Wish = Deseo Cura).
- «Feint» → AMAGO (0x863B91; glosario: Feint = Amago).
- «Pastel veil» en minúsculas en el inglés → VELO PASTEL en mayúsculas (habilidad del glosario, como en otros lotes). La forma en minúsculas de «aromatic veil», «veil of petals» y «veil of sweetness» se traduce en genérico.
- «Mega Evolved into Mega X» → «ha megaevolucionado en Mega X» (megaevolucionar, decisión del encargo).
- Concordancia con los placeholders: se evita el género de {PH_xx} («su», «de {PH_xx}»). Excepción: 0x864CE3 usa «listo» (masc.) para {PH_00}.

## AVISO del comprobador (no corregido)

- Ninguno.
