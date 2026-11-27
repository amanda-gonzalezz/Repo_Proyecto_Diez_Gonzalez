# Entrega 05 — Webstory (versión preliminar)

**Narración Gráfica de No Ficción (COM-208)** · Facultad de Comunicaciones, Pontificia Universidad Católica de Chile
**Equipo:** Fernanda Diez y Amanda González · Noviembre de 2026

- **Webstory publicada:** `https://amanda-gonzalezz.github.io/Repo_Proyecto_Diez_Gonzalez/`
- **Código de la web:** carpeta [`docs/`](../docs/) del repositorio
- **Documentación del proceso:** [`proceso_desarrollo_y_uso_ia.md`](proceso_desarrollo_y_uso_ia.md)

---

## 1. Titular

> # Primero en la lista, primero en el cargo
>
> **En 2024, 2.515 personas se postularon a los consejos regionales. Las que iban primeras en su lista les ganaron a sus propios compañeros siete veces de cada diez.**

El titular cambió sobre el final. Era "primero en los votos", que describe el dato;
"primero en el cargo" describe la consecuencia, que es lo que el reportaje termina
probando: ese lugar no solo trae votos, trae el asiento.

## 2. Resumen del reportaje

El 26 y 27 de octubre de 2024 Chile eligió, entre otros cargos, a 302 consejeros regionales. Es la elección de más bajo perfil del país: el consejo regional aprueba el presupuesto de la región, pero casi nadie sigue quiénes lo integran. En Arica la papeleta traía 125 nombres repartidos en 13 listas.

El reportaje mide una cosa concreta: **cuánto pesa el lugar que ocupa una candidatura dentro de su lista**. No el orden de las listas en la papeleta (eso lo sortea el Servel), sino el orden de los nombres dentro de cada lista, que lo decide el partido cuando inscribe sus candidaturas.

Los hallazgos principales:

| Hallazgo | Cifra |
|---|---|
| Electos que iban primeros en su lista | 204 de 302 (**67,5%**), aunque solo el 27,9% de las candidaturas ocupaba ese lugar |
| Listas donde el más votado fue justo el que iba primero | **69,4%** (302 de 435), contra un 23,7% esperable por azar |
| Lo que se lleva el primero de la lista | **39,0%** de los votos de su lista; el segundo, 19,9% |
| Ventaja sobre su "parte justa" | **1,71 veces** lo que le tocaría si la lista repartiera en partes iguales |
| Duelos entre el primero de la lista y el que más gastó (cuando no son la misma persona) | **161 de 246 (65,4%)** los ganó el que iba primero |
| Plata que puso cada uno en esos duelos (mediana) | el que iba primero, $3.135.689; el que más gastó, $8.192.005 (**2,6 veces más**) |
| Equivalencia entre orden y gasto | ir primero rinde como poner el **45% del gasto de la lista**: unos **$8,6 millones** |
| Listas que encabeza alguien que ya era consejero | 58 de 435. Sacándolas, el primer nombre **igual gana el 66,6%** de las 377 restantes |
| Consejeros en ejercicio que quedaron arriba | **58 de los 85** que se repostularon (68,2%), contra un 18,8% del resto de los candidatos |

La historia no dice que el orden sea magia. Dice que una decisión interna de partido —quién va arriba en la lista— reparte más votos entre compañeros de lista que la plata que cada uno junta para su campaña, y que esa decisión no se discute en ninguna parte.

## 3. Análisis de hipótesis

### Hipótesis inicial (Entrega 01)

> La posición de un candidato en la papeleta de la elección CORE predice su resultado electoral, incluso al comparar candidatos con niveles de gasto de campaña parecidos.

### ¿La demostramos?

**Sí en su parte descriptiva y no en su parte causal**, y la diferencia importa.

Lo que sí quedó demostrado: la asociación entre ir primero y sacar más votos existe, es grande y **sobrevive al control por gasto**. Las tres pruebas que hicimos apuntan en la misma dirección:

