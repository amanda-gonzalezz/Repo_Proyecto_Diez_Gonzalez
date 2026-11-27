# Diseño de la historia

**Proyecto:** Primero en la lista · COM-208 · Fernanda Diez y Amanda González

## 1. Estructura narrativa

La webstory se lee haciendo scroll, de arriba abajo, en **diez capítulos**. La estructura sigue una idea simple: **primero el lector siente el problema, después ve el patrón, después nosotras mismas lo ponemos en duda dos veces, y recién ahí viene la conclusión.**

| # | Capítulo | Qué pregunta responde | Recurso principal |
|---|---|---|---|
| — | **La papeleta** | ¿Cómo se siente votar sin conocer a nadie? | Papeleta interactiva real de Antofagasta: 85 nombres, 13 listas, 8 cupos |
| — | Portada | — | Título, bajada y lluvia de lápices |
| 2 | **¿Cómo se cuentan los votos de esa papeleta?** | ¿Qué decide quién sale electo? | Gráfico del reparto de cupos |
| 3 | **Quién decide el orden** | ¿Quién pone a cada quien donde está? | La ley: el orden de las listas se sortea, el de los nombres lo escribe el partido |
| 4 | **Siete de cada diez listas las gana el de arriba** | ¿Existe la ventaja de ir primero? | Vis. 1 y Vis. 4, más la regla del azar y la lista de dos nombres interactiva |
| 5 | **¿Y si arriba van los que gastaron más?** | ¿No será que el partido pone arriba al que tiene más plata? | Vis. 2, el duelo |
| 6 | **¿Y si arriba van los que ya eran consejeros?** | ¿No será que pone arriba a los que ya están en el cargo? | Vis. 5, el control por cargo previo |
| 7 | **Cuánto pesa el primer lugar, traducido a plata** | ¿Cuánta plata equivale a ir primero? | Vis. 3 y la cifra de $8,6 millones |
| 8 | **Los que rompen la regla** | ¿Quiénes son las excepciones? | Fichas de casos |
| 9 | **Reflexiones** | ¿Por qué importa? | Lluvia de signos de interrogación y la pregunta final |
| 10 | **Cómo lo hicimos** | Metodología, fuentes y límites | Preguntas y un libro de fuentes que se abre |

### Por qué este orden y no otro

**Los capítulos 5 y 6 son los que definen la estructura.** Podríamos haber ido de lo general a lo particular, como teníamos planeado en la E01: existe el efecto, cuánto vale, dónde pesa más. Pero la retroalimentación de la Entrega 02 dejó clara cuál era la objeción que iba a hacer cualquier lector informado: *las listas las arman los partidos y ponen arriba a su mejor carta*. Si esa objeción queda para el final, el lector la carga encima durante todo el reportaje y no cree nada de lo anterior.

Así que la pusimos en el medio y la partimos en sus dos formas concretas, un capítulo para cada una:

- **La plata** (capítulo 5). Sí, los partidos tienden a respaldar con gasto a quien ponen arriba: pasa en el 43,4% de las listas. En el 56,6% restante se puede mirar un duelo limpio, y ahí el lugar gana dos de cada tres veces.
- **El cargo previo** (capítulo 6). Sí, los partidos ponen arriba a los consejeros en ejercicio: de los 85 que se repostularon, 58 quedaron primeros. Pero son 58 listas de 435, y sacándolas el patrón casi no se mueve.

Los dos capítulos tienen deliberadamente la **misma forma**: un título que es la objeción en forma de pregunta, una bajada que dice con qué se va a probar, el dato que le da la razón a la sospecha, y después la medición que la descarta. **La duda es parte de la historia, no una nota al pie**, y el lector aprende el método viéndolo funcionar dos veces.

**El primer capítulo no prueba nada, y eso es a propósito.** La papeleta interactiva usa la lista real de Antofagasta y después de que el lector marca un nombre le muestra qué pasó de verdad con esa persona. Recién después aparece el botón que enciende a los ocho electos, y la página lo lleva de vuelta arriba y recorre la papeleta entera hacia abajo para que los vea pasar: siete de los ocho iban primeros en su lista. El texto remata diciendo que *"una papeleta no prueba nada"* y que por eso hay que mirar las del resto del país. Es la manera más honesta de empezar y además instala el método del reportaje en una frase.

