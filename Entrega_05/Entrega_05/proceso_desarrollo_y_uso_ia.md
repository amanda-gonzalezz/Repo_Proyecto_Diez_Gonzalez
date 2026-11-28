# Proceso de desarrollo y uso de IA

**Proyecto:** Primero en la lista · COM-208 · Fernanda Diez y Amanda González · Entrega 05

## 1. Especificación: qué debe comunicar la webstory y cómo debe comportarse

Antes de escribir una línea de código definimos esto, y sirvió de regla para descartar ideas.

### Qué debe comunicar

1. Que en la elección de consejeros regionales el lugar que ocupa una candidatura dentro de su lista está fuertemente asociado a cuántos votos saca.
2. Que esa asociación **no se explica solo por la plata**, y que lo mostramos comparando candidaturas de la misma lista.
3. Que **no estamos probando una causa**, porque el orden lo deciden los partidos y no un sorteo.
4. Que el orden dentro de la lista es una decisión política que no se discute en ninguna parte.

### Cómo debe comportarse

| Requisito | Cómo se cumple |
|---|---|
| Se entiende sin explicaciones adicionales | Cada gráfico lleva al lado una nota de "qué mirar" y un pie con la fuente y el tamaño de la muestra |
| Un lector apurado se lleva la historia | Los subtítulos son frases completas, y las cifras clave están en tamaño grande |
| Un lector exigente puede auditarla | Capítulo de metodología con las decisiones, los límites y los datos para descargar |
| Funciona en celular | Una sola columna, botones grandes, gráficos que se adaptan al ancho del contenedor |
| Las cifras no se desincronizan | Ninguna cifra escrita a mano: todas salen de `cifras.json`, que genera el script de análisis |
| Carga rápido | Sin fotos ni librerías pesadas; los gráficos se cargan como especificación + CSV |

## 2. De la hipótesis a la web: cómo se encadena todo

```
HIPÓTESIS (E01, corregida en E05)
   el lugar en la lista se asocia al resultado, incluso a gasto parecido
        │
        ▼
DATOS (E02)  resultados + posición  ×  gasto declarado  → 2.515 candidaturas
        │
        ▼
ANÁLISIS (E05)  01_preparar_datos.py
   · se descartan las listas de 1 y 2 nombres          → 435 listas, 2.091 candidaturas
   · el gasto se mide como parte del gasto de la lista  → share_gasto
   · tres pruebas: azar, regresión, duelo              → resumen_cifras.json
        │
        ├──────────────► VISUALIZACIONES (02_visualizaciones_altair.py)
        │                 vis_01 patrón · vis_02 duelo · vis_03 equivalencia · vis_04 regiones
        │
        ├──────────────► TEXTOS: un capítulo por prueba, en el orden del razonamiento
        │
        └──────────────► WEB (docs/)  index.html + estilo.css + app.js
                          las cifras de los textos se leen de cifras.json
```

**La correspondencia capítulo a capítulo** entre el wireframe de la E04 y lo implementado:

| Wireframe E04 | Implementado en E05 | Cambio |
|---|---|---|
| 00 Portada | Portada | Se agregó la papeleta dibujada en CSS al costado |
| 01 Menú | Barra fija con menú y avance de lectura | De pantalla aparte a barra permanente: ocupa menos y acompaña todo el scroll |
| 02-03 Cap. 1 Elige a ciegas | Capítulo 01, papeleta interactiva | Se mantiene. Se agregó el remate honesto: un caso no prueba nada |
| 04 Cap. 2 El efecto | Capítulo 02, Vis. 1 | La cifra de portada cambió: ya no es "204 de 302 electos" sino la prueba contra el azar, que es más limpia |
| 05 Cap. 3 ¿Y la plata? | Capítulos 03 y 04 | **Se partió en dos**: el duelo (la objeción) y la equivalencia (cuánto vale). Eran dos ideas en una pantalla |
| 06 Cap. 4 Las excepciones | Capítulo 06, fichas | De carrusel a grilla con filtros: el carrusel escondía casos |
| 07 Cap. 5 Tu región | Capítulo 05, Vis. 4 | De mapa coroplético con buscador a tira de 16 franjas norte-sur |
| 08 Crónicas | — | **Eliminado.** Las crónicas individuales de la E04 quedaron incorporadas al cuerpo del reportaje |
| 09 Cierre | Cierre | Se mantiene |
| 10 Metodología | Cómo lo hicimos | Se mantiene, en acordeón |

## 3. Uso de inteligencia artificial

Usamos un asistente de IA (Claude) como apoyo en esta entrega.

### A. Decisiones nuestras implementadas en código