1. **Contra el azar.** Si el lugar en la lista no importara, el más votado de cada lista saldría al azar: en nuestras 435 listas eso daría 23,7%. El resultado real es 69,4%, casi tres veces más.
2. **Con el gasto medido en relativo.** En una regresión sobre las 2.091 candidaturas, ir primero suma 16,8 puntos del total de votos de la lista aun descontando qué parte del gasto de la lista puso cada candidatura (R² = 0,58).
3. **En el duelo.** En las 246 listas donde el primer nombre no era el que más gastó, ganó el que iba primero en el 65,4% de los casos, gastando 2,6 veces menos.
4. **Contra el cargo previo.** Reconstruimos quiénes eran los 302 consejeros en ejercicio (electos en 2021) y los buscamos en las listas de 2024. Los partidos sí los ponen arriba: de los 85 que se repostularon, 58 quedaron primeros, un 68,2% contra el 18,8% del resto. Pero son 58 de 435 listas. Sacándolas, el primer nombre gana 251 de las 377 restantes, un 66,6% contra el 23,8% del azar. Y los duelos contra la plata dan 65,9% sin ningún consejero adentro, contra el 65,4% original.

Lo que **no** podemos afirmar: que el orden *cause* los votos. Para eso haría falta que el orden se sorteara, como ocurre en California o en Texas. En Chile el orden dentro de la lista lo escribe el partido (artículo 25 de la Ley 18.700), así que siempre puede quedar algo que no observamos —trabajo territorial, apoyo del alcalde, exposición en medios locales— detrás de la decisión de ponerlo arriba. Por eso el reportaje habla de "reparte" y no de "causa", y lo dice explícitamente en los recuadros de límites de los capítulos 5 y 6 y en la metodología. Las dos explicaciones alternativas que sí se pueden medir con datos públicos, la plata y el cargo previo, están medidas y descartadas.

### Dónde se para este hallazgo

El efecto del orden en la papeleta está muy estudiado afuera, sobre todo donde el orden se sortea y eso permite medirlo limpio: en miles de elecciones locales de California ir primero sube la votación alrededor de diez puntos (Ho e Imai, 2008), y en Texas pasar del último al primer lugar sube casi otro tanto en los cargos de los que menos se sabe, y casi nada en los más conocidos (Grant, 2017). Esa es la regla que se repite en la literatura: mientras menos sabe el votante de la elección, más pesa el orden.

En Chile se midió en las municipales de 2008 y 2012 (Morales Quiroga y Becerra, 2018) y en la elección de constituyentes de 2021, donde un 68% de los electos venía de los dos primeros lugares de su lista (DecideChile). En los consejeros regionales, que son la elección de la que menos se sabe y por lo tanto donde la literatura predice el efecto más fuerte, no estaba medido. Ese es el aporte del reportaje.

### Cómo evolucionó

| Momento | Qué cambió | Por qué |
|---|---|---|
| **E01** | Hipótesis planteada como "la posición predice el resultado" | Punto de partida, tomado de la literatura |
| **E02** | Se agrega el gasto como variable de control | Retroalimentación del profesor: había que pensarlo como análisis de correlación, no como comparación de promedios |
| **E03** | Se mide la correlación entre gasto y resultado: r = 0,24 | Primera medición: el gasto solo explica una parte |
| **E04** | Se cruzan posición y gasto en tres grupos (bajo, medio, alto) | Primer intento de separar las dos variables |
| **E05** | **Se reformula el control del gasto: ya no en pesos sino como parte del gasto de la lista; y se agregan la prueba contra el azar y el duelo** | La retroalimentación de la E02 fue muy precisa: *"las listas finales las definen los partidos, por lo que posiblemente van a poner a sus candidatos más fuertes arriba. Tenemos que ver si existe un efecto a pesar de esta tendencia"*. Esa objeción es la que organiza ahora el reportaje completo: la admitimos, la medimos (el primero es también el mayor gastador en el 43,4% de las listas) y después la ponemos a prueba |
| **E05 (cierre)** | **Se agrega el control por cargo previo**: reconstruimos los electos de 2021 desde los datos mesa a mesa del Servel y rehacemos todas las cuentas sin los consejeros en ejercicio | Era la objeción que quedaba viva. Si los partidos ponen arriba a los que ya están en el cargo, el primer lugar aparecería ganando sin tener nada que ver. Se podía medir con datos públicos, así que se midió |

