# -*- coding: utf-8 -*-
"""
vis_05 — "Lo que daría el azar contra lo que pasó"
Primero en la lista, primero en el cargo · COM-208 · Fernanda Diez y Amanda González

La comparación central del reportaje, en dos barras.

  - Si el orden no influyera, el primero sería el más votado en el 23,7 % de las
    listas. Ese número no es un 50 % ni un 33 %: se calcula lista por lista como
    1 dividido por su tamaño, y después se promedia.
  - Lo que pasó: el primero fue el más votado en el 69,4 % de las listas.

La línea negra vertical marca el valor del azar sobre las dos barras, para que
la diferencia se lea como distancia y no como dos números sueltos.

Para correrlo en Google Colab:
    !pip install -q altair vl-convert-python
"""

import pandas as pd
import altair as alt

BASE = "base_core_2024_posicion_y_gasto.csv"
SALIDA_TABLA = "vis_05_regla.csv"
SALIDA_SPEC = "vis_05_regla.json"
SALIDA_PNG = "vis_05_regla.png"

AZUL = "#2340D8"
GRIS = "#A8A29A"
TINTA = "#14110F"
PAPEL = "#F2EFE6"
LETRA = "Inter, system-ui, sans-serif"

ORDEN = ["Si el orden no influyera", "Lo que pasó"]


def armar_tabla(ruta=BASE):
    """Dos filas: el porcentaje que daría el azar y el que ocurrió."""
    base = pd.read_csv(ruta)

    gana = base.loc[base.groupby("id_lista")["votos"].idxmax()]
    gana = gana[["id_lista", "posicion_lista"]].rename(
        columns={"posicion_lista": "posicion_del_mas_votado"}
    )
    listas = (
        base.groupby("id_lista")
        .agg(tamano=("id_candidato", "size"))
        .reset_index()
        .merge(gana, on="id_lista")
    )
    listas = listas[listas["tamano"] >= 3]

    total = len(listas)
    con_primero = int((listas["posicion_del_mas_votado"] == 1).sum())
    pct_azar = round(100 * (1 / listas["tamano"]).mean(), 1)
    pct_real = round(100 * con_primero / total, 1)

    # Cuántas listas corresponden a cada porcentaje, para el rótulo
    listas_azar = round(total * pct_azar / 100)

    return pd.DataFrame({
        "caso": ORDEN,
        "pct": [pct_azar, pct_real],
        "listas": [listas_azar, con_primero],
        "total": [total, total],
    })


def dibujar(tabla):
    azar = float(tabla.loc[tabla["caso"] == ORDEN[0], "pct"].iloc[0])

    ejes = dict(
        x=alt.X("pct:Q",
                title="% de las 435 listas donde el más votado era el que iba primero",
                scale=alt.Scale(domain=[0, 100]),
                axis=alt.Axis(values=[0, 25, 50, 75, 100])),
        y=alt.Y("caso:N", title=None, sort=ORDEN,
                axis=alt.Axis(labelFontSize=12, labelFontWeight=600,
                              labelPadding=10, domain=False, ticks=False)),
    )
    globo = [
        alt.Tooltip("caso:N", title=""),
        alt.Tooltip("pct:Q", title="Porcentaje", format=".1f"),
        alt.Tooltip("listas:Q", title="Listas"),
        alt.Tooltip("total:Q", title="De un total de"),
    ]

    barras = alt.Chart(tabla).mark_bar(size=42).encode(
        color=alt.Color("caso:N", sort=ORDEN, legend=None,
                        scale=alt.Scale(domain=ORDEN, range=[GRIS, AZUL])),
        tooltip=globo, **ejes,
    )

    cifra = alt.Chart(tabla).mark_text(
        dx=9, align="left", font=LETRA, fontSize=15, fontWeight=700, color=TINTA
    ).encode(text=alt.Text("pct:Q", format=".1f"), tooltip=globo, **ejes)

    corte = alt.Chart(pd.DataFrame({"x": [azar]})).mark_rule(
        color=TINTA, strokeWidth=2, strokeDash=[4, 3]
    ).encode(x=alt.X("x:Q", scale=alt.Scale(domain=[0, 100]), title=None))

    return (
        (barras + corte + cifra)
        .properties(width=620, height=150)
        .configure_view(strokeWidth=0)
        .configure_axis(labelFont=LETRA, titleFont=LETRA, labelColor=TINTA,
                        titleColor=TINTA, labelFontSize=11, titleFontSize=10.5,
                        titleFontWeight=600, domainColor=TINTA, tickColor=TINTA,
                        grid=False, labelPadding=6, titlePadding=14)
        .configure(background=PAPEL)
    )


if __name__ == "__main__":
    tabla = armar_tabla()
    tabla.to_csv(SALIDA_TABLA, index=False)

    grafico = dibujar(tabla)
    grafico.save(SALIDA_SPEC)
    grafico.save(SALIDA_PNG, scale_factor=2)

    print(tabla.to_string(index=False))
    print("\nArchivos escritos:", SALIDA_TABLA, SALIDA_SPEC, SALIDA_PNG)
