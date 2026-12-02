# -*- coding: utf-8 -*-
"""
vis_06 — "Las 246 listas donde el primero no era el que más gastó"
Primero en la lista, primero en el cargo · COM-208 · Fernanda Diez y Amanda González

Un gráfico de unidades: un cuadrado por lista, no una barra que las resume.

En 246 de las 435 listas de tres nombres o más, el que iba primero y el que más
gastó son dos personas distintas. En cada una de esas listas se enfrentan el
lugar y la plata, en igualdad de condiciones: misma circunscripción, mismo
pacto, mismos votantes, mismo día. El cuadrado es azul si ganó el que iba
primero y verde si ganó el que más gastó.

Quedan 161 azules y 85 verdes.

Los cuadrados van ordenados por color, no por región, para que los dos grupos
se vean como dos bloques y la proporción se lea de un vistazo.

Para correrlo en Google Colab:
    !pip install -q altair vl-convert-python
"""

import pandas as pd
import altair as alt

BASE = "base_core_2024_posicion_y_gasto.csv"
SALIDA_TABLA = "vis_06_duelos.csv"
SALIDA_SPEC = "vis_06_duelos.json"
SALIDA_PNG = "vis_06_duelos.png"

AZUL = "#2340D8"
VERDE = "#1E8C5A"
TINTA = "#14110F"
PAPEL = "#F2EFE6"
LETRA = "Inter, system-ui, sans-serif"

POR_FILA = 22  # cuadrados por fila de la rejilla
GANA_LUGAR = "Ganó el que iba primero"
GANA_PLATA = "Ganó el que más gastó"
ORDEN = [GANA_LUGAR, GANA_PLATA]


def armar_tabla(ruta=BASE):
    """Una fila por duelo, con quién ganó y su posición en la rejilla."""
    base = pd.read_csv(ruta)

    tamanos = base.groupby("id_lista")["id_candidato"].size()
    de_tres = tamanos[tamanos >= 3].index
    b3 = base[base["id_lista"].isin(de_tres)]

    primero = b3[b3["posicion_lista"] == 1].set_index("id_lista")
    gastador = b3[b3["mayor_gasto_lista"] == 1].set_index("id_lista")

    # Solo las listas donde son dos personas distintas: ahí hay duelo
    juntas = primero.join(gastador, lsuffix="_pri", rsuffix="_pla", how="inner")
    duelos = juntas[juntas["id_candidato_pri"] != juntas["id_candidato_pla"]].copy()

    duelos["gana"] = (duelos["votos_pri"] > duelos["votos_pla"]).map(
        {True: GANA_LUGAR, False: GANA_PLATA}
    )
    tabla = pd.DataFrame({
        "circunscripcion": duelos["circunscripcion_pri"].values,
        "lista": duelos["letra_lista_pri"].values,
        "gana": duelos["gana"].values,
        "nombre_primero": duelos["nombre_candidato_pri"].values,
        "votos_primero": duelos["votos_pri"].values,
        "nombre_mas_gasto": duelos["nombre_candidato_pla"].values,
        "votos_mas_gasto": duelos["votos_pla"].values,
    })

    # Ordenar por color para que los dos grupos se vean como dos bloques
    tabla["orden_color"] = tabla["gana"].map({GANA_LUGAR: 0, GANA_PLATA: 1})
    tabla = tabla.sort_values(["orden_color", "circunscripcion"]).reset_index(drop=True)
    tabla["n"] = range(len(tabla))
    tabla["fila"] = tabla["n"] // POR_FILA
    tabla["columna"] = tabla["n"] % POR_FILA
    return tabla.drop(columns=["orden_color"])


def dibujar(tabla):
    filas = int(tabla["fila"].max()) + 1
    return (
        alt.Chart(tabla)
        .mark_square(size=230, stroke=TINTA, strokeWidth=1)
        .encode(
            x=alt.X("columna:O", title=None, axis=None),
            y=alt.Y("fila:O", title=None, axis=None),
            color=alt.Color(
                "gana:N", title=None, sort=ORDEN,
                scale=alt.Scale(domain=ORDEN, range=[AZUL, VERDE]),
                legend=alt.Legend(orient="bottom", direction="horizontal",
                                  symbolType="square", labelFontSize=12,
                                  labelFont=LETRA, labelColor=TINTA, offset=14),
            ),
            tooltip=[
                alt.Tooltip("circunscripcion:N", title="Circunscripción"),
                alt.Tooltip("lista:N", title="Lista"),
                alt.Tooltip("gana:N", title="Ganó"),
                alt.Tooltip("nombre_primero:N", title="Iba primero"),
                alt.Tooltip("votos_primero:Q", title="Sus votos", format=","),
                alt.Tooltip("nombre_mas_gasto:N", title="Más gastó"),
                alt.Tooltip("votos_mas_gasto:Q", title="Sus votos", format=","),
            ],
        )
        .properties(width=POR_FILA * 26, height=filas * 26)
        .configure_view(strokeWidth=0)
        .configure(background=PAPEL)
    )


if __name__ == "__main__":
    tabla = armar_tabla()
    tabla.to_csv(SALIDA_TABLA, index=False)

    grafico = dibujar(tabla)
    grafico.save(SALIDA_SPEC)
    grafico.save(SALIDA_PNG, scale_factor=2)

    print("Duelos:", len(tabla), " (esperado: 246)")
    print(tabla["gana"].value_counts().to_string())
    print("\nArchivos escritos:", SALIDA_TABLA, SALIDA_SPEC, SALIDA_PNG)
