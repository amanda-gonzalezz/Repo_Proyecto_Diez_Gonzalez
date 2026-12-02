# -*- coding: utf-8 -*-
"""
vis_04 — "En qué porcentaje de las listas de cada región ganó el que iba primero"
Primero en la lista, primero en el cargo · COM-208 · Fernanda Diez y Amanda González

Qué hace este script, en orden:
  1. Lee la base limpia de candidaturas a consejero regional 2024.
  2. Arma una fila por lista y se queda con las listas de tres o más nombres.
  3. Calcula, por región, en qué porcentaje de esas listas el candidato más
     votado era el que iba primero en la papeleta, y cuánto daría el azar.
  4. Dibuja el gráfico con Altair y lo guarda como vis_04.json (la
     especificación Vega-Lite que carga el sitio) y como vis_04.png.

Para correrlo en Google Colab:
    !pip install -q altair vl-convert-python
    (y subir base_core_2024_posicion_y_gasto.csv)
"""

import pandas as pd
import altair as alt

BASE = "base_core_2024_posicion_y_gasto.csv"
SALIDA_TABLA = "vis_04_regiones.csv"
SALIDA_SPEC = "vis_04.json"
SALIDA_PNG = "vis_04.png"

# Paleta del reportaje
AZUL = "#2340D8"
TINTA = "#14110F"
PAPEL = "#F2EFE6"
LETRA = "Inter, system-ui, sans-serif"

# Las regiones van de norte a sur, no alfabéticas ni por tamaño: el lector
# recorre el país como lo recorrería en un mapa.
NORTE_A_SUR = [
    "Arica y Parinacota", "Tarapacá", "Antofagasta", "Atacama", "Coquimbo",
    "Valparaíso", "Metropolitana", "O'Higgins", "Maule", "Ñuble", "Biobío",
    "La Araucanía", "Los Ríos", "Los Lagos", "Aysén", "Magallanes",
]

CORTO = {
    "REGIÓN DE ARICA Y PARINACOTA": "Arica y Parinacota",
    "REGIÓN DE TARAPACÁ": "Tarapacá",
    "REGIÓN DE ANTOFAGASTA": "Antofagasta",
    "REGIÓN DE ATACAMA": "Atacama",
    "REGIÓN DE COQUIMBO": "Coquimbo",
    "REGIÓN DE VALPARAÍSO": "Valparaíso",
    "REGIÓN METROPOLITANA DE SANTIAGO": "Metropolitana",
    "REGIÓN DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS": "O'Higgins",
    "REGIÓN DEL MAULE": "Maule",
    "REGIÓN DE ÑUBLE": "Ñuble",
    "REGIÓN DEL BIOBÍO": "Biobío",
    "REGIÓN DE LA ARAUCANÍA": "La Araucanía",
    "REGIÓN DE LOS RÍOS": "Los Ríos",
    "REGIÓN DE LOS LAGOS": "Los Lagos",
    "REGIÓN DE AYSÉN DEL GENERAL CARLOS IBÁÑEZ DEL CAMPO": "Aysén",
    "REGIÓN DE MAGALLANES Y DE LA ANTÁRTICA CHILENA": "Magallanes",
}


def armar_tabla(ruta=BASE):
    """Una fila por región, con el porcentaje observado y el que daría el azar."""
    base = pd.read_csv(ruta)

    # El candidato más votado de cada lista. No hay empates en el primer lugar
    # de ninguna lista de tres o más nombres, así que idxmax no es ambiguo.
    gana = base.loc[base.groupby("id_lista")["votos"].idxmax()]
    gana = gana[["id_lista", "posicion_lista"]].rename(
        columns={"posicion_lista": "posicion_del_mas_votado"}
    )

    listas = (
        base.groupby("id_lista")
        .agg(region=("region", "first"), tamano=("id_candidato", "size"))
        .reset_index()
        .merge(gana, on="id_lista")
    )

    # Nos quedamos con las listas de tres o más nombres. En una lista de dos,
    # el primero gana la mitad de las veces por puro azar y el porcentaje no
    # dice nada; con tres o más, el azar baja y la comparación tiene sentido.
    listas = listas[listas["tamano"] >= 3].copy()
    listas["gano_el_primero"] = listas["posicion_del_mas_votado"] == 1

    # Lo que daría el azar en cada lista es 1 dividido por su tamaño: si los
    # votos se repartieran sin que el lugar influyera, el primero sería el más
    # votado una de cada tamaño veces.
    listas["azar_lista"] = 1 / listas["tamano"]

    tabla = (
        listas.groupby("region")
        .agg(
            listas=("id_lista", "size"),
            gano_el_primero=("gano_el_primero", "sum"),
            azar=("azar_lista", "mean"),
        )
        .reset_index()
    )
    tabla["pct"] = (100 * tabla["gano_el_primero"] / tabla["listas"]).round(1)
    tabla["azar"] = (100 * tabla["azar"]).round(1)
    tabla["region_corta"] = tabla["region"].map(CORTO)
    tabla["orden_norte_sur"] = tabla["region_corta"].map(
        {r: i + 1 for i, r in enumerate(NORTE_A_SUR)}
    )
    tabla = tabla.sort_values("orden_norte_sur").reset_index(drop=True)
    return tabla[["region", "listas", "gano_el_primero", "azar", "pct",
                  "region_corta", "orden_norte_sur"]]