| Decidimos nosotras | Le pedimos a la IA | Qué hicimos después |
|---|---|---|
| Que el reportaje abriera con una papeleta real, que el lector marcara un nombre sin saber nada y que recién después se encendieran los electos | El CSS de la grilla de 13 listas y el JavaScript del botón y del recorrido | Ajustamos la velocidad del recorrido hasta que alcanzara a mostrar a los electos del final de la papeleta |
| Que la papeleta fuera la de **Antofagasta** y no la de Arica | — | Decisión editorial del equipo. Arica es la más larga del país con 125 nombres, pero Antofagasta deja ver el hallazgo completo sin ayuda: de sus 8 electos, 7 iban primeros en su lista y el octavo venía segundo. El reportaje entero cabe en la primera pantalla |
| El orden de los capítulos: el hallazgo primero y la objeción del profesor en el medio, no al final | — | Decisión editorial del equipo. La propuesta inicial iba de lo general a lo particular y la movimos |
| Que el menú dejara de ser una pantalla aparte y pasara a ser una barra fija con avance de lectura | El CSS y el JavaScript de la barra | Revisamos que las secciones entraran enteras hasta 600 píxeles de ancho |
| Que las excepciones se vieran como fichas y no como carrusel, porque el carrusel escondía casos | El HTML y el CSS de las fichas | Elegimos qué casos destacar |
| Que el mapa coroplético se reemplazara por una tira de 16 franjas de norte a sur | La especificación del gráfico | Decidimos el orden geográfico y qué se destacaba |
| Que los subtítulos fueran frases completas y el texto fuera directo, sin tecnicismos | — | Reescritura del equipo sobre los borradores |

### B. Qué NO hizo la IA

Los datos son del Servel y de la BCN, y la limpieza es la de nuestra Entrega 02. La hipótesis, las preguntas, la elección del tema, la decisión de qué mostrar y qué dejar fuera, y la responsabilidad por lo que afirma el reportaje son del equipo.

### D. Cómo verificamos lo que publicamos

- Verificación independiente de todas las cifras con `05_verificar_cifras.py`, que rehace el cruce desde las bases originales y recalcula cada número publicado sin reutilizar el código que lo produjo. Encontró tres errores en el texto, los tres corregidos (puntos 10 y 11 de la tabla siguiente, más un rango atribuido al grupo equivocado).
- El reparto de cupos de 2021, que reconstruimos porque el Servel no publica quién salió electo, se contrastó corriendo el mismo programa sobre 2024: acertó 299 de los 302 electos.
- Dos correcciones técnicas sobre el código generado, descritas en el punto 4.

## 4. Problemas encontrados y soluciones

| # | Problema | Solución |
|---|---|---|
| 1 | **El gasto y los votos estaban en unidades distintas.** Comparábamos pesos absolutos contra porcentaje de votos dentro de la lista. Eso achicaba la correlación y hacía ver el gasto como poco importante | Medir el gasto como **parte del gasto de la lista**. Sobre las mismas 2.091 candidaturas, la correlación pasa de 0,40 (en pesos) a 0,63 (como parte del gasto de la lista). Las dos variables quedaron en la misma lógica: el reparto interno de la lista |
| 2 | **La objeción del profesor no tenía respuesta.** Si los partidos ponen arriba a su mejor carta, el patrón podría ser solo eso | Construir el duelo: quedarse con las 246 listas donde el primero **no** es el que más gastó, y comparar a los dos dentro de la misma lista |
| 3 | **Probamos si los partidos ordenaban por apellido.** Si algunas listas estuvieran ordenadas alfabéticamente, en esas el orden sería independiente del mérito y tendríamos un experimento natural | Revisamos las 435 listas: el 19,6% de las de 3 nombres está en orden alfabético, contra un 16,7% esperable por azar; en las de 4 nombres, 2,9% contra 4,2%. **No hay orden alfabético**: el orden es siempre una decisión. La idea se descartó, pero el chequeo sirvió para afirmar que la posición es deliberada |
| 4 | **El canal `y2` de Vega-Lite no acepta `type`.** El gráfico del duelo se dibujaba igual, pero el validador tiraba siete advertencias | Sacar `type` de `y2` (en Altair, usar `alt.Y2('campo')` en vez de `'campo:Q'`) |
| 5 | **Los títulos de los ejes se duplicaban.** En los gráficos de varias capas, cuando dos capas usan campos distintos en el mismo eje, Vega-Lite junta los dos títulos: el eje quedaba "% de los votos de su lista, parte_justa" | Repetir el mismo título en todas las capas que comparten escala |
| 6 | **Vega-Lite no acepta dos parámetros con el mismo nombre.** Al poner el filtro de los botones en las tres capas del primer gráfico, el parámetro quedaba declarado tres veces | Declarar el parámetro en una sola capa; las otras solo aplican el filtro. El parámetro es visible para todas las capas |
| 7 | **No se consiguió un archivo de geometrías de Chile liviano** para el mapa | Reemplazarlo por la tira de 16 franjas ordenadas de norte a sur. Además de pesar menos, no deforma el dato |
| 8 | **Riesgo de que el texto y los datos se desincronicen.** Si corregimos un cálculo, hay que acordarse de cambiar el número en cinco lugares del HTML | `01_preparar_datos.py` genera `resumen_cifras.json` y `app.js` inserta cada cifra en su lugar. El número escrito en el HTML queda solo como respaldo para cuando no hay JavaScript, y la consola avisa si no coincide con el dato real |
| 9 | **El Servel publica los CORE 2021 mesa a mesa, sin marcar quién salió electo.** Sin esa lista no se podía medir el control por cargo previo | Reconstruirla: sumar los votos de las 2.742 candidaturas de 2021 y repartir los cupos como manda la ley (cifra repartidora entre listas y después entre subpactos, partidos e independientes). Para saber si el programa reparte bien lo corrimos sobre 2024, donde sí sabemos el resultado: acertó 299 de los 302 electos. Los tres que falla son listas donde la base trae el subpacto de otra forma |
| 10 | **Una cifra estaba mal expresada.** El texto decía que el que más gastó invirtió "2,2 veces" lo del primero, al lado de las dos medianas, $8,2 y $3,1 millones, que dividen 2,6. Eran dos estadísticas distintas puestas como si fueran la misma: el 2,2 es la mediana de la razón lista por lista y el 2,6 es la razón de las medianas | Dejar el 2,6, que es el que corresponde a los dos números que están a la vista. Lo detectó la verificación general de cifras |
| 11 | **Un multiplicador medía otra cosa que la frase.** Decíamos que estar en el cargo "pone en la punta ocho veces más seguido", que es una afirmación por persona, pero el 8,2 compara la composición de los primeros lugares contra la del resto de los nombres | Calcularlo por persona: de los 85 consejeros que se repostularon, 58 quedaron primeros (68,2%) contra un 18,8% del resto. Son 3,6 veces. El texto ahora muestra los dos porcentajes en vez de un multiplicador |
| 12 | **El recorrido guiado de la papeleta no llegaba al final.** Al apretar el botón de los electos, la página bajaba sola para mostrarlos, pero se arrastraba y se detenía a mitad de camino | El CSS declara `scroll-behavior: smooth` para los enlaces internos, así que cada `scrollTo` del recorrido abría su propia animación del navegador y las animaciones se peleaban. Se apaga esa propiedad mientras dura el recorrido y se devuelve al terminar |