**El capítulo 8 va casi al final** porque las excepciones solo son interesantes cuando ya se entendió la regla. Ahí incluimos las dos puntas: los que ganaron sin ir primeros y sin plata, y los que gastaron 70 millones y no entraron.

**El capítulo 9 se llama "Reflexiones" y no "Conclusiones"** porque no cierra: dice que nada de esto es ilegal, que la próxima elección es en 2028 y que el orden lo van a decidir los partidos otra vez, en reuniones que nadie publica. Por eso ahí llueven signos de interrogación.

## 2. El recorrido del usuario

Del mapa de viaje de la Entrega 04 salieron dos recorridos, construidos sobre los dos arquetipos:

**Camila (usuaria media, profesora, 31 años, votó CORE sin conocer a nadie).** Entra por la portada y baja. Cada capítulo responde una pregunta y la empuja al siguiente. El punto más bajo de su viaje emocional sigue siendo el momento en que se entera de que lo que ella hizo —marcar al primero— es lo que hicieron millones, pero ahora ese golpe está mejor repartido: llega en el capítulo 2 y el 3 le da algo que hacer con esa información en vez de dejarla ahí.

**Rodrigo (usuario extremo, asesor electoral que arma listas).** Usa el menú de arriba para saltar directo a "Cómo lo hicimos", abre el acordeón de las decisiones de método, revisa los límites y descarga el CSV. No necesita pasar por la papeleta. Por eso el menú está fijo y la metodología es un capítulo con nombre propio y no un pie de página.

**Lo que se agregó pensando en ellos:**

- **Barra fija con índice de secciones y avance de lectura.** Arriba van las diez secciones del reportaje, con nombres cortos que no adelantan ningún resultado: Papeleta, Recuento, Sorteo, Listas, Duelos, Reelección, Cuánto pesa, Casos, Reflexiones, Método. La sección en la que va el lector se enciende en azul sola, y cualquiera se puede apretar para saltar ahí. Abajo de la barra, una línea azul muestra cuánto falta. En un reportaje largo, saber dónde vas y cuánto queda es lo que evita que lo cierren. Medimos que las diez entren enteras, sin deslizar, de 1.280 a 600 píxeles de ancho; más abajo la tira se desliza sola para mantener a la vista la sección encendida.
- **Un punto gris entre sección y sección** del índice. Sin él, los nombres cortos leídos de corrido formaban frases que nadie escribió.
- **Notas de "qué mirar".** Cada gráfico tiene al lado un párrafo corto, en tipografía de máquina de escribir y con una línea de color al borde, que dice qué hay que mirar. Es para Camila, que no lee gráficos todos los días.
- **Gráfico fijo con texto que avanza** en el capítulo 3: el gráfico del duelo se queda pegado arriba mientras el texto pasa por sus cuatro pasos. Así el lector no tiene que subir y bajar para entender de qué le están hablando.
- **Todo se puede descargar.** La base completa, los datos de cada gráfico y las especificaciones de los gráficos.
- **Un recorrido guiado, una sola vez.** En la papeleta del comienzo, al apretar el botón de los electos la página sube al inicio de la hoja y la recorre entera hacia abajo, a unos 470 píxeles por segundo, mientras cada electo se enciende al entrar en pantalla. Es la única forma de que se vean los ocho: la papeleta mide tres pantallas y desde arriba solo asoman los primeros tres. El recorrido se corta al primer movimiento de rueda, de dedo o de tecla, porque una página que no te devuelve el control es peor que una que no se mueve.

## 3. Crónica y textos

### Estilo

Escribimos en **tercera persona, con frases cortas y palabras comunes**. Nada de "dicha candidatura", "en el marco de", "cabe destacar". La regla que nos pusimos: si una frase se puede decir con menos palabras, se dice con menos; y si una idea necesita un tecnicismo, el tecnicismo se explica en la misma frase en que aparece. Por ejemplo, no decimos "variable de control normalizada", decimos "qué parte del gasto de su lista puso cada candidatura".

