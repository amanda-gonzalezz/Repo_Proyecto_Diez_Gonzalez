# Análisis de las visualizaciones

**Proyecto:** Primero en la lista · COM-208 · Fernanda Diez y Amanda González

Los cinco gráficos están hechos con **Altair** (Python) y se muestran en la webstory con **Vega-Lite** a través de `vega-embed`. El código está en [`codigo/02_visualizaciones_altair.py`](codigo/02_visualizaciones_altair.py); los datos de cada uno, en [`base_datos/`](base_datos/); las imágenes referenciales, en [`imagenes/`](imagenes/).

## Cómo funciona el flujo

```
bases limpias (E02)
        │
        ▼
01_preparar_datos.py  ──►  un CSV por visualización  +  resumen_cifras.json
        │                            │                        │
        ▼                            ▼                        ▼
02_visualizaciones_altair.py ──► docs/datos/vis_0X.json   los números de los textos
        │                            │                     (los pone app.js)
        ▼                            ▼
  especificación Vega-Lite ──►  la webstory los carga con vega-embed
```

La regla que nos pusimos: **ninguna cifra se escribe a mano**. El script de análisis deja todas las cifras del reportaje en `resumen_cifras.json`, y el JavaScript de la web las inserta en el texto. Si mañana corregimos un dato, el titular, las cifras grandes y los pies de gráfico cambian solos.

## Decisiones que valen para los cinco

- **Todo se mide dentro de la lista.** El eje de resultado nunca son votos absolutos, sino el porcentaje de los votos que consiguió la propia lista. Dos personas de la misma lista compiten en la misma región, con el mismo partido y el mismo día: si una saca más votos que la otra, no es porque su territorio sea distinto.
- **Dos colores con significado fijo:** azul = el orden en la lista, verde = la plata. En toda la webstory, si algo está en azul es porque tiene que ver con ir primero; si está en verde, con el gasto. El gris es "el resto".
- **Cada gráfico tiene una línea de referencia** que dice qué sería "normal": la parte justa, el azar. Sin esa referencia, un 39% no significa nada.
- **Cada gráfico responde una sola pregunta** y lleva al lado una nota corta de "qué mirar".
- Dejamos fuera las listas de uno o dos nombres: en una lista de una persona, ir primero no significa nada. Quedan 435 listas y 2.091 candidaturas.

---

## Vis. 1 — La parte justa

![Lo que se lleva cada lugar de la lista](imagenes/vis_01.png)

- **Pregunta:** ¿cuánto se lleva cada lugar de la lista?
- **Datos:** [`base_datos/vis_01_parte_justa.csv`](base_datos/vis_01_parte_justa.csv) · 25 filas (cada lugar de la lista, en cuatro cortes por largo de lista)
- **Dimensiones:** lugar en la lista (horizontal) × porcentaje de votos de la lista (vertical) × largo de la lista (botones)

**Qué comunica.** El primero de la lista se lleva 39% de los votos de su lista y el segundo 19,9%: menos de la mitad. De ahí para abajo la caída es suave, casi plana. O sea, no hay una pendiente continua donde el segundo vale un poco menos que el primero y el tercero un poco menos que el segundo. Hay un escalón: el primero, y después todos los demás.

**Por qué esta forma.** Barras verticales, que es lo más directo para comparar magnitudes, con una decisión que es la clave del gráfico: la **raya negra** que marca la "parte justa" de cada lugar, es decir, lo que le tocaría si la lista repartiera sus votos en partes iguales. Sin esa raya, el lector no tiene con qué comparar el 39%. Con ella se ve de inmediato que **solo la primera barra pasa su raya** —la pasa por mucho— y que todas las demás quedan por debajo.

**Interacción.** Los botones cambian el largo de la lista. Es la parte más interesante: en listas de 3 o 4 nombres, el primero se lleva 1,53 veces su parte justa; en listas de 8 o más, 1,95 veces. **Mientras más nombres hay que recordar, más pesa ir primero.** Eso calza con lo que encontró Darren Grant en Texas: el efecto crece donde el votante tiene menos información.

---

## Vis. 2 — El duelo