El cambio de la E05 no es cosmético. Sobre la misma muestra de 2.091 candidaturas, el gasto medido en pesos correlaciona 0,40 con el porcentaje de votos que obtiene cada quien dentro de su lista; medido como parte del gasto de su propia lista, sube a 0,63. Estábamos comparando pesos absolutos contra porcentajes internos, que son unidades distintas. (El 0,24 que reportamos en la E03 es esa misma correlación en pesos, pero calculada sobre las 2.515 candidaturas, incluidas las listas de uno y dos nombres.)

## 4. Qué eliminamos

Parte del trabajo de esta entrega fue sacar cálculos que no aportaban:

- **Los tres grupos de gasto (bajo, medio, alto) de la E04.** Partían la muestra en nueve celdas y obligaban al lector a comparar doce números. El duelo cuenta lo mismo con una sola comparación.
- **La marca de valores atípicos por rango intercuartílico** y **el número de transacciones de gasto** (E02). Servían para revisar la calidad de la base, no para la historia.
- **Los votos absolutos como medida de resultado.** Una circunscripción grande y una chica no se pueden comparar en votos. Todo el análisis usa el porcentaje de votos dentro de la propia lista.
- **El mapa coroplético de Chile.** Lo reemplazamos por una tira de 16 franjas ordenadas de norte a sur: Chile es largo y angosto, así que la tira funciona como mapa, se lee más rápido y no depende de un archivo de geometrías.

## 5. Tabla de autoría

> Las dos revisamos y validamos todo el contenido antes de publicar. Esta tabla indica quién tuvo a cargo cada elemento.
>
> **Por confirmar entre las dos antes de subir.** Las filas de las entregas anteriores salen del repositorio y están cerradas. Las del tramo final están puestas según quién hizo efectivamente cada cosa en esta última semana; si alguna no refleja lo que pasó, córrijanla, porque el profesor usa esta tabla para el ponderador de autoría de cada una.

| Elemento | Fernanda Diez | Amanda González |
|:---|:---|:---|
| Base de datos de gasto de campaña (E02, reutilizada) | ✔ | |
| Base de datos de resultados y posición en la papeleta (E02, reutilizada) | | ✔ |
| Cruce de las dos bases y cálculo del gasto relativo | ✔ | |
| Prueba contra el azar y análisis por tamaño de lista | | ✔ |
| Regresión y cálculo de la equivalencia orden/gasto | ✔ | |
| Diseño del duelo entre orden y gasto | ✔ | |
| Reconstrucción de los electos 2021 y control por cargo previo | ✔ | |
| Revisión de la literatura comparada | | ✔ |
| Verificación final de las cifras del reportaje | ✔ | |
| Vis. 1 — Lo que obtiene cada lugar de la lista | | ✔ |
| Vis. 2 — El duelo entre el orden y la plata | ✔ | |
| Vis. 3 — Votos por tramo de gasto | ✔ | |
| Vis. 4 — Las regiones de Chile | | ✔ |
| Vis. 5 — El control por cargo previo | | ✔ |
| Papeleta interactiva de Antofagasta | ✔ | |
| Lista de dos nombres interactiva | | ✔ |
| Selección y redacción de las fichas de casos | | ✔ |
| Crónica y textos de los capítulos | ✔ | ✔ |
| Identidad visual aplicada (CSS) | | ✔ |
| Estructura HTML y comportamiento (JavaScript) | ✔ | |
| Metodología y documentación | ✔ | ✔ |
| Revisión final y pruebas en distintas pantallas | ✔ | ✔ |

## 6. Contenido de esta carpeta

