# Ficha técnica — `base_core_2024_posicion_y_gasto.csv`

**Proyecto:** Primero en la lista · COM-208 · Fernanda Diez y Amanda González

## Identificación

| | |
|---|---|
| **Nombre** | Base de candidaturas a consejero regional 2024: posición en la papeleta, gasto declarado y resultado |
| **Autoría de la base** | Elaboración propia, a partir de tres fuentes públicas |
| **Unidad de análisis** | Una fila = una candidatura a consejero regional |
| **Cobertura** | Elección de consejeros regionales del 26 y 27 de octubre de 2024, las 66 circunscripciones provinciales del país |
| **Tamaño** | 2.515 filas, 26 columnas |
| **Formato** | CSV, separador coma, codificación UTF-8 |
| **Fecha de construcción** | Octubre de 2026 (cruce y variables derivadas: noviembre de 2026) |
| **Licencia** | Datos públicos por ley. Se pueden reutilizar citando a Servel, BCN y a este proyecto |

## Fuentes y cómo levanta los datos cada una

**1. Resultados electorales — Servel / Biblioteca del Congreso Nacional (SIIT).**
Los votos los cuentan las mesas receptoras de sufragios el mismo día de la elección: cada mesa levanta un acta de escrutinio firmada por sus vocales. Esas actas las revisan los colegios escrutadores provinciales y después el Tribunal Calificador de Elecciones, que proclama a los electos. Lo que publica el Servel, y lo que la BCN ordena por región en su sistema SIIT, es el resultado ya calificado. Es un censo, no una muestra: no hay error muestral ni estimación.

**2. Posición en la papeleta — Servel, Boletín N°4 Final de Candidaturas.**
El Servel inscribe las candidaturas en un Registro Especial y, en audiencia pública, su director sortea el orden de precedencia de las **listas** en la cédula (artículos 23 y 24 de la Ley 18.700). El orden de los **candidatos dentro de cada lista** no se sortea: es el que el partido o pacto declara al inscribir sus candidaturas, y el Servel solo lo sortea si el partido no lo señala (artículo 25). Con ese orden el Servel asigna a cada candidatura un número correlativo impreso y publica el boletín final, que es el documento del que sale nuestra variable de posición.

**3. Gasto de campaña — Servel, Reporte de Ingresos y Gastos Electorales 2024.**
No es una medición: es una **declaración**. Cada candidatura, a través de su administrador electoral, está obligada a rendir cuenta de sus ingresos y gastos ante el Servel dentro de los plazos legales. El Servel audita esas cuentas y las aprueba, las aprueba con observaciones o las rechaza. El archivo publicado consolida las cuatro elecciones de 2024 (alcaldes, concejales, gobernadores y consejeros regionales), así que hubo que filtrarlo.

## Cómo se construyó

1. **Descarga** de las tres fuentes y limpieza por separado (documentado en la Entrega 02).
2. **Filtro** del archivo de gastos para quedarse solo con candidaturas a consejero regional, y suma del gasto por candidatura.
3. **Cruce** de las dos bases por un identificador propio, `id_candidato`, construido con el nombre completo normalizado (sin tildes, en mayúsculas, con guiones bajos) más la circunscripción, para distinguir homónimos entre regiones. Cruzaron las 2.515 candidaturas, sin pérdidas.
4. **Variables derivadas** (Entrega 05): posición dentro de la lista a partir del número de papeleta, tamaño de la lista, gasto de la lista, participación en ese gasto, parte justa e índice de ventaja.

## Variables

### Identificación

| Variable | Tipo | Descripción |
|---|---|---|
| `id_candidato` | texto | Identificador propio: nombre normalizado + circunscripción. Clave del cruce |
| `nombre_candidato` | texto | Nombre completo tal como aparece en el boletín del Servel |
| `sexo` | texto | `H` o `M`, según el registro del Servel |

### Territorio y lista

| Variable | Tipo | Descripción |
|---|---|---|
| `region` | texto | Región, en el nombre oficial completo |
| `circunscripcion` | texto | Circunscripción provincial donde compite (66 en total) |
| `letra_lista` | texto | Letra con la que la lista aparece impresa en la cédula. La asigna el sorteo del Servel |
| `id_lista` | texto | Circunscripción y letra de lista unidas (`ARICA \| Y`). Identifica una lista concreta en un territorio concreto |
| `pacto` | texto | Nombre del pacto o lista electoral |
| `partido` | texto | Partido al que pertenece la candidatura, o `INDEPENDIENTES` |

### Posición en la papeleta

| Variable | Tipo | Descripción |
|---|---|---|
| `numero_papeleta` | entero | Número correlativo impreso junto al nombre en la cédula (de 100 a 224) |
| `posicion_lista` | entero | Lugar que ocupa dentro de su lista: 1 = primero. De 1 a 11 |
| `va_primero` | 0/1 | 1 si ocupa el primer lugar de su lista |
| `tamano_lista` | entero | Cuántas candidaturas tiene su lista (de 1 a 11) |
| `numero_listas_circunscripcion` | entero | Cuántas listas compitieron en esa circunscripción |

### Gasto declarado

