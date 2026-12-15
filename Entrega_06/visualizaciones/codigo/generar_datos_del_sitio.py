# -*- coding: utf-8 -*-
"""
Rehace los cinco archivos de datos que alimentan las piezas visuales del sitio.

    circ66.json      el mapa esquemático de las 66 circunscripciones (capítulo 2)
    duelos246.json   los duelos entre el lugar y la plata (capítulo 5)
    resta_sin_inc.json  las listas sin consejero en ejercicio (capítulo 6)
    los98.json       los electos que no iban primeros (capítulo 7)
    los14.json       los electos que ganaron sin ninguna ventaja conocida (capítulo 7)

Todo sale de dos archivos y nada está escrito a mano:

    base_core_2024_posicion_y_gasto.csv   la base limpia de 2024 (Entrega 02)
    electos_core_2021.csv                 quiénes eran consejeros al momento de
                                          la elección (Entrega 05)

Uso:
    python3 generar_datos_del_sitio.py [carpeta_de_datos] [carpeta_de_salida]

Sin argumentos busca los dos CSV en esta carpeta y escribe los JSON acá mismo.
Al terminar imprime los totales, que tienen que dar 66, 246, 351, 98 y 14.
"""

import csv
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ENTRADA = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
SALIDA = Path(sys.argv[2] if len(sys.argv) > 2 else '.')

REGIONES_NORTE_A_SUR = [
    'Arica y Parinacota', 'Tarapacá', 'Antofagasta', 'Atacama', 'Coquimbo',
    'Valparaíso', 'Metropolitana', "O'Higgins", 'Maule', 'Ñuble', 'Biobío',
    'La Araucanía', 'Los Ríos', 'Los Lagos', 'Aysén', 'Magallanes',
]

REGION_CORTA = {
    'REGIÓN DE ARICA Y PARINACOTA': 'Arica y Parinacota',
    'REGIÓN DE TARAPACÁ': 'Tarapacá',
    'REGIÓN DE ANTOFAGASTA': 'Antofagasta',
    'REGIÓN DE ATACAMA': 'Atacama',
    'REGIÓN DE COQUIMBO': 'Coquimbo',
    'REGIÓN DE VALPARAÍSO': 'Valparaíso',
    'REGIÓN METROPOLITANA DE SANTIAGO': 'Metropolitana',
    "REGIÓN DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS": "O'Higgins",
    'REGIÓN DEL MAULE': 'Maule',
    'REGIÓN DE ÑUBLE': 'Ñuble',
    'REGIÓN DEL BIOBÍO': 'Biobío',
    'REGIÓN DE LA ARAUCANÍA': 'La Araucanía',
    'REGIÓN DE LOS RÍOS': 'Los Ríos',
    'REGIÓN DE LOS LAGOS': 'Los Lagos',
    'REGIÓN DE AYSÉN DEL GENERAL CARLOS IBÁÑEZ DEL CAMPO': 'Aysén',
    'REGIÓN DE MAGALLANES Y DE LA ANTÁRTICA CHILENA': 'Magallanes',
}

# Los nombres de circunscripción vienen en mayúsculas y sin tildes en la base.
CIRC_BONITA = {
    'ARICA': 'Arica', 'PARINACOTA': 'Parinacota', 'IQUIQUE': 'Iquique',
    'TAMARUGAL': 'Tamarugal', 'ANTOFAGASTA': 'Antofagasta', 'EL LOA': 'El Loa',
    'TOCOPILLA': 'Tocopilla', 'CHAÑARAL': 'Chañaral', 'COPIAPO': 'Copiapó',
    'HUASCO': 'Huasco', 'CHOAPA': 'Choapa', 'ELQUI': 'Elqui', 'LIMARI': 'Limarí',
    'ISLA DE PASCUA': 'Isla de Pascua', 'LOS ANDES': 'Los Andes',
    'MARGA MARGA': 'Marga Marga', 'PETORCA': 'Petorca', 'QUILLOTA': 'Quillota',
    'SAN ANTONIO': 'San Antonio', 'SAN FELIPE': 'San Felipe',
    'VALPARAISO I': 'Valparaíso I', 'VALPARAISO II': 'Valparaíso II',
    'CHACABUCO': 'Chacabuco', 'CORDILLERA': 'Cordillera', 'MAIPO': 'Maipo',
    'MELIPILLA': 'Melipilla', 'SANTIAGO I': 'Santiago I',
    'SANTIAGO II': 'Santiago II', 'SANTIAGO III': 'Santiago III',
    'SANTIAGO IV': 'Santiago IV', 'SANTIAGO V': 'Santiago V',
    'SANTIAGO VI': 'Santiago VI', 'TALAGANTE': 'Talagante',
    'CACHAPOAL I': 'Cachapoal I', 'CACHAPOAL II': 'Cachapoal II',
    'CARDENAL CARO': 'Cardenal Caro', 'COLCHAGUA': 'Colchagua',
    'CAUQUENES': 'Cauquenes', 'CURICO': 'Curicó', 'LINARES': 'Linares',
    'TALCA': 'Talca', 'DIGUILLIN': 'Diguillín', 'ITATA': 'Itata',
    'PUNILLA': 'Punilla', 'ARAUCO': 'Arauco', 'BIOBIO': 'Biobío',
    'CONCEPCION I': 'Concepción I', 'CONCEPCION II': 'Concepción II',
    'CONCEPCION III': 'Concepción III', 'CAUTIN I': 'Cautín I',
    'CAUTIN II': 'Cautín II', 'MALLECO': 'Malleco', 'RANCO': 'Ranco',
    'VALDIVIA': 'Valdivia', 'CHILOE': 'Chiloé', 'LLANQUIHUE': 'Llanquihue',
    'OSORNO': 'Osorno', 'PALENA': 'Palena', 'AISEN': 'Aisén',
    'CAPITAN PRAT': 'Capitán Prat', 'COYHAIQUE': 'Coyhaique',
    'GENERAL CARRERA': 'General Carrera', 'ANTARTICA CHILENA': 'Antártica Chilena',
    'MAGALLANES': 'Magallanes', 'TIERRA DEL FUEGO': 'Tierra del Fuego',
    'ULTIMA ESPERANZA': 'Última Esperanza',
}


