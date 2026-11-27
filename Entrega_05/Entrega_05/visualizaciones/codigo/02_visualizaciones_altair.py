# -*- coding: utf-8 -*-
"""
02_visualizaciones_altair.py
Proyecto: "Primero en la lista" (COM-208, Entrega 05)
Fernanda Diez y Amanda Gonzalez

Las cuatro visualizaciones de la webstory, hechas con Altair.

Como funciona el flujo:
  1. 01_preparar_datos.py genera un CSV por visualizacion.
  2. Este script lee esos CSV y arma los graficos.
  3. Cada grafico se guarda como vis_0X.json: la especificacion Vega-Lite que la
     webstory carga con vega-embed (es el mismo formato que genera chart.save()).
     Asi el sitio y el codigo nunca se desincronizan: si cambiamos un grafico aca,
     corremos el script y el sitio se actualiza solo.
  4. Las imagenes de ../imagenes/ se exportan desde el grafico ya publicado, con el
     boton "..." que vega-embed pone arriba a la derecha de cada grafico (Save as PNG).

Para correrlo en Colab:
    !pip install altair
    python 02_visualizaciones_altair.py
"""
import collections
import csv

import altair as alt

# Los graficos leen los CSV por URL relativa, igual que en la webstory publicada.
# Asi el JSON exportado sirve directo en el sitio sin tener los datos incrustados.
RUTA_WEB  = 'datos/'                     # ruta que usa la webstory
SALIDA_JSON = '../../../docs/datos/'     # carpeta publicada en GitHub Pages

# ---------------------------------------------------------------- IDENTIDAD VISUAL
PAPEL    = '#F2EFE6'   # fondo, el papel de la papeleta
TINTA    = '#14110F'   # textos y ejes
AZUL     = '#2340D8'   # el orden: quien va primero en la lista
GRIS     = '#A8A29A'   # el resto de la lista
VERDE    = '#1E8C5A'   # la plata: gasto de campana
AMARILLO = '#F5DF4D'   # destacados
# Una sola tipografia adentro de los graficos: la jerarquia la da el peso, no la
# familia. Archivo Black se usa en los titulares de la pagina, no en los graficos.
TIPO_T   = 'Inter, system-ui, sans-serif'         # titulos de grafico (en negrita)
TIPO_E   = 'Inter, system-ui, sans-serif'         # etiquetas

def estilo(chart):
    """Aplica la identidad visual del proyecto a cualquier grafico."""
    return (chart
        .configure_view(strokeWidth=0)
        .configure_axis(labelFont=TIPO_E, titleFont=TIPO_E, labelColor=TINTA, titleColor=TINTA,
                        labelFontSize=11, titleFontSize=10.5, titleFontWeight=600, labelPadding=6, titlePadding=14,
                        domainColor=TINTA, tickColor=TINTA, grid=False)
        .configure_legend(labelFont=TIPO_E, titleFont=TIPO_E, labelColor=TINTA, titleColor=TINTA,
                          labelFontSize=11, titleFontSize=10.5, symbolType='square', orient='top',
                          direction='horizontal', title=None, offset=8)
        .configure_title(font=TIPO_T, fontSize=14, fontWeight=700, color=TINTA, anchor='start', offset=14)
        .configure_background(PAPEL))

# ================================================================================
# VIS 01 - LA PARTE JUSTA
# Idea: si la lista repartiera sus votos en partes iguales, cada candidatura
# tendria "su parte justa". Comparamos lo que saca cada lugar de la lista con esa marca.
# Interaccion: botones para cambiar el largo de la lista.
# ================================================================================
largo = alt.selection_point(
    name='largo', fields=['grupo'], value=[{'grupo': 'Todas las listas'}],
    bind=alt.binding_radio(
        name='Largo de la lista:  ',
        options=['Todas las listas', 'Listas de 3 o 4 nombres',
                 'Listas de 5 a 7 nombres', 'Listas de 8 o mas nombres'],
        labels=['Todas  ', '3 o 4 nombres  ', '5 a 7 nombres  ', '8 o más nombres  ']))