![Cada línea es una lista: el que iba primero contra el que más gastó](imagenes/vis_02.png)

- **Pregunta:** cuando el partido **no** puso primero al que más gastó, ¿quién ganó?
- **Datos:** [`base_datos/vis_02_duelo.csv`](base_datos/vis_02_duelo.csv) · 246 listas
- **Dimensiones:** una lista por línea vertical × porcentaje de votos de los dos contendores × quién ganó (color)

**Qué comunica.** Es el gráfico central del reportaje y responde a la objeción más razonable que nos hicieron: *si el partido pone arriba a su mejor carta, lo que estamos midiendo es la calidad del candidato, no el orden*.

Para poner esa objeción a prueba nos quedamos solo con las listas donde las dos cosas **no** coinciden: el primer nombre no es el que más gastó. Son 246 de 435. Ahí enfrentamos a los dos: punto azul, el que iba primero; punto verde, el que más plata puso. Están en la misma lista, el mismo partido, la misma región, el mismo día.

El resultado: 161 de 246 duelos (65,4%) los ganó el que iba primero, y la diferencia en escaños es todavía más grande (84 electos contra 38). Y lo hicieron gastando una mediana de $3.135.689 contra $8.192.005: **2,6 veces menos plata**.

**Por qué esta forma.** Un gráfico de líneas enfrentadas (*dumbbell*) ordenado por la diferencia entre los dos. La forma del gráfico cuenta sola: hay una zona azul ancha a la izquierda —donde el primero le gana al que gastó— y una zona verde más angosta a la derecha. El lector ve la proporción antes de leer un número.

**Interacción.** Al pasar el mouse por una línea aparecen los dos nombres, los montos declarados y quién salió electo, y la línea se resalta en amarillo. Al hacer clic en la leyenda se puede ver un grupo a la vez.

**Lo que este gráfico no prueba.** Que el orden cause los votos. Prueba algo más modesto y suficiente: la explicación cómoda —"es la plata"— no alcanza.

---

## Vis. 3 — Orden contra plata

![A igual plata, la nube azul va más arriba](imagenes/vis_03.png)

- **Pregunta:** ¿cuánta plata habría que gastar para compensar no ir primero?
- **Datos:** [`base_datos/vis_03_orden_vs_plata.csv`](base_datos/vis_03_orden_vs_plata.csv) · 2.091 candidaturas
- **Dimensiones:** parte del gasto de la lista (horizontal) × parte de los votos de la lista (vertical) × ir primero o no (color)

**Qué comunica.** Las dos variables juntas, cada candidatura como un punto. Las dos rectas son la tendencia de cada grupo, y lo importante es que **la azul va por encima de la gris en todo el recorrido**: a igual parte del gasto, ir primero rinde más. La distancia vertical entre las dos rectas *es* el efecto del orden.

De ahí sale la cifra que usamos como equivalencia: cada punto porcentual del gasto de la lista suma 0,372 puntos de los votos de la lista, e ir primero suma 16,8 de golpe. Dividido, ir primero equivale a poner el 45% del gasto total de la lista: unos **$8,6 millones** en una lista que gasta lo normal, más de tres veces lo que gasta una candidatura mediana ($2.635.482).

**Por qué esta forma.** Un gráfico de dispersión es lo que pedía el profesor desde la E01 para un análisis de correlación, y es el recurso que nos gustó de *"Vigilantes de la pantalla"* (COM-208), donde al pasar el mouse sobre cada punto aparece el nombre. Acá el tooltip muestra la candidatura, el pacto, la circunscripción, el lugar en la lista, el gasto en pesos y si salió electa.

**Decisión de medición.** El eje horizontal **no** son pesos: es qué parte del gasto de su propia lista puso cada candidatura. Mirar pesos sueltos contra porcentajes internos mezcla unidades y achica artificialmente la relación (r = 0,24 con pesos; r = 0,64 con la medida relativa). Esta corrección salió directamente de la retroalimentación de la Entrega 02.

**Advertencia que va en el pie del gráfico:** es una asociación medida dentro de las listas, no un efecto causal.

---

## Vis. 4 — Las regiones de Chile, una por una