def dibujar(tabla):
    """Tres capas: la barra observada, la marca del azar y la cifra al lado."""
    ejes = dict(
        x=alt.X(
            "pct:Q",
            title="% de listas donde el más votado era el que iba primero",
            scale=alt.Scale(domain=[0, 100]),
            axis=alt.Axis(values=[0, 50, 100]),
        ),
        y=alt.Y(
            "region_corta:N",
            title=None,
            sort=NORTE_A_SUR,
            axis=alt.Axis(labelFontSize=11, labelFontWeight=600,
                          labelPadding=8, domain=False, ticks=False),
        ),
    )
    globo = [
        alt.Tooltip("region_corta:N", title="Región"),
        alt.Tooltip("pct:Q", title="Gana el primero", format=".1f"),
        alt.Tooltip("azar:Q", title="Daría el azar", format=".1f"),
        alt.Tooltip("listas:Q", title="Listas de 3 o más"),
    ]

    barras = alt.Chart(tabla).mark_bar(
        size=24, cornerRadiusEnd=2, color=AZUL
    ).encode(tooltip=globo, **ejes)

    # La marca negra es el porcentaje que daría el azar en esa región. La
    # distancia entre la marca y el fin de la barra es el efecto del lugar.
    azar = alt.Chart(tabla).mark_tick(
        thickness=3, size=28, color=TINTA
    ).encode(
        x=alt.X("azar:Q", title="% de listas donde el más votado era el que iba primero",
                scale=alt.Scale(domain=[0, 100])),
        y=ejes["y"], tooltip=globo,
    )

    cifra = alt.Chart(tabla).mark_text(
        dx=7, align="left", font=LETRA, fontSize=11, color=TINTA, fontWeight=700
    ).encode(text=alt.Text("pct:Q", format=".0f"), tooltip=globo, **ejes)

    return (
        (barras + azar + cifra)
        .properties(width="container", height=620)
        .configure_view(strokeWidth=0)
        .configure_axis(
            labelFont=LETRA, titleFont=LETRA, labelColor=TINTA, titleColor=TINTA,
            labelFontSize=11, titleFontSize=10.5, titleFontWeight=600,
            domainColor=TINTA, tickColor=TINTA, grid=False,
            labelPadding=6, titlePadding=14,
        )
        .configure_legend(
            labelFont=LETRA, titleFont=LETRA, labelColor=TINTA, titleColor=TINTA,
            labelFontSize=11, titleFontSize=10.5, symbolType="circle",
            orient="top", direction="horizontal", title=None, offset=8,
        )
        .configure(background=PAPEL)
    )


if __name__ == "__main__":
    tabla = armar_tabla()
    tabla.to_csv(SALIDA_TABLA, index=False)

    grafico = dibujar(tabla)
    grafico.save(SALIDA_SPEC)
    grafico.save(SALIDA_PNG, scale_factor=2)

    print("Listas de tres o más nombres:", int(tabla["listas"].sum()))
    print("Las ganó el que iba primero:  ", int(tabla["gano_el_primero"].sum()))
    print("Promedio nacional:            ",
          round(100 * tabla["gano_el_primero"].sum() / tabla["listas"].sum(), 1), "%")
    print("\nArchivos escritos:", SALIDA_TABLA, SALIDA_SPEC, SALIDA_PNG)