datos01 = alt.Chart(RUTA_WEB + 'vis_01_parte_justa.csv')

ejeX = alt.X('posicion_etq:N', title='Lugar que ocupa en la lista', sort=None,
             axis=alt.Axis(labelAngle=0, labelFontSize=11, labelFontWeight=600))
TITULO_Y1 = '% de los votos de su lista'
ejeY = alt.Y('pct_votos:Q', title=TITULO_Y1, scale=alt.Scale(domain=[0, 50]))

# el parametro se declara una sola vez, en esta capa; las otras capas solo filtran
barras = datos01.mark_bar(size=38, cornerRadiusEnd=2).add_params(largo).transform_filter(largo).encode(
    x=ejeX, y=ejeY,
    color=alt.condition("datum.posicion == 1", alt.value(AZUL), alt.value(GRIS)),
    tooltip=[alt.Tooltip('posicion_etq:N', title='Lugar en la lista'),
             alt.Tooltip('pct_votos:Q', title='% de votos de la lista', format='.1f'),
             alt.Tooltip('parte_justa:Q', title='Su parte justa seria', format='.1f'),
             alt.Tooltip('veces_parte_justa:Q', title='Veces su parte justa', format='.2f'),
             alt.Tooltip('candidaturas:Q', title='Candidaturas')])

# la marca de "parte justa": lo que le tocaria a cada uno si todos sacaran lo mismo
# ojo: si cada capa pone un titulo distinto en el eje Y, Altair los junta y queda
# "% de los votos..., parte_justa". Por eso repetimos el mismo titulo en todas las capas.
marca = datos01.mark_tick(thickness=3, size=52, color=TINTA).transform_filter(largo).encode(
    x=ejeX, y=alt.Y('parte_justa:Q', title=TITULO_Y1))

cifra = datos01.mark_text(dy=-9, font=TIPO_T, fontSize=13, color=TINTA).transform_filter(largo).encode(
    x=ejeX, y=ejeY, text=alt.Text('pct_votos:Q', format='.0f'))

vis01 = (barras + marca + cifra).properties(
    width='container', height=320,
    title='Qué parte de los votos de su lista obtiene cada lugar')

# ================================================================================
# VIS 02 - EL DUELO
# Idea: en las 246 listas donde el partido NO puso primero al que mas gasto,
# cada lista es un cuadrado. Azul si gano el que iba primero, verde si gano el
# que mas gasto. Se cuenta con la vista: no hay ejes ni escalas que entender.
# ================================================================================
base02 = (alt.Chart(RUTA_WEB + 'vis_02_margen.csv')
    .transform_window(i='row_number()', sort=[alt.SortField('margen', order='descending')])
    .transform_calculate(col='(datum.i - 1) % 22', fila='floor((datum.i - 1) / 22)'))

TT2 = [alt.Tooltip('circunscripcion:N', title='Circunscripción'),
       alt.Tooltip('pacto:N', title='Lista'),
       alt.Tooltip('nombre_pos1:N', title='1° de la lista'),
       alt.Tooltip('nombre_plata:N', title='El que más gastó'),
       alt.Tooltip('margen:Q', title='Diferencia en puntos', format='+.1f'),
       alt.Tooltip('gana:N', title='Ganó')]

# El resultado (161 a 85) va en la leyenda, para que el grafico se explique solo
# y el texto no tenga que repetir los numeros. Los conteos salen del CSV: nunca
# se escriben a mano, asi no se pueden desincronizar de los datos.
with open(SALIDA_JSON + 'vis_02_margen.csv', encoding='utf-8') as _f:
    _cuenta = collections.Counter(fila['gana'] for fila in csv.DictReader(_f))
N_ORDEN = _cuenta['El que iba primero']
N_PLATA = _cuenta['El que más gastó']

LEYENDA2 = alt.Legend(labelExpr=(
    "datum.label === 'El que iba primero'"
    f" ? 'Ganó el que iba primero: {N_ORDEN} listas'"
    f" : 'Ganó el que más gastó: {N_PLATA} listas'"))