![Las regiones de Chile](imagenes/vis_04.png)

- **Pregunta:** ¿el patrón se repite en todo Chile?
- **Datos:** [`base_datos/vis_04_regiones.csv`](base_datos/vis_04_regiones.csv) · 16 regiones
- **Dimensiones:** región ordenada de norte a sur (vertical) × porcentaje de listas donde ganó el primero (horizontal) × azar esperado (raya negra)

**Qué comunica.** En las 16 regiones el primer nombre gana más seguido de lo que le tocaría por azar. La raya negra de cada franja marca ese azar, y ninguna franja queda cerca de su raya. Donde más se marca es en La Araucanía (83,3%), la Metropolitana (81,2%) y el Biobío (78,8%), que son regiones con más población y más nombres por elegir. Donde menos, en Aysén (33,3%), que es también la región con menos listas: solo 12, así que dos o tres casos mueven mucho el porcentaje. Eso lo decimos en el texto al lado del gráfico, porque si no el lector se queda con una diferencia que no es tan firme.

**Un ajuste sobre la marcha.** Las barras llevaban un degradado de color que repetía, en intensidad, lo que el largo de la barra ya decía. Dos codificaciones para un solo dato es ruido, así que quedaron en azul plano, el mismo que marca el primer lugar en los otros gráficos.

**Por qué esta forma, y no un mapa.** Queríamos un mapa de Chile, pero un mapa coroplético nos obligaba a cargar un archivo de geometrías pesado para mostrar una sola variable, y además las regiones chicas del norte quedan enormes y las del centro, invisibles. Como Chile es largo y angosto, su geografía se puede representar en un solo eje: ordenamos las 16 regiones de norte a sur, una franja por región. Se lee como un mapa, no deforma el dato y pesa unos 900 bytes.

---

## Vis. 5 — El control por cargo previo

![El control por cargo previo](imagenes/vis_05.png)

- **Pregunta:** ¿el patrón se sostiene cuando se sacan las listas que encabeza alguien que ya era consejero?
- **Datos:** [`base_datos/vis_05_cargo_previo.csv`](base_datos/vis_05_cargo_previo.csv) · 3 grupos de listas
- **Dimensiones:** grupo de listas (vertical) × porcentaje de listas donde ganó el primero (horizontal) × azar esperado (raya negra)

**Qué comunica.** Las tres barras miden exactamente lo mismo sobre tres conjuntos distintos de listas, y por eso se pueden comparar de un vistazo:

| Grupo | Listas | Gana el primero |
|:---|---:|---:|
| Todas las listas | 435 | 69,4% |
| Las que encabeza un consejero en ejercicio | 58 | 87,9% |
| Las que no | 377 | 66,6% |

La segunda barra sobresale, y mostrarla es lo honesto: ser consejero en ejercicio ayuda, y harto. Pero son 58 listas de 435, así que al sacarlas la barra baja apenas tres puntos y sigue a casi tres veces del azar. Esa es toda la discusión del capítulo 6 en una sola imagen.

**Por qué esta forma.** Es el mismo diseño de la Vis. 4, a propósito: barras horizontales azules con la raya negra del azar y la cifra al final. Cuando dos gráficos responden la misma pregunta sobre conjuntos distintos, repetir la forma es lo que permite compararlos; cambiarla obligaría al lector a reaprender cómo se lee.

**El riesgo de este gráfico.** Una barra de 58 casos al lado de una de 435 invita a leer las tres como si pesaran igual. Por eso el tamaño de cada grupo va en el texto, en el pie y en el tooltip, y el "Qué significa" dice explícitamente "pero son 58".

---

## Imágenes referenciales

Las imágenes de esta carpeta se exportaron desde los gráficos ya renderizados. Son una vista fija para revisar el repositorio sin abrir la web; la versión que vale es la interactiva de la webstory, donde funcionan los botones, los tooltips y los filtros de leyenda.

En la Vis. 3, la imagen dibuja las posiciones únicas de la nube (redondeadas al entero más cercano) para que el archivo quede liviano; el gráfico del sitio dibuja las 2.091 candidaturas y calcula las rectas con todas ellas, igual que la imagen.
