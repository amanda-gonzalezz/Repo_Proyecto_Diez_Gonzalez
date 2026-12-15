# Proceso de desarrollo y uso de IA

**Primero en la lista, primero en el cargo** · COM-208 · Fernanda Diez y Amanda González
Segundo semestre de 2026

---

## 1. Síntesis del proceso

### Investigación y datos

Partimos de un paper: Morales Quiroga y Becerra (2018), que midió el efecto de la posición en la
papeleta en las elecciones de concejales de 2008 y 2012. Nos preguntamos si eso pasaba también en la
elección de consejeros regionales, que es un cargo mucho menos conocido y con papeletas mucho más
largas, y si seguía pasando en 2024.

Trabajamos con dos bases públicas del Servel: los resultados de la elección de consejeros
regionales de 2024 y el reporte de ingresos y gastos electorales. La segunda viene consolidada
con las cuatro elecciones de 2024 juntas, así que hubo que filtrar solo a los candidatos a
consejero. El cruce fue por nombre completo y circunscripción, y no salió solo: las dos bases
escriben los nombres distinto, con y sin segundo apellido, con y sin tildes, a veces con el orden
cambiado. Los que no calzaban exacto los revisamos a mano. El resultado es una sola base con
2.515 candidaturas de 66 circunscripciones.

Enviamos además una Solicitud de Transparencia a Servel pidiendo un desglose más detallado del
gasto por candidato. Trabajamos con el reporte consolidado público.

### La decisión metodológica que cambió el reportaje

La propuesta original comparaba a todos los candidatos del país entre sí, en un gráfico de
dispersión de posición contra votos. Al construirlo vimos que esa comparación no sirve: un
candidato en Santiago y uno en Aysén no compiten por lo mismo ni enfrentan al mismo electorado.

Cambiamos la unidad de análisis a **la lista**. Dos candidatos de la misma lista compitieron en
la misma circunscripción, por los mismos cupos, el mismo día, ante los mismos votantes, dentro
del mismo pacto. Lo único que los distingue es el orden en que están impresos. Esa decisión
reordenó la medición entera y, con ella, la estructura del reportaje.

De ahí salieron los criterios de muestra:

- Las 110 listas de un solo nombre quedan fuera de todo: si hay un solo candidato va primero por
  obligación y no hay con quién compararlo.
- Las 157 listas de dos nombres sirven solo para saber si el primero fue el más votado. Con dos
  nombres no se puede separar el efecto del orden del simple hecho de ser uno de dos.
- Las 435 listas de tres nombres o más, con 2.091 candidaturas, son la muestra de trabajo.
- El contrafactual del azar se calcula lista por lista como 1 dividido por su tamaño, y no con un
  promedio general, porque el azar no es el mismo en una lista de 3 que en una de 12.

### Análisis

El hallazgo central: en 302 de las 435 listas el más votado fue el que iba primero, el 69,4 %,
contra un 23,7 % que daría el azar. Son 199 listas de más.

Después le quitamos al orden sus dos explicaciones alternativas:

- **El dinero.** Aislamos las 246 listas donde el primer nombre y el mayor gastador son personas
  distintas. El primero igual ganó 161 veces, el 65,4 %.
- **El cargo previo.** 134 consejeros en ejercicio se repostularon y encabezan 84 de las 435
  listas, donde ganan 70 veces. Al sacar esas 84 quedan 351, y ahí el primero gana 232, el 66,1 %.

Y el contrapeso: de los 302 consejeros electos, 98 no iban primeros, pero 70 de esos 98 iban
segundos o terceros.

### Escritura y diseño

Definimos la estructura de capítulos, los textos y la identidad visual antes de escribir código.
La estructura está pensada como una demostración, donde cada capítulo responde una objeción al
anterior, y está documentada en
[`diseno-historia/analisis_diseno.md`](diseno-historia/analisis_diseno.md).

### Implementación

El sitio es HTML, CSS y JavaScript escritos a mano, con las tres capas separadas en archivos
distintos, y Vega-Lite para el gráfico regional, que se genera con Python y Altair. No usamos
framework ni generador de sitios.

---

## 2. Especificación: qué debía comunicar y cómo debía comportarse

Esto es lo que definimos antes de implementar, y contra lo que revisamos el resultado.

### Qué debía comunicar

1. Que elegir en una papeleta de consejeros regionales es decidir casi sin información.
2. Que el lugar donde está impreso un nombre mueve votos por sí solo, y cuánto.
3. Que eso no se explica por el dinero ni por el cargo previo.
4. Que hay excepciones, y que las excepciones tampoco vienen de abajo de la lista.
5. Que no podemos afirmar causalidad, y por qué.