## 5. Pruebas realizadas

### Hechas

| Prueba | Resultado |
|---|---|
| **Cruce de las bases**: que no se perdiera ninguna candidatura | Las 2.515 cruzaron; el script tiene un `assert` que lo verifica cada vez que corre |
| **Recalcular las cifras de las entregas anteriores**: que la correlación gasto-votos de la E03 siguiera dando lo mismo | r = 0,237 sobre las 2.515 candidaturas. Coincide con el 0,24 de la E03 |
| **Chequeo de las especificaciones de los gráficos**: que todos los campos que usan existan en su CSV, que no haya parámetros repetidos ni mal ubicados, y que ningún dato se salga de los rangos declarados en las escalas | Sin errores. Detectó los problemas 4, 5 y 6 de la tabla de arriba |
| **Dibujar los cinco gráficos** en el editor oficial de Vega-Lite para ver que se vieran como queríamos | Los cinco se dibujan correctamente, con sus botones, leyendas y líneas de referencia |
| **Revisión de cada cifra del texto contra la base** | Todas las cifras del reportaje salen de `resumen_cifras.json`, que se genera desde la base. No hay ninguna escrita a mano |
| **Separación de capas**: que no quedaran estilos dentro del HTML | Cero atributos `style` en `index.html` |
| **Verificación independiente de todas las cifras** (`05_verificar_cifras.py`): rehacer el cruce desde las bases originales y recalcular cada número publicado, sin reutilizar el código que los produjo | Las 57 cifras de `resumen_cifras.json` coinciden exactamente. De los números escritos a mano en el texto aparecieron tres problemas, los 10 y 11 de la tabla de arriba más un rango atribuido al grupo equivocado, los tres corregidos |
| **Reparto de cupos de 2021 contrastado contra 2024**: correr el mismo programa sobre la elección cuyo resultado sí conocemos | Acertó 299 de 302 electos (99,0%) |
| **Medición de los cortes de línea** de la bajada a 1.280, 1.100, 900 y 760 píxeles | Tres líneas parejas en los cuatro anchos, sin preposiciones colgando al final ni palabras solas |
| **Medición del índice de secciones** de 1.280 a 600 píxeles | Las diez secciones entran enteras sin deslizar en todo ese rango; bajo 600 la tira se desliza sola y centra la sección encendida |
| **Contraste de color sobre fondo oscuro** | El verde del proyecto sobre la banda oscura daba 4,44 a 1, bajo el mínimo exigido para texto. Se agregó una variante viva del mismo verde, que da 9,0 a 1 |
| **Carga de los gráficos al bajar por la página** | Los cinco se dibujan al cargar, en reposo, para que ninguno aparezca en blanco; la animación de crecimiento sigue atada a que el gráfico entre en pantalla |