El tono es el de alguien que está explicando algo que acaba de descubrir y que todavía le parece raro. Por eso aparecen frases como *"es la objeción más razonable a todo lo anterior"* o *"primero hay que admitir que la objeción tiene base"*: muestran el razonamiento en vez de esconderlo.

### Titular y bajada

- **Titular: "Primero en la lista, primero en los votos."** Dos partes paralelas, la segunda confirma la primera. Dice el hallazgo completo sin cifras y se entiende antes de leer nada más. En pantalla, la segunda línea va en azul, que es el color del orden en todo el reportaje: el titular enseña el código de color antes de que haya un gráfico.
- **Bajada:** mete las tres cifras que sostienen el reportaje (dos de cada tres electos, 435 listas, dos de cada tres duelos) y adelanta el conflicto con la plata.

### Subtítulos

Cada capítulo tiene un número grande en contorno, una etiqueta corta en mayúsculas y un subtítulo que es una frase completa, no una categoría: *"El primero de la lista se lleva el doble que el segundo"*, *"«El partido pone primero al más fuerte»"*, *"¿Cuánta plata hay que gastar para compensar no ir primero?"*. Un lector que solo pasa el scroll leyendo subtítulos se lleva igual la historia entera.

### Cómo la redacción refuerza los gráficos

- **Antes de cada gráfico** va la nota de qué mirar; **después**, el pie con la fuente y el tamaño de la muestra. El lector nunca se encuentra un gráfico sin instrucciones ni termina sin saber de dónde salió.
- **Las cifras grandes del texto repiten exactamente lo que muestra el gráfico que viene**, con las mismas palabras. El 69,4% aparece como cifra enorme, después en el gráfico, después en la metodología.
- **El destacador amarillo** se usa muy poco: solo en tres frases de todo el reportaje, las que queremos que alguien recuerde al día siguiente.
- **Ninguna cifra está escrita a mano en el HTML.** Todas salen del archivo `cifras.json` que genera el script de análisis, y el JavaScript las inserta al cargar la página. Además, si el número escrito en el HTML como respaldo no coincide con el dato real, la consola del navegador avisa. Así el texto y los datos no se pueden desincronizar.

## 4. Decisiones sobre los elementos visuales

La identidad de la Entrega 04 salió de un objeto: la papeleta. Esa idea se mantiene porque es buena y porque está justificada. Lo que cambió en esta entrega es **cómo se ejecuta**: la misma idea, pero con más carácter.

### Qué se mantuvo

- **El objeto.** Fondo claro tipo papel, texto negro, casillas, números correlativos, listas de nombres. La página se parece a lo que está contando.
- **El azul de lápiz pasta (`#2340D8`)** como color de acento y la regla de usarlo poco: si algo está en azul es porque va primero en su lista. El color es parte del dato.
- **El amarillo destacador (`#F5DF4D`)** para resaltar frases, nunca como color de letra.
- **El verde (`#1E8C5A`)** para todo lo que tiene que ver con plata.
- **La regla 60-30-10** de la Clase 10: 60% papel, 30% tinta, 10% azul.
- **La casilla con la raya de voto** como ícono: aparece en el logo, en la barra superior, en las etiquetas y como viñeta.

### Qué cambió, y por qué