### Cómo debía comportarse

- Una sola página, desplazamiento vertical, sin rutas alternativas.
- La papeleta de apertura tenía que ser interactiva y usar datos reales, no una imagen.
- Cada cifra del texto tenía que venir de la base, no estar escrita a mano en el HTML.
- Cada figura de las rejillas tenía que poder mostrar de quién se trata.
- Tenía que leerse en teléfono.
- Las animaciones tenían que apagarse con `prefers-reduced-motion`.
- Ninguna animación podía quitarle el control al lector sin devolvérselo al primer gesto.

---

## 3. Uso de IA: qué le pedimos y qué no

Usamos asistencia de IA (Claude) para la implementación técnica del sitio, que es el uso que el
enunciado permite. La división fue estricta y la mantuvimos durante todo el trabajo.

### Lo que no tocó la IA

La hipótesis. La búsqueda de fuentes y la selección de datos. La limpieza y el cruce de las
bases. La decisión de comparar dentro de la lista. Qué controles aplicar y en qué orden. Qué
listas entran en la muestra y cuáles no. Los cálculos y su verificación. El reporteo de los
cuatro casos del capítulo 7. Todos los textos periodísticos. La estructura narrativa. La
identidad visual. Qué se muestra y qué se deja fuera.

### Los principales encargos técnicos

| # | Qué pedimos | Qué entregó | Qué hicimos nosotras |
|:--|:--|:--|:--|
| 1 | Construir la papeleta de Antofagasta en HTML y CSS desde un JSON con los 85 candidatos | Estructura de la papeleta y estilos | Definimos qué información lleva cada candidato en la cédula y cuál no, para que el lector tenga la misma que tendría en la urna |
| 2 | Interacción de la papeleta: marcar, revelar posición y resultado, encender a los electos | JavaScript del comportamiento | Decidimos el orden de la revelación: primero el caso del lector, después los ocho |
| 3 | Insertar las cifras del texto desde un archivo en vez de escribirlas a mano | Sistema que lee `cifras.json` y rellena el HTML | Generamos `cifras.json` desde la base, con nuestros propios cálculos |
| 4 | Gráfico de barras por región con una marca de referencia del azar | Especificación Vega-Lite de tres capas | Definimos el orden norte a sur, el rango del eje y qué va en el globo informativo. Después lo rehicimos en Altair |
| 5 | Rejillas de las 246, las 351 y las 98 figuras, con nombre al pasar el cursor | Generadores en JavaScript desde JSON | Definimos el agrupamiento de cada rejilla y qué dice cada globo |
| 6 | Mapa esquemático de las 66 circunscripciones | Esquema en HTML y CSS | Decidimos que fuera esquema y no mapa a escala, y que lo dijera el pie |
| 7 | Animaciones de entrada de las piezas | Transiciones y observadores de pantalla | Pedimos que todas se apagaran con `prefers-reduced-motion` |
| 8 | Verificación del sitio renderizado en distintos tamaños | Capturas y pruebas automatizadas | Revisamos las capturas y reportamos lo que estaba mal |

---

## 4. Problemas, iteraciones y soluciones

Esta sección es el registro de lo que salió mal y cómo lo arreglamos. Está completa a propósito:
es la parte del proceso que muestra que revisamos el código en vez de darlo por bueno.

### Gráficos que entregaron un resultado equivocado

**El gráfico regional quedó angosto y comprimido.** Al subir el tamaño de letra del título, el
título pasó a ser más ancho que el contenedor y Vega achicó el área del gráfico para que cupiera.
Lo detectamos mirando la página, no el código. Solución: sacar el título de la especificación y
ponerlo en el HTML, donde el ancho no compite con el dibujo.

**Un error de aritmética publicado.** Un párrafo decía que en Antofagasta cinco listas se habían
quedado con asiento y ocho sin ninguno. Son siete con asiento y seis sin ninguno: una lista se
llevó dos cupos. Lo pescamos revisando la captura de la papeleta contra la base.

**Las figuras de una rejilla se desordenaron.** Al agregarle el nombre a cada figura, la rejilla
pasó a dibujarse en el orden de los datos y los colores quedaron mezclados. Solución: ordenar por
color antes de dibujar, para que los dos grupos se vean como dos bloques.

### Interacciones que no funcionaban

**El globo informativo de una rejilla no aparecía.** El cursor cambiaba a signo de pregunta pero
no salía nada. La causa era que el contenedor había quedado sin la clase que le daba posición de
referencia, así que el globo se posicionaba contra un elemento lejano y quedaba fuera de
pantalla. Solución: devolver la clase, y esta vez comprobar el comportamiento disparando eventos
de cursor reales en una prueba automatizada, en vez de leer el código y suponer.

