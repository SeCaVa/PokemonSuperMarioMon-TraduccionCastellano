# Barrido automático

- ROM supermariomon_es.gba (BPEE, EM): 19883 textos apuntados; emparejado con el inglés: sí (22578 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 5, listados aparte y sin contar
- Motor: em
- Nombres oficiales: especie 0, movimiento 351, habilidad 77, objeto 247
- Easy Chat: 18 listas, 998 palabras, 1008 puestos con oficial de la vanilla ES
- Gráficos LZ77 que cambian entre vanilla EN y ES: 66

**4 ERROR · 6 AVISO · 115 aceptados en excepciones** (· 5 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | pieza_pisada | 5 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | tabla_entrada | 1 | Primera entrada sin traducir (Destructor, Master Ball, Sala Unión en RR) |
| DUDOSO | espacios | 2 | Dobles espacios y palabras repetidas en RR |
| DUDOSO | flecha | 3 | Flecha cortada / cajas que no caben (todas las traducciones) |
| ERROR | grafico_vanilla_ingles | 4 | PSN/PAR, FICHA ENTRENADOR, PULSA START en inglés |

## ERROR

### grafico_vanilla_ingles (4)
- `0x3E6FC8` `#da39a3ee` gráfico LZ77 igual al de la vanilla inglesa (0x2FD188) y distinto en la castellana: rótulo/gráfico con texto sin traducir  
  ES: 
- `0x882488` `#da39a3ee` gráfico LZ77 igual al de la vanilla inglesa (0x5E5770) y distinto en la castellana: rótulo/gráfico con texto sin traducir  
  ES: 
- `0x1339324` `#da39a3ee` gráfico LZ77 igual al de la vanilla inglesa (0xD9BB44) y distinto en la castellana: rótulo/gráfico con texto sin traducir  
  ES: 
- `0x1389378` `#da39a3ee` gráfico LZ77 igual al de la vanilla inglesa (0xDC8208) y distinto en la castellana: rótulo/gráfico con texto sin traducir  
  ES: 

## AVISO

### pieza_pisada (5)
- `0x1080E54` `#25f153b6` mapa traducido (puntero 0x407990) usa 6 piezas que el inglés no usaba (0x31, 0x32, 0x102, 0x202, 0x253, 0x35F…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1275330` `#25f153b6` mapa traducido (puntero 0x409120) usa 4 piezas que el inglés no usaba (0x42, 0x53, 0x74, 0x35B…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1286460` `#25f153b6` mapa traducido (puntero 0x409278) usa 1 piezas que el inglés no usaba (0x63…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1289C00` `#25f153b6` mapa traducido (puntero 0x4092C8) usa 2 piezas que el inglés no usaba (0x300, 0x351…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1298958` `#25f153b6` mapa traducido (puntero 0x409410) usa 2 piezas que el inglés no usaba (0x1AB, 0x209…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
### tabla_entrada (1)
- `0x836767` `#e21452fa` entrada 1 de una tabla traducida igual que el inglés (tabla en 0x83706C, paso 8)  
  ES: CLOUD CAP

## DUDOSO (puntero casual probable: solo si se ve en el juego)

### espacios (2)
- `0x1A811` `#cf66eab0` palabra repetida: «xX xX»  
  ES: ♂x{DYN_29}\nx{DYN_79}
- `0x80E204` `#10323160` doble espacio  
  ES: ì   Pokéseñuelo  
  EN: ì   Poké Toy
### flecha (3)
- `0xD68B1` `#2c02fa84` palabra suelta en la última línea: «X{DYN_F3}»  
  ES: ♂t{DYN_8B}\lX{DYN_F3}
- `0x1533204` `#689a2256` palabra suelta en la última línea: «POKéMONtañeros?»  
  ES: todo el tiempo en las montañas?\lMontañeros, ¿verdad?\pEntonces ¿por qué no llaman a los\nPOKéMON que viven en las montañas\lPOKéMONtañeros?
- `0x1533204` `#689a2256` línea que acaba en «los» (corte tras artículo/pronombre)  
  ES: todo el tiempo en las montañas?\lMontañeros, ¿verdad?\pEntonces ¿por qué no llaman a los\nPOKéMON que viven en las montañas\lPOKéMONtañeros?