| Elemento | Antes (E04) | Ahora | Razón |
|---|---|---|---|
| Tipografía de títulos | Poppins Bold | **Archivo Black** | Poppins es redonda y amable. La historia es sobre poder y reparto de votos, no sobre amabilidad. Archivo Black es una grotesca densa y angosta: aprieta más texto en el mismo ancho y da un aire de prensa |
| Tipografía de datos | Courier New | **Courier Prime** | Misma idea de documento oficial escrito a máquina, pero diseñada para pantalla: Courier New en pantalla queda rala y con poco contraste |
| Fondo | Blanco puro `#FFFFFF` | **Papel cálido `#F2EFE6`** | El blanco puro es el fondo por defecto de todas las webs. Un papel apenas crema se parece más a una papeleta real y cansa menos la vista en un texto largo |
| Cifras | Cifra grande dentro del texto | **Cifras a pantalla completa**, de hasta 11 rem | El dato tiene que funcionar como imagen: el 69,4% se ve antes de leerse |
| Gráficos | Imagen dentro de la columna de texto | **A sangre, con marco negro y sombra azul sólida** | Los gráficos son el reportaje, no una ilustración del reportaje |
| Trama de fondo | Patrón de casillas en portada | **Grilla de casillas en toda la página**, muy tenue | Une todas las secciones con el mismo material y refuerza la metáfora del papel cuadriculado |
| Capítulos | Numerados en el menú | **Número gigante en contorno** | Da ritmo al scroll y permite saber dónde se está sin leer |
| Sonido | — | **Un lápiz que marca**, sintetizado en el navegador | La papeleta se marca con lápiz, y el sonido lo hace físico. Se puede apagar desde la barra, con un parlante dibujado que muestra si está encendido |
| Movimiento de fondo | — | **Tres lluvias**: lápices en la portada y en la metodología, billetes en el capítulo de la plata, signos de interrogación en Reflexiones | Cada una dice de qué habla su capítulo sin escribirlo. Los signos bajan casi derechos: un signo girando sobre sí mismo deja de leerse como signo |
| Fuentes | Lista al pie | **Un libro cerrado que se abre** al llegar | La metodología es el capítulo que menos gente abre. Un libro con lomo amarillo y hojas apiladas invita a mirarlo; la tapa espera tres cuartos de segundo con el libro ya en pantalla antes de girar, para que se alcance a ver que era un libro |

### Fotografía e ilustración

En la E04 planeamos fotografía documental en blanco y negro (manos, lápices, urnas) sin caras de candidatos. **En esta versión no hay ninguna fotografía**, por una razón práctica y una editorial. La práctica: no conseguimos fotos propias ni de archivo con licencia clara, y poner una foto sin derechos resueltos en un reportaje sobre transparencia sería incoherente. La editorial: al trabajar la página nos dimos cuenta de que una foto de una urna no agrega información y compite con los gráficos. En su lugar, el peso visual lo llevan la papeleta dibujada de la portada —hecha con HTML y CSS, no es una imagen— y las cifras grandes.

Si conseguimos fotos propias para la entrega final, irían en los descansos entre capítulos, no sobre los gráficos.

### Todo esto se apaga solo

Cada animación de la página pregunta por `prefers-reduced-motion` antes de arrancar. Si el lector pidió menos movimiento en su sistema operativo, no hay lluvias, ni cortina de entrada, ni recorrido guiado, ni barras que crecen: la página queda quieta y el contenido es exactamente el mismo. Nada de lo que se mueve lleva información que no esté escrita.

### Accesibilidad y pantallas

- Contraste alto en todo el texto (negro `#14110F` sobre papel `#F2EFE6`).
- El color nunca es el único portador de información: el gráfico del duelo tiene leyenda escrita, las fichas tienen un sello con la palabra "Electo" o "No electo", y los gráficos tienen etiquetas de texto.
- Los botones de la papeleta son botones de verdad (`<button>`), así que funcionan con teclado y con lector de pantalla.
- En celular todo baja a una columna, las opciones de la papeleta crecen para el dedo y el gráfico del duelo se queda pegado arriba mientras el texto avanza.
- Quien tenga activado "reducir movimiento" en su sistema no ve las animaciones.

## 5. Separación de capas

El código está dividido como pide el enunciado:

- **`docs/index.html`** — solo contenido y estructura: los capítulos, los textos, los contenedores vacíos de los gráficos y los enlaces de descarga.
- **`docs/css/estilo.css`** — toda la presentación: variables de color y tipografía, las piezas que se repiten (cifras, notas, fichas, botones), cada sección en el mismo orden en que se lee, y al final las reglas para tablet y celular.
- **`docs/js/app.js`** — solo comportamiento, en seis bloques: las cifras, la papeleta interactiva, los gráficos, las fichas, la barra de lectura y los pasos del duelo.

No hay estilos dentro del HTML salvo tres anchos de título, y no hay textos dentro del JavaScript salvo los que se arman con datos (la papeleta y las fichas se construyen desde sus JSON, porque son contenido que viene de la base).