| Variable | Tipo | Descripción |
|---|---|---|
| `gasto_total_declarado` | entero | Gasto electoral declarado, en pesos chilenos |
| `declara_gasto` | texto | `Sí` / `No`. 185 candidaturas declararon cero |
| `estado_cuenta_auditoria` | texto | Resultado de la revisión del Servel: `Aprueba` (1.035), `Aprueba con Observaciones` (1.103), `Rechaza` (367), `Sin información` (10) |
| `gasto_lista` | entero | Suma del gasto declarado por todas las candidaturas de su lista |
| `share_gasto` | decimal | Qué porcentaje del gasto de su lista puso esta candidatura |
| `mayor_gasto_lista` | 0/1 | 1 si es quien más gastó dentro de su lista |

### Resultado

| Variable | Tipo | Descripción |
|---|---|---|
| `votos` | entero | Votos obtenidos |
| `votos_lista` | entero | Votos obtenidos por su lista completa en esa circunscripción |
| `pct_votos_lista` | decimal | `votos / votos_lista × 100`. Es la variable de resultado de todo el análisis |
| `parte_justa` | decimal | `100 / tamano_lista`. Lo que le tocaría si la lista repartiera en partes iguales |
| `indice_ventaja` | decimal | `pct_votos_lista / parte_justa`. 1 = se llevó exactamente su parte justa |
| `electo` | texto | `Sí` / `No`. 302 electos |

## Límites conocidos

- **El gasto es declarado, no medido.** Depende de lo que cada candidatura reporte. 185 declararon cero y 367 cuentas fueron rechazadas por el Servel. Cada vez que el reportaje muestra una cifra de gasto dice que es declarada.
- **El orden dentro de la lista no es aleatorio.** Lo decide el partido, así que la base permite medir asociaciones, no efectos causales.
- **Una sola elección.** 2024 fue la primera municipal y regional con voto obligatorio desde 2012. La literatura indica que el efecto del orden es más fuerte con voto obligatorio, así que estas cifras no se pueden extrapolar sin más a una elección voluntaria.
- **Listas de una o dos candidaturas.** Están en la base (424 candidaturas) pero quedan fuera del análisis, porque ahí "ir primero" no significa nada.
- **La reelección ya no es un límite, pero sí tiene su propio margen de error.** Incorporamos si la candidatura ya era consejera, cruzando con los electos de 2021. Esa lista no la publica el Servel: la reconstruimos repartiendo los cupos de 2021 según la ley, y el mismo programa, corrido sobre 2024, acierta 299 de 302 electos. O sea que el marcador de "era consejero" puede fallar en el orden del 1% de los casos. Los cupos por circunscripción de 2021 se toman de 2024, porque las 66 circunscripciones son exactamente las mismas en las dos elecciones y en ambas se eligieron 302 consejeros.
- **El cruce entre 2021 y 2024 es por nombre.** Dos personas distintas con el mismo nombre completo y dos escrituras distintas del mismo nombre son los dos errores posibles. Los nombres vienen normalizados del mismo organismo, el Servel, lo que reduce el riesgo, pero no lo elimina.

## Archivos derivados en esta carpeta

| Archivo | Qué tiene |
|---|---|
| `vis_01_parte_justa.csv` | Promedio de votos por lugar en la lista, en cuatro cortes por largo de lista |
| `vis_02_duelo.csv` | Las 246 listas donde el primero no es el que más gastó, con los dos contendores |
| `vis_03_orden_vs_plata.csv` | Las 2.091 candidaturas de listas de tres o más, con gasto relativo y resultado |
| `vis_04_regiones.csv` | Las 16 regiones, ordenadas de norte a sur |
| `vis_05_cargo_previo.csv` | Los tres grupos de listas del control por cargo previo: todas, las que encabeza un consejero en ejercicio y las que no |
| `vis_02_margen.csv` | Los 246 duelos con el margen de cada uno, ordenados |
| `vis_03_tramos.csv` | Los cinco tramos de gasto, con el promedio de votos de los primeros y del resto |
| `electos_core_2021.csv` | Los 302 consejeros electos en 2021, reconstruidos a partir de los resultados mesa a mesa. Dos columnas: `circunscripcion` y `nombre` |
| `resumen_cifras.json` | Todas las cifras que aparecen en los textos de la webstory |

## Cómo rehacer todo esto desde cero

Los scripts de [`../codigo/`](../codigo/) corren en este orden y cada uno deja sus salidas en esta carpeta:

| Script | Qué hace |
|---|---|
| `01_preparar_datos.py` | Cruza las dos bases limpias de la E02, calcula el gasto relativo y genera los CSV de las visualizaciones y `resumen_cifras.json` |
| `02_visualizaciones_altair.py` | Arma las cinco visualizaciones en Altair y las guarda como especificación Vega-Lite |
| `02b_sumar_votos_2021.py` | Suma los votos mesa a mesa de las 16 planillas regionales de los CORE 2021 |
| `03_electos_2021.py` | Reparte los cupos de 2021 según los artículos 96 y 97 de la Ley 19.175 y deja `electos_core_2021.csv` |
| `04_control_cargo_previo.py` | Cruza los electos de 2021 con las candidaturas de 2024 y agrega a `resumen_cifras.json` las cifras del control |
| `05_verificar_cifras.py` | Rehace el cruce desde las bases originales y recalcula cada cifra publicada, para contrastarla contra la que está en el sitio |
