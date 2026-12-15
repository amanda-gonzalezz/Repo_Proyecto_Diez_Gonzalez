# Ficha técnica de las bases de datos

**Primero en la lista, primero en el cargo** · COM-208 · Fernanda Diez y Amanda González

---

## Fuentes originales

| Fuente | Qué aporta | Enlace |
|:--|:--|:--|
| Servel, resultados de la elección de consejeros regionales 2024 | Votos de cada candidatura, quién salió electo, número de papeleta | https://www.servel.cl/biblioteca-de-documentos/resultados-electorales-historicos/ |
| Servel, Boletín N°4 Final de Candidaturas a Consejeros Regionales 2024 | Número asignado a cada candidatura en la cédula, lista y pacto | https://www.servel.cl/wp-content/uploads/2024/09/Boletin_4-Final_CORE.pdf |
| Servel, ingresos y gastos electorales | Gasto declarado por candidatura y estado de la cuenta | http://www-doc.servel.cl/?tipo=ingresosygastos |
| Biblioteca del Congreso Nacional, Sistema Integrado de Información Territorial | Resultados históricos de consejeros regionales, usados para contrastar | https://www.bcn.cl/siit/elecciones_historicas/eleciones.html?tipo=Cores |
| Servel, resultados de consejeros regionales 2021 | Quiénes eran consejeros en ejercicio al momento de la elección de 2024 | https://www.servel.cl/biblioteca-de-documentos/resultados-electorales-historicos/ |

Todas son públicas por ley. No hay datos personales sensibles: es información que cada candidato
debe declarar por postular a un cargo de elección popular.

## Cómo se construyó la base cruzada

1. Del reporte de gastos, que viene con las cuatro elecciones de 2024 juntas, se filtraron solo
   las candidaturas a consejero regional.
2. Se cruzó con los resultados por **nombre completo y circunscripción**. Las dos bases escriben
   los nombres distinto, con y sin segundo apellido, con y sin tildes y a veces con el orden
   cambiado, así que los que no calzaron exacto se revisaron uno a uno a mano.
3. La posición en la lista se calculó a partir del número de papeleta: dentro de cada lista, los
   números son correlativos, así que el orden de los números es el orden impreso.
4. Se agregaron las variables derivadas del nivel de lista: total de votos de la lista,
   porcentaje de votos dentro de la lista, parte justa y quién fue el mayor gastador de su lista.

El detalle de la limpieza está en la Entrega 02 del repositorio, con los scripts paso a paso.

---

## Base principal

### `base_core_2024_posicion_y_gasto.csv`

2.515 filas, una por candidatura. 26 columnas. Sin valores faltantes salvo donde se indica.

| Columna | Tipo | Qué es |
|:--|:--|:--|
| `id_candidato` | texto | Identificador único: nombre y circunscripción |
| `nombre_candidato` | texto | Nombre completo como aparece en el boletín de Servel |
| `sexo` | texto | H o M, según el registro de Servel |
| `region` | texto | Nombre oficial de la región |
| `circunscripcion` | texto | Una de las 66 circunscripciones provinciales |
| `letra_lista` | texto | Letra asignada por sorteo a la lista, de la B a la Y |
| `id_lista` | texto | Identificador único de la lista: circunscripción y letra |
| `pacto` | texto | Pacto o candidatura independiente |
| `partido` | texto | Partido de la candidatura, o independiente |
| `numero_papeleta` | entero | Número impreso en la cédula. Va de 100 a 224 |
| `posicion_lista` | entero | Lugar dentro de su lista. De 1 a 11 |
| `va_primero` | 0 o 1 | 1 si `posicion_lista` es 1 |
| `tamano_lista` | entero | Cuántos nombres lleva su lista. De 1 a 11 |
| `numero_listas_circunscripcion` | entero | Cuántas listas compitieron en su circunscripción. De 4 a 15 |
| `gasto_total_declarado` | entero | Pesos declarados. De 0 a 77.717.230 |
| `declara_gasto` | texto | Sí o No |
| `estado_cuenta_auditoria` | texto | Aprueba, Rechaza, Aprueba con observaciones o Sin información |
| `gasto_lista` | entero | Suma del gasto declarado de toda su lista |
| `share_gasto` | decimal | Qué porcentaje del gasto de su lista puso esta candidatura. 10 vacíos, que son las listas donde nadie declaró gasto |
| `mayor_gasto_lista` | 0 o 1 | 1 si es quien más gastó de su lista |
| `votos` | entero | Votos obtenidos. De 30 a 82.097 |
| `votos_lista` | entero | Suma de votos de toda su lista |
| `pct_votos_lista` | decimal | Qué porcentaje de los votos de su lista se llevó |
| `parte_justa` | decimal | 100 dividido por el tamaño de su lista: lo que le tocaría si todos sacaran lo mismo |
| `indice_ventaja` | decimal | `pct_votos_lista` dividido por `parte_justa`. Mayor que 1 significa que sacó más de lo que le tocaba |
| `electo` | texto | Sí o No |

