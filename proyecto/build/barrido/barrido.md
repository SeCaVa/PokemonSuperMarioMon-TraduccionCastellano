# Barrido automático

- ROM supermariomon_es.gba (BPEE, EM): 20022 textos apuntados; emparejado con el inglés: sí (23325 sitios comunes)
- Términos oficiales: lugar 178, concurso 5
- Textos con puntero dudoso (destino sin FF/relleno delante, ni script ni tabla): 4, listados aparte y sin contar
- Motor: em
- Nombres oficiales: especie 0, movimiento 351, habilidad 77, objeto 247
- Easy Chat: 18 listas, 998 palabras, 1008 puestos con oficial de la vanilla ES
- Gráficos LZ77 que cambian entre vanilla EN y ES: 66

**4 ERROR · 9 AVISO · 110 aceptados en excepciones** (· 4 dudosos, no cuentan)

Excepción por texto (sobrevive a reubicar): `"regla:#huella": "motivo"`; la huella va tras la dirección.

| nivel | regla | casos | origen |
|---|---|---|---|
| AVISO | pieza_pisada | 8 | «MEDALL» con basura en la tarjeta de Ghost Grey: piezas 0xC0-0xCF que pisan las medallas |
| AVISO | tabla_entrada | 1 | Primera entrada sin traducir (Destructor, Master Ball, Sala Unión en RR) |
| DUDOSO | espacios | 1 | Dobles espacios y palabras repetidas en RR |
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

### pieza_pisada (8)
- `0x1F0FA6C` `#25f153b6` mapa traducido (puntero 0x1E87E8) usa 3 piezas que el inglés no usaba (0x1DE, 0x1DF, 0x2EE…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1F112F8` `#25f153b6` mapa traducido (puntero 0x1F7400) usa 2 piezas que el inglés no usaba (0xCF, 0xD9…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x103036C` `#25f153b6` mapa traducido (puntero 0x4073D0) usa 5 piezas que el inglés no usaba (0x31, 0x4F, 0x11D, 0x234, 0x3CD…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1286460` `#25f153b6` mapa traducido (puntero 0x409278) usa 2 piezas que el inglés no usaba (0x32, 0x63…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1289C00` `#25f153b6` mapa traducido (puntero 0x4092C8) usa 2 piezas que el inglés no usaba (0x300, 0x351…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1298958` `#25f153b6` mapa traducido (puntero 0x409410) usa 1 piezas que el inglés no usaba (0x209…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1F0F8D0` `#25f153b6` mapa traducido (puntero 0x7B6F14) usa 6 piezas que el inglés no usaba (0x10, 0x110, 0x114, 0x233, 0x313, 0x332…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
- `0x1F0F088` `#25f153b6` mapa traducido (puntero 0x8CBD64) usa 2 piezas que el inglés no usaba (0x82, 0x228…): mirar en gbarun que la VRAM tenga esas piezas al abrir la pantalla (el juego o el hack pueden pisarlas)  
  ES: (mapa)
### tabla_entrada (1)
- `0x836767` `#e21452fa` entrada 1 de una tabla traducida igual que el inglés (tabla en 0x83706C, paso 8)  
  ES: CLOUD CAP

## DUDOSO (puntero casual probable: solo si se ve en el juego)

### espacios (1)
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