```
Entrega_05/
├── README.md                          [este archivo]
├── proceso_desarrollo_y_uso_ia.md     [especificación, decisiones y uso de IA]
├── visualizaciones/
│   ├── analisis_visualizaciones.md    [qué comunica cada gráfico y por qué]
│   ├── codigo/
│   │   ├── 01_preparar_datos.py       [cruce, cálculos y generación de los CSV]
│   │   ├── 02_visualizaciones_altair.py  [las cinco visualizaciones en Altair]
│   │   ├── 02b_sumar_votos_2021.py    [suma los votos mesa a mesa de los CORE 2021]
│   │   ├── 03_electos_2021.py         [reparte los cupos de 2021 según la ley]
│   │   ├── 04_control_cargo_previo.py [cruza 2021 con 2024 y calcula el control]
│   │   └── 05_verificar_cifras.py     [recalcula cada cifra publicada y la compara]
│   ├── base_datos/
│   │   ├── ficha_tecnica.md           [diccionario de variables y metodología]
│   │   ├── base_core_2024_posicion_y_gasto.csv   [base final, 2.515 candidaturas]
│   │   ├── electos_core_2021.csv      [los 302 consejeros en ejercicio, reconstruidos]
│   │   ├── vis_01_parte_justa.csv
│   │   ├── vis_02_duelo.csv · vis_02_margen.csv
│   │   ├── vis_03_orden_vs_plata.csv · vis_03_tramos.csv
│   │   ├── vis_04_regiones.csv
│   │   ├── vis_05_cargo_previo.csv
│   │   └── resumen_cifras.json        [las 91 cifras que usan los textos]
│   └── imagenes/
│       └── vis_01.png … vis_05.png
└── diseno-historia/
    ├── analisis_diseno.md             [estructura narrativa, recorrido e identidad]
    └── recursos/                      [personas, mapa de viaje, wireframes e identidad]
```

La webstory publicada vive en la carpeta [`docs/`](../docs/) de la raíz del repositorio,
con las tres capas separadas:

```
docs/
├── index.html      [contenido y estructura del relato]
├── css/estilo.css  [identidad visual y diseño responsive]
├── js/app.js       [interacciones y comportamiento]
└── datos/          [los CSV de los gráficos, las especificaciones Vega-Lite y cifras.json]
```

Ninguna cifra del reportaje está escrita a mano en el HTML: todas salen de
`datos/cifras.json`, que genera el código de `visualizaciones/codigo/`. Si un número
cambia en los datos, cambia solo en la página.

## 7. Fuentes

- Servicio Electoral de Chile. *Boletín N°4 Final de Candidaturas a Consejeros Regionales, Elecciones Regionales y Municipales 2024*. https://www.servel.cl/wp-content/uploads/2024/09/Boletin_4-Final_CORE.pdf
- Servicio Electoral de Chile. *Resultados electorales históricos*. https://www.servel.cl/biblioteca-de-documentos/resultados-electorales-historicos/
- Servicio Electoral de Chile. *Resultados de la elección de consejeros regionales 2021, mesa a mesa* (16 planillas regionales), usados para reconstruir quiénes estaban en el cargo al armarse las listas de 2024.
- Servicio Electoral de Chile. *Ingresos y gastos electorales de candidatos y candidatas*. http://www-doc.servel.cl/?tipo=ingresosygastos
- Biblioteca del Congreso Nacional de Chile. *SIIT, elecciones históricas de consejeros regionales*. https://www.bcn.cl/siit/elecciones_historicas/eleciones.html?tipo=Cores
- Ley 18.700, Orgánica Constitucional sobre Votaciones Populares y Escrutinios, artículos 23 a 25.
- Ley 21.524 (2023), que restableció el voto obligatorio.
- Morales Quiroga, M. y Becerra, A. (2018). «El efecto de la posición del candidato en la papeleta de votación. El caso de las elecciones locales chilenas de 2008 y 2012». *Colombia Internacional*, 96, 29-55. https://doi.org/10.7440/colombiaint96.2018.02
- Ho, D. y Imai, K. (2008). «Estimating Causal Effects of Ballot Order from a Randomized Natural Experiment». *Public Opinion Quarterly*, 72(2).
- Grant, D. (2017). «The ballot order effect is huge: evidence from Texas». *Public Choice*, 172(3), 421-442.
- Flis, J. y Kamiński, M. (2022). «Party-related primacy effects in proportional representation systems: evidence from a natural experiment in Polish local elections». *Public Choice*, 190(3), 345-363.
- DecideChile (Unholster) (2021). *El efecto del orden en la papeleta de constituyentes: 68% de los elegidos iban en la posición 1 o 2 de su lista*. https://www.unholster.com/prensa/2021/6/9/el-efecto-del-orden-en-la-papeleta-de-constituyentes-68-de-los-elegidos-iban-en-la-posicin-1-o-2-de-su-lista
- Ley 19.175, Orgánica Constitucional sobre Gobierno y Administración Regional, artículos 96 y 97: cifra repartidora y reparto de cupos dentro de la lista.
- Dahlgaard, J. (2016). «Ballot position and election results: evidence from a natural experiment». *Electoral Studies*.