vis02 = base02.mark_square(size=330, stroke=PAPEL, strokeWidth=2).encode(
    x=alt.X('col:Q', axis=None, scale=alt.Scale(domain=[-0.6, 21.6], nice=False)),
    y=alt.Y('fila:Q', axis=None, scale=alt.Scale(domain=[11.6, -0.6], nice=False)),
    color=alt.Color('gana:N', legend=LEYENDA2, scale=alt.Scale(
        domain=['El que iba primero', 'El que más gastó'], range=[AZUL, VERDE])),
    tooltip=TT2).properties(
    width='container', height=330,
    title='Quién ganó en las 246 listas donde el primero no era quien más gastó')

# ================================================================================
# VIS 03 - ORDEN CONTRA PLATA
# Idea: partimos las 2.091 candidaturas en cinco tramos segun que parte del gasto
# de su lista financiaron, y dentro de cada tramo comparamos a los que iban
# primeros con los que iban mas atras. Si la plata explicara todo, las dos barras
# de cada tramo deberian medir lo mismo.
# ================================================================================
TRAMOS = ['0 a 10%', '10 a 20%', '20 a 30%', '30 a 50%', 'más de 50%']
base03 = alt.Chart(RUTA_WEB + 'vis_03_tramos.csv')
EJE_Y3 = alt.Y('pct:Q', title='% de los votos de su lista (promedio)',
               scale=alt.Scale(domain=[0, 60]))
TT3 = [alt.Tooltip('tramo:N', title='Gasto'),
       alt.Tooltip('grupo:N', title='Grupo'),
       alt.Tooltip('pct:Q', title='% de los votos de su lista', format='.1f'),
       alt.Tooltip('candidaturas:Q', title='Candidaturas')]

barras03 = base03.mark_bar(cornerRadiusEnd=2).encode(
    y=EJE_Y3,
    color=alt.Color('grupo:N', title=None, scale=alt.Scale(
        domain=['Va primero en su lista', 'Va más atrás'], range=[AZUL, GRIS])),
    tooltip=TT3)
cifras03 = base03.mark_text(dy=-7, font=TIPO_T, fontWeight=700, fontSize=11, color=TINTA).encode(
    y=EJE_Y3, text=alt.Text('pct:Q', format='.0f'))

vis03 = (barras03 + cifras03).encode(
    x=alt.X('tramo:N', title='Cuánto puso el candidato de la campaña de su lista',
            sort=TRAMOS, axis=alt.Axis(labelAngle=0)),
    xOffset=alt.XOffset('grupo:N', sort=['Va primero en su lista', 'Va más atrás'])
).properties(width='container', height=320,
             title='Qué parte de los votos de su lista obtiene cada lugar, según cuánto gastó')

# ================================================================================
# VIS 04 - DE ARICA A MAGALLANES
# Idea: Chile es largo y angosto, asi que el grafico tambien. Las 16 regiones
# apiladas de norte a sur, en un formato alto y estrecho: el borde irregular que
# dibujan las franjas se lee como la costa. Cada franja es que tan seguido el
# mas votado de una lista fue justo el que iba primero.
# ================================================================================
base04 = alt.Chart(RUTA_WEB + 'vis_04_regiones.csv')
# El orden es geografico y va fijo, de norte a sur, para que no dependa de como
# venga ordenado el CSV ni de como Vega resuelva el sort.
NORTE_A_SUR = ['Arica y Parinacota', 'Tarapacá', 'Antofagasta', 'Atacama', 'Coquimbo',
               'Valparaíso', 'Metropolitana', "O'Higgins", 'Maule', 'Ñuble', 'Biobío',
               'La Araucanía', 'Los Ríos', 'Los Lagos', 'Aysén', 'Magallanes']
ejeY4 = alt.Y('region_corta:N', title=None, sort=NORTE_A_SUR,
              axis=alt.Axis(labelFontSize=11, labelFontWeight=600, labelPadding=8,
                            domain=False, ticks=False))
TT4 = [alt.Tooltip('region_corta:N', title='Región'),
       alt.Tooltip('listas:Q', title='Listas de 3 o más'),
       alt.Tooltip('gano_el_primero:Q', title='Listas donde ganó el 1°'),
       alt.Tooltip('pct:Q', title='% de las listas', format='.1f'),
       alt.Tooltip('azar:Q', title='Esperado por azar %', format='.1f')]