**El cursor no era igual en todas las piezas.** Unas rejillas mostraban el cursor de ayuda y
otras no. Solución: una sola regla de CSS para todas.

**La animación del libro de fuentes quedaba rara.** Tres fallas juntas: la tapa casi no giraba
durante el primer tercio de la animación, el alto del bloque crecía antes de que la tapa se
moviera y el texto asomaba por detrás, y el título de la sección reaparecía a mitad del giro
cuando la tapa todavía decía otra cosa. Se corrigieron los tres tiempos.

**El recorrido automático de la papeleta iba muy rápido y daba un tirón al final.** La velocidad
estaba en unos 470 píxeles por segundo, demasiado para alcanzar a ver encenderse a los ocho. El
tirón era otra cosa: el código calculaba hasta dónde bajar una sola vez al principio y lo
recalculaba recién en el último cuadro, así que la diferencia acumulada se saldaba de golpe.
Solución: bajar a unos 260 píxeles por segundo, cambiar la curva de movimiento por una de
velocidad pareja con partida y llegada suaves, y recalcular el destino en cada cuadro.

**El recorrido se pasaba de largo y terminaba en el capítulo siguiente.** Al arreglar lo
anterior, una versión intermedia se quedaba con la medida más larga que hubiera visto y empujaba
de más. Además el punto de llegada estaba mal elegido desde antes: dejaba el remate pegado al
borde superior y abajo quedaba medio capítulo siguiente. Solución: acotar el recorrido para que
nunca pase del remate, y frenar antes, con el remate completo a la vista.

### Errores de código que rompieron el contenido

**Una etiqueta de negrita mal cerrada.** Al reescribir un párrafo del capítulo de método, una
etiqueta `<b>` quedó cerrada con `</strong>`. Para el navegador la negrita nunca se cerró y se
aplicó a todo el resto del capítulo. Lo vimos en la página publicada. Solución: cerrarla bien, y
revisar el balance de todas las etiquetas de énfasis de la página, no solo la de ese párrafo.

**Se borró un capítulo entero por error.** Una instrucción de sacar una sección del capítulo de
método se ejecutó sobre el capítulo completo. Lo detectamos de inmediato y lo restauramos desde
una copia del sitio, reponiendo también el enlace de navegación y verificando que las 12 fuentes
y los 4 subtítulos estuvieran todos.

**Un enlace roto.** El enlace al paper apuntaba a SciELO Colombia, que no responde. Lo cambiamos
por la página del artículo en el sitio de la revista, en la Universidad de los Andes, que es
además a donde lleva el DOI oficial.

### Cosas que abandonamos

**Números de capítulo que se dibujaban solos.** La animación dependía de una propiedad de CSS que
algunos navegadores descartan entera cuando aparece dentro de una animación, y el efecto era
dejar el número invisible. Después de varios intentos preferimos sacarla antes que arriesgar que
los números no se vieran el día de la entrega.

### Afirmaciones que corregimos por falta de respaldo

**"El nombre no le era nuevo a nadie en Concepción".** Es una afirmación que no podemos sostener
con datos y que además es falsa para mucha gente de Concepción. La sacamos.

**"Acá va el paso a paso" en el capítulo de método.** El capítulo no da un paso a paso, da las
decisiones que tomamos y de dónde sacamos cada cosa. Cambiamos la frase por lo que el capítulo
efectivamente hace.

**Un apodo mal atribuido.** El texto decía que un candidato era folclorista de un grupo llamado
Colivoro y que de ahí venía su apodo. Colivoro es su nombre artístico, no el del grupo. Corregido
con la fuente de prensa regional.

---

## 5. Pruebas finales

### Cifras

Todas las cifras del reportaje se recalcularon desde la base antes de publicarse, y están en
`cifras.json`, que el sitio lee al cargar. Los cuadres que verificamos:

| Qué | Resultado |
|:--|:--|
| 702 listas = 110 de un nombre + 157 de dos + 435 de tres o más | Cuadra |
| 435 listas = 302 ganadas por el primero + 133 | Cuadra |
| 351 listas sin consejero en ejercicio = 232 ganadas + 119 perdidas | Cuadra |
| 246 duelos contra el gasto = 161 + 85 | Cuadra |
| 98 electos no primeros = 46 segundos + 24 terceros + 28 más atrás | Cuadra |
| 302 consejeros electos repartidos en 66 circunscripciones y 16 regiones | Cuadra |
| Consejeros por región según la ley: 14, 16, 20, 28 y 34 | Cuadran las 16 |
| Antofagasta: 8 cupos entre 13 listas, 7 de los 8 electos iban primeros | Cuadra |
| El cuaderno de Altair reproduce la tabla regional publicada, fila por fila | Idéntica |
| Las tres visualizaciones de Altair se rehacen desde la base y dan 435, 302, 23,7 % y 246 (161 y 85) | Cuadran |