# En la base los nombres vienen en mayúsculas. El sitio los muestra como
# nombres propios, con "de" y "del" en minúscula.
PARTICULAS = {'de', 'del'}


def bonito(nombre):
    return ' '.join(p.lower() if p.lower() in PARTICULAS else p.capitalize()
                    for p in str(nombre).split())


def plano(texto):
    """Sin tildes, en minúsculas y con los espacios normalizados."""
    sin = unicodedata.normalize('NFD', str(texto))
    sin = ''.join(c for c in sin if unicodedata.category(c) != 'Mn')
    return ' '.join(sin.lower().replace('.', ' ').split())


def clave(nombre):
    """Nombre de pila y los dos apellidos.

    El Servel no escribe los nombres igual en las dos elecciones: el mismo
    consejero aparece como "Eduardo Mamani Mamani" en una y "Eduardo José
    Mamani Mamani" en la otra. Exigir que el nombre completo calce letra por
    letra deja fuera a 56 personas que sí estaban en el cargo, 49 de ellas en
    las 435 listas que mide el reportaje (85 consejeros contra 134). Pedimos que
    calcen el nombre de pila, los dos apellidos y la circunscripción, que es
    lo que distingue a una persona sin confundirla con otra: en estas dos
    bases no hay ningún par de candidatos que comparta las tres cosas.
    """
    partes = plano(nombre).split()
    return (partes[0], tuple(partes[-2:])) if len(partes) >= 3 else (partes[0], tuple(partes[1:]))


def armar_incumbentes(ruta):
    """Devuelve las dos formas de reconocer a un consejero en ejercicio: por
    nombre completo, que vale en cualquier circunscripción porque algunos se
    cambian de una a otra, y por clave dentro de su misma circunscripción."""
    enteros, por_clave = set(), defaultdict(set)
    for f in csv.DictReader(open(ruta, encoding='utf-8')):
        enteros.add(plano(f['nombre']))
        por_clave[clave(f['nombre'])].add(plano(f['circunscripcion']))
    return enteros, por_clave


def es_incumbente(fila, incumbentes):
    enteros, por_clave = incumbentes
    nombre = plano(fila['nombre_candidato'])
    return (nombre in enteros
            or plano(fila['circunscripcion']) in por_clave.get(clave(nombre), set()))


def leer_base(ruta):
    filas = list(csv.DictReader(open(ruta, encoding='utf-8')))
    for f in filas:
        f['votos'] = int(f['votos'])
        f['posicion_lista'] = int(f['posicion_lista'])
        f['tamano_lista'] = int(f['tamano_lista'])
        f['mayor_gasto_lista'] = f['mayor_gasto_lista'] in ('1', 'True', 'true')
        f['electo'] = f['electo'].strip().lower() in ('sí', 'si', '1', 'true')
        f['circ'] = CIRC_BONITA.get(f['circunscripcion'], f['circunscripcion'])
    return filas


def por_lista(filas):
    listas = defaultdict(list)
    for f in filas:
        listas[f['id_lista']].append(f)
    return listas


def mas_votado(cand):
    return max(cand, key=lambda x: x['votos'])


# ------------------------------------------------------------------ circ66
def mapa_de_las_66(filas):
    orden, vistas, info = [], set(), {}
    for f in filas:
        c = f['circunscripcion']
        if c not in vistas:
            vistas.add(c)
            orden.append(c)
            info[c] = {'reg': REGION_CORTA[f['region']], 'e': 0}
        if f['electo']:
            info[c]['e'] += 1
    regiones = []
    for c in orden:
        nombre = info[c]['reg']
        if not regiones or regiones[-1]['r'] != nombre:
            regiones.append({'r': nombre, 'c': []})
        regiones[-1]['c'].append({'n': CIRC_BONITA[c], 'e': info[c]['e']})
    regiones.sort(key=lambda x: REGIONES_NORTE_A_SUR.index(x['r']))
    return regiones