### Advertencias de uso

- **Los ceros de gasto no significan todos lo mismo.** 185 candidaturas declaran cero. De esas,
  55 tienen la cuenta aprobada por Servel, y ahí el cero quiere decir que no gastaron. Otras 110
  la tienen rechazada y 20 aprobada con observaciones, y ahí el cero quiere decir que no
  rindieron. En los cálculos generales el cero se deja como viene. Cuando el reportaje muestra a
  alguien como ejemplo de gasto cero, usa solo cuentas aprobadas.
- **El gasto es lo declarado, no lo gastado.** Depende de lo que cada candidatura reporta.
- **La posición no se sortea.** El orden de las listas en la cédula sí se sortea, pero el orden
  de los nombres dentro de cada lista lo decide el partido o pacto. Eso limita lo que se puede
  concluir y está dicho en el reportaje.

---

## Bases derivadas

Todas salen de la base principal. Cada una se entrega en CSV, y el sitio carga la versión en
JSON equivalente desde `docs/datos/`.

| Archivo | Filas | Qué contiene | Qué alimenta |
|:--|:--|:--|:--|
| `vis_04_regiones.csv` | 16 | Por región: listas de 3 o más, cuántas ganó el primero, porcentaje observado y porcentaje de azar | vis_04, el gráfico de Altair |
| `duelos246.csv` | 246 | Las listas donde el primer nombre y el mayor gastador son personas distintas, con quién ganó cada duelo | Rejilla del capítulo 5 |
| `vis_05_regla.csv` | 2 | El porcentaje que daría el azar y el que ocurrió, sobre las 435 listas | vis_05, versión en Altair de la regla |
| `vis_06_duelos.csv` | 246 | Los mismos duelos, con los dos nombres enfrentados, sus votos y la posición de cada cuadrado en la rejilla | vis_06, versión en Altair de los duelos |
| `resta_sin_inc.csv` | 351 | Las listas de 3 o más que no encabeza un consejero en ejercicio, con si el primero ganó o perdió | Rejilla del capítulo 6 |
| `los98.csv` | 98 | Los consejeros electos que no iban primeros, agrupados en segundos, terceros y más atrás | Rejilla del capítulo 7 |
| `los14.csv` | 14 | Los electos que iban en el lugar 5 o más atrás de su lista | Capítulo 7 |
| `circ66.csv` | 66 | Las 66 circunscripciones, su región, su orden de norte a sur y cuántos consejeros elige | Mapa esquemático del capítulo 2 |
| `papeleta_antofagasta.csv` | 85 | Los 85 candidatos de la circunscripción de Antofagasta, con lista, número de cédula, posición y si salieron electos | Papeleta interactiva de apertura |
| `cifras.csv` | 112 | Todas las cifras que el texto del reportaje inserta al cargar | Texto del sitio entero |

### Criterios que definen estas bases

- **Muestra de trabajo:** las 435 listas con tres nombres o más, que reúnen 2.091 candidaturas.
  Las 110 listas de un nombre quedan fuera de todo. Las 157 de dos nombres se usan solo para
  contar si el primero fue el más votado.
- **"Ganar la lista" se mide por votos, no por cupos.** Una lista la gana el que va primero
  cuando el candidato del lugar 1 fue el más votado de esa lista, le haya tocado asiento o no.
- **El azar se calcula lista por lista** como 1 dividido por el tamaño de esa lista, y después se
  promedia dentro del grupo que se esté mirando.
- **Consejero en ejercicio** es quien salió electo en la elección de 2021 y se repostuló en 2024.
  Son 134 personas.
