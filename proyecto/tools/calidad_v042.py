"""v0.42: revisión de calidad del 22-nov (Proyectos\\_barridos\\calidad_20261122, 73 propuestas para Super Mario Mon),
revisada a mano contra el inglés y el glosario. Cada cambio va a correcciones.json como «de» → «a» con su id. Con id
'*' se barre toda la clase: todos los textos del hack (no oficiales) que contienen «de».
Nombres comprobados en Super Mario Wiki (español de España): Planetarium del Cometa, Killer Piano (se quedan), Cañón
Bill, Estrella de Poder, Reino Gofre, Hawk Hogan. Objetos con su nombre de la tabla del juego (Judía máxima, Capar.
duro → CAPARAZÓN DURO, Botas Goomba, Chapa Dorada, Fruto / Superfruto / Fruto milagroso).

    python -X utf8 tools/calidad_v042.py   (UNA vez, sobre el textos_build de la v0.41: después ya no encuentra los «de»)
"""
import json

P = 'C:/Users/SeCaVa/Desktop/Proyectos/supermariomon/publicar/proyecto/traduccion/'
MOTIVO = 'revisión de calidad 22-nov (v0.42)'
N = '\\n'
L = '\\l'

C = [
    # warp → teletransporte (la ZONA DE TELETRANSPORTE); la tubería warp es una TUBERÍA
    ('*', 'tubería warp', 'tubería'),
    ('*', 'el warp a {STR_VAR_2}', 'el teletransporte a {STR_VAR_2}'),
    ('*', 'el warp está cerrado', 'el teletransporte está cerrado'),
    ('*', 'ese warp está', 'ese teletransporte está'),
    ('*', '¿Quieres usar el warp para ir a' + N + 'VILLA TOAD?', '¿Quieres teletransportarte a' + N + 'VILLA TOAD?'),
    ('*', 'una WARP STAR', 'una ESTRELLA WARP'),
    ('*', 'invitado al prestigioso ARENA DOJO', 'invitado a la prestigiosa ARENA DOJO'),
    ('*', 'GOLD CHAPA' + N + 'PLATEADA', 'CHAPA' + N + 'DORADA'),
    # PURPLE (la criptomoneda de las MONEDAS MORADAS)
    ('*', 'zonas' + N + 'PURPLE', 'zonas' + N + 'MORADAS'),
    ('*', 'deuda de' + N + 'PURPLE', 'deuda de' + N + 'MONEDAS MORADAS'),
    ('*', 'NO' + N + 'inviertas en PURPLE', 'NO' + N + 'inviertas en MORADAS'),
    ('*', 'cuadrado PURPLE', 'cuadrado MORADO'),
    ('*', 'tengas las PURPLE', 'tengas las MORADAS'),
    ('*', '’PURPLE TO THE MOON’', '“¡MORADAS A LA LUNA!”'),
    ('*', 'deuda PURPLE!' + N + '¡5000 PURPLE, ya!', 'deuda MORADA!' + N + '¡5000 MORADAS, ya!'),
    ('*', 'suficiente PURPLE, eh?', 'suficientes MORADAS, eh?'),
    ('*', 'si no' + N + 'tienes de las PURPLE', 'si no' + N + 'tienes MORADAS'),
    # NUT = FRUTO (masculino)
    ('*', 'por la NUT normal', 'por el FRUTO normal'),
    ('*', 'por' + L + 'la SUPERFRUTO', 'por' + L + 'el SUPERFRUTO'),
    ('*', 'por la SUPERFRUTO', 'por el SUPERFRUTO'),
    ('*', 'venden NUECES', 'venden FRUTOS'),
    ('*', 'a por NUECES', 'a por FRUTOS'),
    ('*', 'una FRUTO MILAGROSO', 'un FRUTO MILAGROSO'),
    ('*', 'docena de MAX NUTs', 'docena de FRUTOS MILAGROSOS'),
    ('*', 'traer FOO cercanos', 'traer NÉBULOS cercanos'),
    # BILL BALA es masculino
    ('0x347309', 'viene directa hacia ti,' + N + '¡aún puedes combatirla', 'viene directo hacia ti,' + N + '¡aún puedes combatirlo'),
    ('0x347309', 'capturar una,', 'capturar uno,'),
    ('*', 'ninguna BILL BALA', 'ningún BILL BALA'),
    ('*', 'BILL BALA de las feas', 'BILL BALA de los feos'),
    # Bill Blaster = CAÑÓN BILL
    ('*', 'El Bill Blaster ha cambiado', 'El CAÑÓN BILL ha cambiado'),
    ('*', 'estos CAÑÓN BILL', 'estos CAÑONES BILL'),
    ('*', '4 BLASTERS', '4 CAÑONES BILL'),
    ('*', 'poniendo justo delante de los BILL' + L + 'BALA BLASTERS', 'poniendo justo delante' + L + 'de los CAÑONES BILL'),
    ('*', 'El BLASTER está', 'El CAÑÓN BILL está'),
    ('*', 'de un Bill Blaster', 'de un CAÑÓN BILL'),
    ('*', 'suficientes COINS', 'suficientes MONEDAS'),
    ('*', 'COSTA DIAMOND tiene una arena' + N + 'preciosamente suave', 'COSTA DIAMANTE tiene una arena' + N + 'muy suave'),
    ('*', 'CHAMPIÑONES CURA y' + N + 'Max Beans!', 'CHAMPIÑONES CURA y' + N + 'JUDÍAS MÁXIMAS!'),
    ('*', 'un juego de 5 de cada Bean!', 'un juego de 5 JUDÍAS de cada tipo!'),
    ('*', 'un Sturdy Shell y' + N + 'unas Goomba Boots!', 'un CAPARAZÓN DURO y' + N + 'unas BOTAS GOOMBA!'),
    ('*', 'Vs. Recorder', 'CÁMARA LUCHA'),
    ('*', 'BATTLE FACTORY', 'FÁBRICA BATALLA'),
    ('*', 'FÁBRICA DE COMBATE', 'FÁBRICA BATALLA'),
    ('*', 'Soy el DUEÑO de la GUARDERÍA', 'Soy el ENCARGADO de la GUARDERÍA'),
    ('*', 'CURA PARÁLISIS', 'ANTIPARALIZADORES'),
    ('*', 'el modo CONTENT CREATOR', 'el MODO CREADOR DE CONTENIDO'),
    ('*', 'los DIAMOND SUBURBS', 'las AFUERAS DIAMANTE'),
    ('*', 'POWER GLOVES', 'GUANTES DE PODER'),
    ('*', 'un SUPERBOCINA', 'una SUPERBOCINA'),
    # «yawn» es una acotación: (bostezo) entre puntos suspensivos
    ('0x2D4CFB', 'un poco de {FONT 00}bostezo{FONT 01},', '… {FONT 00}(bostezo){FONT 01}…'),
    ('0x2D4D3F', '{FONT 00}bostezo{FONT 01} DESCANSO, algo' + N + 'de lo que {FONT 00}bostezo{FONT 01} necesito más.',
     '… {FONT 00}(bostezo){FONT 01}… DESCANSO,' + N + 'algo que… {FONT 00}(bostezo){FONT 01}… me hace falta.'),
    ('0x2D4C98', 'MT de' + N + '{FONT 00}bostezo{FONT 01} para', 'MT…' + N + '{FONT 00}(bostezo){FONT 01}… para'),
    ('0x2D4C98', 'pero {FONT 00}bostezo{FONT 01} no', 'pero… {FONT 00}(bostezo){FONT 01}… no'),
    ('*', 'las MONEDA MORADA' + N, 'las MONEDAS MORADAS' + N),
    ('*', 'con los KOOPATRULLERO?', 'con los KOOPATRULLEROS?'),
    ('*', 'MOCHILA' + N + 'de CAPTAIN', 'MOCHILA' + N + 'de CAPITÁN'),
    ('*', 'sea MONKEESE', 'sea SIMIÉS'),
    ('*', 'Traductor MONKEESE', 'Traductor de SIMIÉS'),
    # LADY PAULINE → la SEÑORA PAULINE
    ('*', 'desafiar a' + N + 'LADY PAULINE', 'desafiar a la' + N + 'SEÑORA PAULINE'),
    ('*', 'canto de LADY PAULINE', 'canto de la SEÑORA PAULINE'),
    ('*', 'canto de' + L + 'LADY PAULINE', 'canto de' + L + 'la SEÑORA PAULINE'),
    ('*', 'Vamos, LADY PAULINE', 'Vamos, SEÑORA PAULINE'),
    ('*', 'LADY PAULINE suele', 'La SEÑORA PAULINE suele'),
    ('*', 'NUEVA DONK. LADY PAULINE', 'NUEVA DONK. La SEÑORA PAULINE'),
    # OBSERVATORY = PLANETARIUM DEL COMETA (nombre oficial de Super Mario Galaxy)
    ('*', 'en' + N + 'el OBSERVATORIO?', 'en' + N + 'el PLANETARIUM DEL COMETA?'),
    ('*', 'saliste del OBSERVATORIO.', 'saliste del PLANETARIUM DEL COMETA.'),
    ('*', 'La biblioteca del OBSERVATORIO', 'La biblioteca del PLANETARIUM'),
    ('*', 'scam-CITY ni' + N + 'con crypto-KINGDOM', 'ESTAFA-CIUDAD ni' + N + 'con CRIPTO-REINO'),
    ('*', 'para' + L + 'comprar este terreno, y ahora la CITY' + L + 'nos persigue por cargos de fraude', 'para' + L + 'comprar este terreno, y ahora' + L + 'el AYUNTAMIENTO nos acusa de fraude'),
    ('*', 'las 8 POWER' + N + 'STARs', 'las 8 ESTRELLAS' + N + 'DE PODER'),
    ('*', 'LLAVE BULLET', 'LLAVE BALA'),
    ('*', 'una ESC.' + N + 'CORAZÓN?', 'una ESCAMA' + N + 'CORAZÓN?'),
    ('*', 'GOOOOOOONZALES', 'GOOOOOOONZÁLEZ'),
    ('0x2E82DD', '¿Quieres cogerla?', '¿Quieres cogerlo?'),
    ('*', 'forma de BUBBLES', 'forma de BURBUJA'),
    ('*', 'el Battle Challenge', 'el DESAFÍO DE COMBATE'),
    ('*', 'El Battle Challenge', 'El DESAFÍO DE COMBATE'),
    ('*', '¡el Golden' + N + 'Grandstander… HAWK HOGAN!', '¡el Gran' + N + 'Campeón… HAWK HOGAN!'),
    ('*', 'de la ROAD dicen', 'de la SENDA dicen'),
    ('*', 'WAFFLE KINGDOM', 'REINO GOFRE'),
    ('*', 'llamada' + N + 'BATTLE SALON', 'llamada' + N + 'SALÓN BATALLA'),
    ('*', 'Esto es CYCLING ROAD.', 'Esto es el PASEO BICI.'),
    # C: estilo y calcos
    ('*', 'ir a COLINA DEL', 'ir a la COLINA DEL'),
    ('*', 'Llevadnos a COLINA DEL', 'Llevadnos a la COLINA DEL'),
    ('*', 'enfrentaros a COLINA DEL', 'enfrentaros a la COLINA DEL'),
    ('*', 'Vuelvo' + N + 'a COLINA DEL', 'Vuelvo' + N + 'a la COLINA DEL'),
    ('*', 'en COLINA DEL CHAMPIÑÓN, no', 'en la COLINA DEL CHAMPIÑÓN, no'),
    ('*', 'corriendo a COLINA DEL', 'corriendo a la COLINA DEL'),
    ('*', 'Con todo esto en cuenta', 'Teniendo todo esto en cuenta'),
    ('*', 'estás jugando al desafío', 'estás jugando con el desafío'),
    ('*', 'ilegal y' + L + 'la disolvieron.', 'ilegal y' + L + 'acabó en divorcio.'),
    ('*', 'derrotar a' + N + 'la PRINCESA ¡pronto!', 'derrotar' + N + 'pronto a la PRINCESA.'),
    ('*', 'PEACH ¿adónde se fue' + L + 'la PRINCESA DAISY?', 'PEACH adónde ha ido' + L + 'la PRINCESA DAISY.'),
    ('*', '¡AY, PERO ¿HE GANADO?!', 'AY… ¿HE GANADO?'),
    ('*', 'nuevo estudiante en' + N + 'ACADEMIA', 'nuevo estudiante de la' + N + 'ACADEMIA'),
    ('*', 'Vamos a por ese KOOPA,', 'Vamos a por los KOOPA,'),
    ('*', 'EE ee aa! (¡Vas a tener que ganar', '¡EE ee aa! (Vas a tener que ganar'),
    ('*', '(¿No son divertidos' + N + 'los combates salvajes?!', '(¡¿No son divertidos' + N + 'los COMBATES SALVAJES?!'),
    ('*', 'llamado MSG.', 'llamado GMS.'),
    ('*', '“seta-sodio glutamato”', '“glutamato mono-setódico”'),
    ('*', 'JUMP UP SUPERESTRELLA', 'JUMP UP, SUPER STAR!'),
    ('*', 'eléctrica del LORD,', 'eléctrica del SEÑOR,'),
    ('*', 'del LORD llamó', 'del SEÑOR llamó'),
    ('*', 'CASTILLO' + N + 'de SEÑOR BOWSER', 'CASTILLO' + N + 'del SEÑOR BOWSER'),
    ('0x369064', 'SEÑOR BOWSER puede', 'El SEÑOR BOWSER puede'),
    ('0x3632B2', 'SEÑOR BOWSER toca', 'El SEÑOR BOWSER toca'),
    ('0x36A267', '¡SEÑOR BOWSER me ha', '¡El SEÑOR BOWSER me ha'),
    ('*', 'está de calor, calor,' + N + 'calor?', 'está que arde, que arde,' + N + 'que arde?'),
    ('*', 'haber' + L + 'completado o fracasado en el desafío.', 'haber' + L + 'superado el desafío o fracasado en él.'),
    ('*', 'Aún no has derrotado a cada ARENA.', 'Aún no has superado todas las ARENAS.'),
    ('*', '¡No se supone que le pegues al árbitro!', '¡No puedes pegarle al árbitro!'),
    ('*', 'La razón por la que no hay cajas' + N + 'de objetos aquí es porque estoy' + L + 'acaparando. Puede',
     'Si no hay cajas de objetos aquí,' + N + '¡es porque las estoy acaparando!' + L + 'Puede'),
    ('0x385B4F', 'Sencillo', 'Individual'),
    ('0x385B56', 'Dobles', 'Doble'),
    ('*', 'MARIO miró al abismo que había debajo…', 'MARIO mira al abismo que hay debajo…'),
    ('*', 'a ver a PROFESOR FESOR', 'a ver al PROFESOR FESOR'),
    ('*', 'derrotado a PROFESOR FESOR', 'derrotado al PROFESOR FESOR'),
    ('*', 'un KIT de EXPLORADOR especial', 'un PACK EXPLORADOR especial'),
    ('*', 'El KIT de EXPLORADOR', 'El PACK EXPLORADOR'),
    ('*', 'de nuestro CENTRO CAPTURA.', 'de nuestro CENTRO DE CAPTURAS.'),
    ('*', '2 del CENTRO CAPTURA.', '2 del CENTRO DE CAPTURAS.'),
]