# --------------------------------------------------------------- duelos246
def duelos(listas):
    """Las listas de tres o más donde el primero y el mayor gastador son dos
    personas distintas. Azul si gana el lugar, verde si gana la plata."""
    salida = []
    for cand in listas.values():
        if len(cand) < 3:
            continue
        primero = next((c for c in cand if c['posicion_lista'] == 1), None)
        gastador = next((c for c in cand if c['mayor_gasto_lista']), None)
        if not primero or not gastador or primero['id_candidato'] == gastador['id_candidato']:
            continue
        gana_lugar = primero['votos'] > gastador['votos']
        quien = primero if gana_lugar else gastador
        salida.append({'g': 'azul' if gana_lugar else 'verde',
                       'n': bonito(quien['nombre_candidato']),
                       'c': quien['circ'],
                       'v': quien['votos']})
    salida.sort(key=lambda x: (x['g'] != 'azul', x['c'], x['n']))
    return salida


# ----------------------------------------------------------- resta_sin_inc
def sin_consejeros_en_ejercicio(listas, incumbentes):
    """Las listas de tres o más que no encabeza un consejero en ejercicio."""
    salida = []
    for cand in listas.values():
        if len(cand) < 3:
            continue
        primero = next((c for c in cand if c['posicion_lista'] == 1), None)
        if not primero:
            continue
        if es_incumbente(primero, incumbentes):
            continue
        # Cada cuadrado nombra a quien efectivamente ganó esa lista: el
        # primero si la ganó, y si no, el que se la quitó.
        ganador = mas_votado(cand)
        gana = ganador['posicion_lista'] == 1
        salida.append({'n': bonito(ganador['nombre_candidato']), 'c': ganador['circ'],
                       'l': ganador['letra_lista'], 'p': ganador['posicion_lista'],
                       'v': ganador['votos'], 'g': 'gana' if gana else 'pierde'})
    salida.sort(key=lambda x: (x['g'] != 'gana', x['c'], x['n']))
    return salida


# ------------------------------------------------------- los98 y los14
def electos_que_no_iban_primeros(filas):
    grupo = lambda p: 'dos' if p == 2 else 'tres' if p == 3 else 'atras'
    salida = [{'n': bonito(f['nombre_candidato']), 'c': f['circ'],
               'p': f['posicion_lista'], 't': f['tamano_lista'],
               'g': grupo(f['posicion_lista'])}
              for f in filas if f['electo'] and f['posicion_lista'] != 1]
    orden = {'dos': 0, 'tres': 1, 'atras': 2}
    salida.sort(key=lambda x: (orden[x['g']], x['c'], x['n']))
    return salida


def los_que_ganaron_sin_ventaja(filas, incumbentes):
    """De los 98 electos que no iban primeros vamos restando: los que venían
    del segundo o el tercer lugar, los que pusieron la campaña más cara de su
    lista y los que ya eran consejeros. Lo que queda son los que ganaron sin
    ninguna de esas tres ventajas."""
    salida = []
    for f in filas:
        if not f['electo'] or f['posicion_lista'] < 4:
            continue
        if f['mayor_gasto_lista']:
            continue
        if es_incumbente(f, incumbentes):
            continue
        salida.append({'n': bonito(f['nombre_candidato']), 'c': f['circ'],
                       'p': f['posicion_lista'], 't': f['tamano_lista']})
    salida.sort(key=lambda x: (x['c'], x['n']))
    return salida


def escribir(nombre, datos):
    ruta = SALIDA / nombre
    json.dump(datos, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return ruta


if __name__ == '__main__':
    filas = leer_base(ENTRADA / 'base_core_2024_posicion_y_gasto.csv')
    listas = por_lista(filas)

    incumbentes = armar_incumbentes(ENTRADA / 'electos_core_2021.csv')

    resultados = {
        'circ66.json': mapa_de_las_66(filas),
        'duelos246.json': duelos(listas),
        'resta_sin_inc.json': sin_consejeros_en_ejercicio(listas, incumbentes),
        'los98.json': electos_que_no_iban_primeros(filas),
        'los14.json': los_que_ganaron_sin_ventaja(filas, incumbentes),
    }
    esperado = {'circ66.json': 16, 'duelos246.json': 246, 'resta_sin_inc.json': 351,
                'los98.json': 98, 'los14.json': 14}

    for nombre, datos in resultados.items():
        escribir(nombre, datos)
        n = len(datos)
        marca = 'ok' if n == esperado[nombre] else f'OJO: se esperaban {esperado[nombre]}'
        print(f'{nombre:18s} {n:4d} {marca}')

    circ = sum(len(r['c']) for r in resultados['circ66.json'])
    cupos = sum(c['e'] for r in resultados['circ66.json'] for c in r['c'])
    azul = sum(1 for d in resultados['duelos246.json'] if d['g'] == 'azul')
    gana = sum(1 for d in resultados['resta_sin_inc.json'] if d['g'] == 'gana')
    print(f'\ncircunscripciones {circ} (66)   consejeros {cupos} (302)')
    print(f'duelos que gana el lugar {azul} (161)   listas que gana el primero {gana} (232)')