Verificamos además una coincidencia que puede confundir y la dejamos advertida en el capítulo 9:
el primero gana 302 de las 435 listas, y en esta elección se eligieron 302 consejeros. Son dos
cosas distintas que por casualidad dan el mismo número.

### Fuentes

Revisamos los 12 enlaces de la sección de fuentes. Uno estaba caído y lo reemplazamos. Las
referencias legales se verificaron contra el texto de la ley: Ley 19.175 artículos 96 y 97 para
la cifra repartidora y el reparto dentro de la lista, y Ley 18.700 artículos 23 a 25 para el
sorteo del orden de las listas en la cédula.

Corregimos también un dato de contexto: el sorteo del orden de las listas es **un solo acto
nacional**, hecho en audiencia pública el 1 de agosto de 2024, donde se asignan letras del
alfabeto a las 26 listas declaradas. Las papeletas se imprimen en orden alfabético de esa letra,
así que un solo sorteo fijó el orden de las 66 papeletas. Lo comprobamos además en nuestra propia
base: las 66 circunscripciones están ordenadas alfabéticamente por letra de lista.

### Visualizaciones

- El gráfico regional se regenera desde la base con el notebook de Altair, y sus chequeos
  imprimen 435 y 302.
- Cada rejilla se contó en el navegador: 246, 351 y 98 figuras, con los subtotales por color.
- El mapa de las 66 se verificó en el navegador: 66 casillas, 16 filas y suma 302.

### Interacción

- Los globos informativos se probaron disparando eventos de cursor reales sobre las figuras, no
  revisando el código.
- Las animaciones se verificaron con `prefers-reduced-motion` activado.
- El recorrido automático de la papeleta se probó a mano en el navegador, porque es una animación
  que depende del desplazamiento real de la página y no se puede comprobar de otra forma. El
  punto de llegada se calculó y verificó en tres tamaños de ventana: escritorio alto, escritorio
  bajo y teléfono.

### Lectura en teléfono

El sitio se revisó a 420 px de ancho. La papeleta pasa a una columna, el mapa de las 66 pone el
nombre de la región arriba de sus casillas, las rejillas achican sus figuras y el cuerpo baja a
17,5 px.

### Código

- Las tres capas están en archivos separados: `docs/index.html`, `docs/css/estilo.css` y
  `docs/js/app.js`.
- Se verificó el balance de todas las etiquetas de la página.
- Se verificó la sintaxis del JavaScript.
- Los archivos de datos que ya no usa ninguna pieza se eliminaron de `docs/datos/`.

---

## 6. Decisiones tomadas directamente por el equipo

Para que quede explícito, estas son las decisiones del proyecto y son todas nuestras:

1. La pregunta de investigación y la hipótesis.
2. Usar la elección de consejeros regionales y no otra.
3. Las dos fuentes de datos y la forma de cruzarlas.
4. **Comparar dentro de la lista y no entre candidatos del país.** Es la decisión que define el
   reportaje.
5. Dejar fuera las listas de un nombre y restringir la medición a las de tres o más.
6. Calcular el azar lista por lista y no con un promedio.
7. Medir "ganar la lista" por votos y no por cupos, y explicar por qué.
8. Controlar por gasto, que estaba en la hipótesis, y agregar el control por cargo previo, que no
   estaba.
9. Dejar los ceros de gasto tal como vienen en los cálculos generales, y usar solo cuentas
   aprobadas en cero cuando mostramos a alguien como ejemplo.
10. Cerrar con las excepciones en vez de con la conclusión.
11. Decir en el capítulo 8 que no podemos afirmar causalidad.
12. Sacar dos visualizaciones que complicaban la lectura sin agregar al argumento.
13. La voz de diario de trabajo y la primera persona del plural.
14. La identidad visual de papeleta hecha a mano y el significado de cada color.
15. Qué va en el reportaje y qué va en el capítulo de método.

---

## 7. Qué dejamos pendiente

- El análisis de regresión quedó fuera del reportaje. Calculamos el efecto de ir primero
  controlando por gasto, pero decidimos que un coeficiente no comunica a un lector general lo
  que comunica un conteo de listas. La cifra está en la base, no en el sitio.
- No pudimos identificar causalidad, y está dicho en el reportaje.
- La respuesta a la Solicitud de Transparencia no alcanzó a incorporarse.