TITULO_X4 = '% de listas donde el más votado era el que iba primero'
EJE_X4 = alt.X('pct:Q', title=TITULO_X4, scale=alt.Scale(domain=[0, 100]),
               axis=alt.Axis(values=[0, 50, 100]))

# Azul plano, el mismo que marca al primer lugar en los otros tres gráficos.
# El degradado anterior repetía en color lo que el largo de la barra ya dice.
franjas = base04.mark_bar(size=24, cornerRadiusEnd=2, color=AZUL).encode(
    x=EJE_X4, y=ejeY4, tooltip=TT4)
marca4 = base04.mark_tick(thickness=3, size=28, color=TINTA).encode(
    x=alt.X('azar:Q', title=TITULO_X4), y=ejeY4, tooltip=TT4)
cifra4 = base04.mark_text(dx=7, align='left', font=TIPO_T, fontWeight=700, fontSize=11, color=TINTA).encode(
    x=EJE_X4, y=ejeY4, text=alt.Text('pct:Q', format='.0f'))

vis04 = (franjas + marca4 + cifra4).properties(
    width='container', height=720,
    title='En qué porcentaje de las listas de cada región ganó el que iba primero')

# ================================================================================
# VIS 05 - EL CONTROL POR CARGO PREVIO
# Idea: los partidos ponen arriba a los consejeros en ejercicio seis veces mas
# seguido que en cualquier otro lugar de la lista, asi que habia que comprobar
# que el patron no fuera solo eso. Las tres barras muestran el mismo porcentaje
# medido sobre tres grupos de listas, contra la misma raya del azar.
# ================================================================================
base05 = alt.Chart(RUTA_WEB + 'vis_05_cargo_previo.csv')
ORDEN05 = ['Todas las listas', 'Las que encabeza un consejero', 'Las que no']
ejeY5 = alt.Y('grupo:N', title=None, sort=ORDEN05,
              axis=alt.Axis(labelFontSize=11, labelFontWeight=600, labelPadding=8,
                            labelLimit=220, domain=False, ticks=False))
TT5 = [alt.Tooltip('grupo:N', title='Grupo'),
       alt.Tooltip('listas:Q', title='Listas de 3 o más'),
       alt.Tooltip('gano_el_primero:Q', title='Listas donde ganó el 1°'),
       alt.Tooltip('pct:Q', title='% de las listas', format='.1f'),
       alt.Tooltip('azar:Q', title='Esperado por azar %', format='.1f')]

TITULO_X5 = '% de listas donde el más votado era el que iba primero'
EJE_X5 = alt.X('pct:Q', title=TITULO_X5, scale=alt.Scale(domain=[0, 100]),
               axis=alt.Axis(values=[0, 50, 100]))

barras5 = base05.mark_bar(size=34, cornerRadiusEnd=2, color=AZUL).encode(
    x=EJE_X5, y=ejeY5, tooltip=TT5)
marca5 = base05.mark_tick(thickness=3, size=38, color=TINTA).encode(
    x=alt.X('azar:Q', title=TITULO_X5), y=ejeY5, tooltip=TT5)
cifra5 = base05.mark_text(dx=7, align='left', font=TIPO_T, fontWeight=700, fontSize=11, color=TINTA).encode(
    x=EJE_X5, y=ejeY5, text=alt.Text('pct:Q', format='.0f'))

vis05 = (barras5 + marca5 + cifra5).properties(
    width='container', height=200,
    title='En qué porcentaje de las listas ganó el que iba primero, sacando a los consejeros en ejercicio')

# ================================================================================
# GUARDAR
# ================================================================================
for nombre, grafico in [('vis_01', vis01), ('vis_02', vis02), ('vis_03', vis03),
                        ('vis_04', vis04), ('vis_05', vis05)]:
    estilo(grafico).save(SALIDA_JSON + nombre + '.json')
    print('guardado:', SALIDA_JSON + nombre + '.json')