- **Cómo cruzamos los nombres de 2021 con los de 2024.** El Servel no escribe los nombres igual
  en las dos elecciones: a veces aparece el segundo nombre y a veces no, cambian las tildes y
  cambia el orden. Al principio exigimos que el nombre completo calzara letra por letra y nos
  dieron 85 consejeros repostulados. Revisando a mano vimos que el criterio dejaba fuera gente
  que sí estaba en el cargo, así que lo cambiamos: ahora el cruce es por nombre de pila más los
  dos apellidos, y además tiene que coincidir la circunscripción. Con eso son 134, y los 49 que
  habíamos perdido los revisamos uno por uno contra los sitios de los consejos regionales y la
  prensa. El criterio nuevo no produjo ningún calce doble ni ningún par ambiguo de nombre y
  circunscripción. El hallazgo del reportaje no cambió: con 85 el primero ganaba el 66,6 % de
  las listas sin consejero en ejercicio, y con 134 gana el 66,1 %.

- **Diez candidaturas sin estado de cuenta.** El cruce entre la base de votos y la de gastos falla
  en diez personas con apellidos compuestos o con guion, y en ellas el estado de la auditoría queda
  como "Sin información". El monto gastado de esas diez sí está, y ninguna declaró cero, así que no
  entran en el conteo de cuentas aprobadas y rechazadas del capítulo 9.
- **El período 2021.** Los consejeros elegidos en noviembre de 2021 estuvieron en el cargo 1.032
  días, del 11 de marzo de 2022 al 6 de enero de 2025, no cuatro años: fue un período de transición
  para que la elección quedara junta con la municipal. Los elegidos en 2024 asumieron el 6 de enero
  de 2025 y duran cuatro años.

---

## Qué se comprobó contra los archivos originales del Servel

La base limpia se auditó entera contra los archivos crudos, sin usar nada intermedio:

| Qué | Contra qué | Resultado |
|:--|:--|:--|
| Universo de candidaturas | `database_raw_01.xlsx` (18.036 candidaturas de las cuatro elecciones) | 2.515 de consejero regional, exactamente las de la base |
| Listas, letras, posiciones y partidos | el mismo archivo, ordenando por número de cédula dentro de cada lista | 2.515 filas, cero diferencias |
| Votos | los 16 `votacion_XX.csv` por región | 2.515 de 2.515 idénticos |
| Electos | `database_03_listado_electos.csv` | 302 de 302, mismos votos y mismas circunscripciones |
| Gasto y estado de cuenta | `base_gasto_core_2024_limpia.csv` | cero diferencias |
| Columnas calculadas | recalculadas desde cero | cero diferencias |
| Papeleta de Antofagasta | `database_raw_01.xlsx` | 85 candidatos, 13 listas, 8 cupos, cero diferencias |
| Escaños por circunscripción, 2021 y 2024 | las dos bases entre sí | las mismas 66 con los mismos cupos |

Además: ningún candidato repetido, ningún empate en el más votado de una lista, ningún empate en el
mayor gasto de las 435 listas, y los tamaños de los 16 consejos regionales (14, 16, 20, 28 y 34)
calzan con los que fija la Ley 19.175.

---

## Cómo rehacer los datos del sitio

Los cinco archivos que alimentan las piezas visuales hechas a mano se rehacen con un solo
programa, [`../codigo/generar_datos_del_sitio.py`](../codigo/generar_datos_del_sitio.py):

```
python3 generar_datos_del_sitio.py <carpeta con los CSV> <carpeta de salida>
```

Lee `base_core_2024_posicion_y_gasto.csv` y `electos_core_2021.csv`, y escribe `circ66.json`,
`duelos246.json`, `resta_sin_inc.json`, `los98.json` y `los14.json`. Al terminar imprime los totales,
que tienen que dar 66 circunscripciones, 302 consejeros, 246 duelos con 161 ganados por el lugar,
351 listas con 232 ganadas por el primero, 98 electos que no iban primeros y 14 que ganaron sin
ninguna ventaja conocida. En el programa están escritos los criterios de cada recorte, que son
las decisiones editoriales del reportaje.

## Replicabilidad

Las tres visualizaciones hechas con Altair se regeneran enteras desde la base principal con el
cuaderno de
[`../codigo/visualizaciones_altair.ipynb`](../codigo/visualizaciones_altair.ipynb), que escribe tanto
los CSV como las especificaciones Vega-Lite. Sus chequeos imprimen 435 listas, 302 ganadas por
el primero, 23,7 % de azar y 246 duelos repartidos en 161 y 85, que son las cifras centrales del
reportaje.