def main():
    t = json.load(open(P + 'textos_build.json', encoding='utf-8'))
    idx = {e['id']: e for e in t}
    cor = [c for c in json.load(open(P + 'correcciones.json', encoding='utf-8')) if c.get('motivo') != MOTIVO]
    # textos ya corregidos por correcciones anteriores: textos_build ya los lleva aplicados
    nuevos, faltan = [], []
    for sel, de, a in C:
        ids = [sel] if sel != '*' else [e['id'] for e in t if de in e['es'] and e['fuente'] != 'oficial']
        ids = [i for i in ids if de in idx[i]['es']]
        if not ids:
            faltan.append(de)
        for i in ids:
            nuevos.append({'id': i, 'de': de, 'a': a, 'motivo': MOTIVO})
    # los textos de extra.json se juntan después de las correcciones: se cambian en el propio extra.json
    base = {e['id'] for e in json.load(open(P + 'textos.json', encoding='utf-8'))}
    ext = json.load(open(P + 'extra.json', encoding='utf-8'))
    ei = {e['id']: e for e in ext}
    nx = 0
    for n in [n for n in nuevos if n['id'] not in base]:
        e = ei[n['id']]
        if n['de'] in e['es']:
            e['es'] = e['es'].replace(n['de'], n['a']); nx += 1
    json.dump(ext, open(P + 'extra.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nuevos = [n for n in nuevos if n['id'] in base]
    json.dump(cor + nuevos, open(P + 'correcciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('cambios', len(nuevos), 'en', len({n['id'] for n in nuevos}), 'textos; en extra.json', nx)
    for f in faltan:
        print('NO ENCONTRADO', f)


if __name__ == '__main__':
    main()
