"""Recalcula desde la base todas las cifras que aparecen en el texto del reportaje
y las compara con datos/cifras.json.

Sirve para que cualquiera, nosotras incluidas, pueda comprobar de una sola pasada
que ningún número del sitio quedó viejo después de corregir la base.

Se corre desde la carpeta base_datos:

    cd visualizaciones/base_datos
    python3 ../codigo/verificar_cifras.py

Termina con código 0 si todo calza y con 1 si algo no.
"""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from generar_datos_del_sitio import (  # noqa: E402
    ENTRADA,
    armar_incumbentes,
    es_incumbente,
    leer_base,
    mas_votado,
    por_lista,
)


def redondear(x, d=1):
    return round(x, d)


def calcular():
    filas = leer_base(ENTRADA / 'base_core_2024_posicion_y_gasto.csv')
    incumbentes = armar_incumbentes(ENTRADA / 'electos_core_2021.csv')
    listas = por_lista(filas)
    for cand in listas.values():
        cand.sort(key=lambda f: f['posicion_lista'])

    muestra = [c for c in listas.values() if len(c) >= 3]
    dos = [c for c in listas.values() if len(c) == 2]
    uno = [c for c in listas.values() if len(c) == 1]

    def gana_el_primero(cand):
        return mas_votado(cand)['posicion_lista'] == 1

    def es_inc(fila):
        return es_incumbente(fila, incumbentes)

    electos = [f for f in filas if f['electo']]
    no_primeros = [f for f in electos if f['posicion_lista'] != 1]
    atras = [f for f in no_primeros if f['posicion_lista'] >= 4]

    # el duelo del capítulo 5 es cara a cara: el del lugar 1 contra el que más gastó
    duelos = [c for c in muestra if not c[0]['mayor_gasto_lista']]
    mismo = [c for c in muestra if c[0]['mayor_gasto_lista']]
    gana_lugar = 0
    for cand in duelos:
        gastador = next(f for f in cand if f['mayor_gasto_lista'])
        if cand[0]['votos'] > gastador['votos']:
            gana_lugar += 1

    en_muestra = [f for c in muestra for f in c]
    incs = [f for f in en_muestra if es_inc(f)]
    noincs = [f for f in en_muestra if not es_inc(f)]
    encabeza_inc = [c for c in muestra if es_inc(c[0])]
    sin_inc = [c for c in muestra if not es_inc(c[0])]

    azar = sum(1 / len(c) for c in muestra) / len(muestra) * 100
    gano_primero = sum(1 for c in muestra if gana_el_primero(c))

    por_circ = Counter(f['circunscripcion'] for f in filas)
    anto = [f for f in filas if f['circunscripcion'].upper().startswith('ANTOFAGASTA')]
    rm = [c for c in muestra if 'METROPOLITANA' in c[0]['region'].upper()]
    cero = [f for f in filas if float(f['gasto_total_declarado'] or 0) == 0]

    c = {
        'candidaturas_total': len(filas),
        'circunscripciones': len(por_circ),
        'papeletas_total': len(por_circ),
        'nombres_promedio': round(sum(por_circ.values()) / len(por_circ)),
        'nombres_max': max(por_circ.values()),
        'anto_candidatos': len(anto),
        'anto_listas': len({f['id_lista'] for f in anto}),
        'anto_cupos': sum(1 for f in anto if f['electo']),

        'listas_total': len(listas),
        'listas_un_nombre': len(uno),
        'listas_dos_nombres': len(dos),
        'muestra_listas': len(muestra),
        'muestra_candidaturas': sum(len(c) for c in muestra),
        'inc_primeros_total': len(muestra),

        'listas_donde_gano_el_primero': gano_primero,
        'pct_listas_donde_gano_el_primero': redondear(gano_primero / len(muestra) * 100),
        'pct_esperado_por_azar': redondear(azar),
        'listas_esperadas_azar': round(azar / 100 * len(muestra)),
        'listas_de_mas': gano_primero - round(azar / 100 * len(muestra)),

        'dos_gana_primero': sum(1 for c in dos if gana_el_primero(c)),
        'dos_pct_primero': redondear(sum(1 for c in dos if gana_el_primero(c)) / len(dos) * 100),

        'electos_total': len(electos),
        'electos_primeros': len(electos) - len(no_primeros),
        'electos_no_primeros': len(no_primeros),
        'electos_2021': len(incumbentes[0]),

        'pct_votos_primero': redondear(sum(float(c[0]['pct_votos_lista']) for c in muestra) / len(muestra)),
        'pct_votos_segundo': redondear(sum(float(c[1]['pct_votos_lista']) for c in muestra) / len(muestra)),

        'duelos': len(duelos),
        'duelos_mismo': len(mismo),
        'duelos_gana_primero': gana_lugar,
        'duelos_gana_plata': len(duelos) - gana_lugar,

        'inc_personas': len(incs),
        'noinc_personas': len(noincs),
        'inc_arriba_pct': redondear(sum(1 for f in incs if f['posicion_lista'] == 1) / len(incs) * 100),
        'noinc_arriba_pct': redondear(sum(1 for f in noincs if f['posicion_lista'] == 1) / len(noincs) * 100),
        'inc_encabeza_listas': len(encabeza_inc),
        'inc_encabeza_gana': sum(1 for c in encabeza_inc if gana_el_primero(c)),
        'inc_encabeza_gana_pct': redondear(
            sum(1 for c in encabeza_inc if gana_el_primero(c)) / len(encabeza_inc) * 100),
        'sin_inc_listas': len(sin_inc),
        'sin_inc_gana': sum(1 for c in sin_inc if gana_el_primero(c)),
        'sin_inc_pierde': len(sin_inc) - sum(1 for c in sin_inc if gana_el_primero(c)),
        'sin_inc_pct': redondear(sum(1 for c in sin_inc if gana_el_primero(c)) / len(sin_inc) * 100),
        'sin_inc_azar_pct': redondear(sum(1 / len(c) for c in sin_inc) / len(sin_inc) * 100),

        'no1_mayor_gasto': sum(1 for f in no_primeros if f['mayor_gasto_lista']),
        'no1_raros': sum(1 for f in atras if not f['mayor_gasto_lista'] and not es_inc(f)),
        'no_declara_gasto': len(cero),

        'rm_listas': len(rm),
        'rm_gano_primero': sum(1 for c in rm if gana_el_primero(c)),
    }
    c['dos_pct_segundo'] = redondear(100 - c['dos_pct_primero'])

    # las cifras del embudo del capítulo 7, que van escritas en el texto
    aparte = {
        'cap7_de_segundo_o_tercero': len(no_primeros) - len(atras),
        'cap7_cuarto_o_mas_atras': len(atras),
        'cap7_atras_mayor_gasto': sum(1 for f in atras if f['mayor_gasto_lista']),
        'cap7_atras_incumbentes': sum(1 for f in atras if es_inc(f)),
        'cap7_atras_ambos': sum(1 for f in atras if f['mayor_gasto_lista'] and es_inc(f)),
        'cap7_ultimos_de_su_lista': sum(
            1 for f in atras
            if not f['mayor_gasto_lista'] and not es_inc(f)
            and f['posicion_lista'] == f['tamano_lista']),
        'cap7_electos_por_lugar': dict(sorted(
            Counter(f['posicion_lista'] for f in no_primeros).items())),
        'cap7_ceros_por_cuenta': dict(Counter(f['estado_cuenta_auditoria'] for f in cero)),
        'cap4_tamanos_de_lista': dict(sorted(Counter(len(c) for c in muestra).items())),
    }
    return c, aparte


def main():
    calculadas, aparte = calcular()
    publicadas = json.loads((ENTRADA / 'cifras.json').read_text(encoding='utf-8'))

    fallas = []
    for clave in sorted(calculadas):
        mio = calculadas[clave]
        suyo = publicadas.get(clave)
        if suyo is None:
            fallas.append(f'{clave}: no está en cifras.json (calculado {mio})')
            continue
        igual = abs(suyo - mio) < 0.051 if isinstance(mio, float) else suyo == mio
        if not igual:
            fallas.append(f'{clave}: cifras.json dice {suyo} y la base da {mio}')

    print(f'Cifras del texto comprobadas contra la base: {len(calculadas)}')
    print()
    print('Cifras que van escritas en el texto y no salen de cifras.json:')
    for k, v in aparte.items():
        print(f'  {k:30} {v}')
    print()
    if fallas:
        print(f'NO CALZAN {len(fallas)}:')
        for f in fallas:
            print('  -', f)
        return 1
    print('Todas calzan.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
