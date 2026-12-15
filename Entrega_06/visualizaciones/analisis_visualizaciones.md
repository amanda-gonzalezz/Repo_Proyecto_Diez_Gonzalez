# Análisis de las visualizaciones

**Primero en la lista, primero en el cargo** · COM-208 · Fernanda Diez y Amanda González

Este documento explica qué comunica cada pieza visual del reportaje, qué dimensión de los datos
muestra y por qué está donde está. El código, las bases y las imágenes de referencia están en las
subcarpetas de esta misma carpeta.

---

## El criterio que ordena todas las visualizaciones

Todas las piezas responden a la misma unidad de comparación: **la lista**. No comparamos
candidatos de distintas regiones ni de distintas listas, porque ahí se mezclan el tamaño del
padrón, la competencia local, el pacto y la elección entera. Comparamos a candidatos que
compitieron entre sí, en la misma lista, por los mismos cupos, el mismo día.

De eso se desprende una regla visual que se repite: casi todas las piezas cuentan **unidades
discretas**, no promedios. Una figura por lista, una casilla por circunscripción, un cuadrado
por caso. El lector puede contar lo que está mirando y la cifra del texto está ahí, dibujada.
Elegimos esa forma porque el hallazgo es de conteo, no de magnitud: no decimos que el primero
saca un 14 % más de votos, decimos en cuántas listas ganó.

---

## 1. Papeleta interactiva de Antofagasta

**Dónde:** pantalla de apertura, antes del título.
**Tipo:** reconstrucción interactiva, hecha en HTML, CSS y JavaScript.
**Datos:** `papeleta.json`, los 85 candidatos reales de la circunscripción de Antofagasta.

**Qué comunica.** No comunica una cifra: pone al lector en la situación del elector. La papeleta
muestra 85 nombres de 13 listas, con el número y el partido, y nada más. El lector tiene que
marcar uno sin más información que la que tendría en la urna.

**Qué pasa después.** Al marcar, el sitio le dice en qué lugar de su lista iba la persona que
eligió y si llegó o no al consejo regional. Después, un botón enciende a los ocho que salieron
electos y la página recorre sola la papeleta para que los vea prenderse en su posición. Siete de
los ocho eran el primer nombre de su lista.

**Por qué va primero.** El hallazgo del reportaje es contraintuitivo solo si antes se entendió
que elegir en esa papeleta es difícil. Si el lector llega al 69,4 % sin haber tenido la
experiencia de no reconocer ningún nombre, la cifra es una estadística más.

**Por qué Antofagasta.** Tiene 8 cupos y 13 listas, un tamaño que cabe en pantalla sin recortar
nada, y el resultado reproduce el patrón nacional sin ser un caso extremo.

---

## 2. Mapa esquemático de las 66 circunscripciones

**Dónde:** capítulo 2, en el párrafo que explica cómo se reparte el país.
**Tipo:** esquema en HTML y CSS, generado desde `circ66.json`.
**Datos:** las 66 circunscripciones, su región y cuántos consejeros elige cada una.

**Qué comunica.** Dos abstracciones que el párrafo pide imaginar en una sola frase: que son 66
zonas y que cada una elige entre 2 y 11 consejeros. Una casilla por circunscripción, las regiones
ordenadas de norte a sur, el número de asientos escrito adentro y el color más oscuro mientras
más elige.

**Qué no es.** No es un mapa a escala y el pie lo dice. Las casillas miden todas lo mismo. Lo
decimos en la pieza porque un lector podría leer el tamaño como superficie o como población, y
no es ninguna de las dos.

**Por qué está.** El capítulo 2 es el más expositivo del reportaje y el que más cuesta leer. Es
el único lugar donde aparece la geografía de la elección.

---

## 3. La regla de las 435 listas

**Dónde:** capítulo 4, justo después de enunciar el hallazgo.
**Tipo:** dos barras comparadas, en HTML y CSS, animadas al entrar en pantalla.

**Qué comunica.** La comparación central del reportaje: lo que daría el azar (23,7 %) contra lo
que pasó (69,4 %), con una línea de corte vertical en el valor del azar para que la diferencia
se vea como distancia y no como dos números sueltos. Abajo, la brecha en listas: 199 de más.

**Por qué dos barras y no una.** Un 69,4 % solo no dice nada sin su contrafactual. La pieza
existe para que el lector no tenga que calcular mentalmente contra qué se compara.

**Versión en Altair.** La misma pieza está generada también con Python y Altair, en
[`codigo/vis_05_regla_altair.py`](codigo/vis_05_regla_altair.py), con su CSV y su PNG. En el
sitio va la versión hecha a mano, porque las barras crecen desde cero cuando el bloque entra en
pantalla y eso una librería de gráficos no lo da.

---

## 4. vis_04 · Región por región (Python y Altair)

**Dónde:** capítulo 4, después de la regla.
**Tipo:** gráfico de barras horizontales con marca de referencia, generado con **Python y Altair**.
**Código:** [`codigo/visualizaciones_altair.ipynb`](codigo/visualizaciones_altair.ipynb) y
[`codigo/vis_04_altair.py`](codigo/vis_04_altair.py).
**Datos:** [`base_datos/vis_04_regiones.csv`](base_datos/vis_04_regiones.csv), 16 filas.
**Imagen:** [`imagenes/vis_04.png`](imagenes/vis_04.png).

**Qué comunica.** Que el patrón no es un promedio nacional que esconde regiones distintas: pasa
en las 16. Cada barra azul es el porcentaje de listas de esa región donde el más votado era el
primero. La marca negra sobre cada barra es lo que daría el azar **en esa región**, calculado con
los tamaños de lista de esa región y no con un promedio general. La distancia entre la marca y el
fin de la barra es lo que agrega el lugar.

**Las dos dimensiones.** La horizontal es la magnitud del efecto. La vertical es el territorio,
ordenado de norte a sur en vez de por valor, para que el lector pueda buscar su región y para que
se vea que no hay un patrón geográfico: La Araucanía arriba con 83,3 % y Aysén abajo con 33,3 %
no están cerca.

**Decisiones del gráfico.**
- El eje va de 0 a 100 con marcas solo en 0, 50 y 100. Las cifras exactas están escritas al final
  de cada barra, así que una grilla densa solo agregaría ruido.
- Las regiones no se ordenan por valor. Ordenarlas por valor habría hecho más fácil leer el
  ranking, pero habría roto la referencia geográfica, que es lo que la pieza quiere dar.
- El azar se dibuja como marca y no como segunda barra, para que el lector lea una sola longitud.
- Al pasar el cursor aparecen la región, el porcentaje observado, el del azar y cuántas listas
  de tres o más tiene esa región, que es lo que explica por qué Aysén, con 12 listas, se mueve
  más que la Metropolitana, con 69.

**Por qué Altair y no una imagen.** El notebook parte de la base limpia y rehace todo: filtra las
listas de tres o más nombres, calcula el porcentaje observado y el del azar, y escribe tanto el
CSV como la especificación Vega-Lite que el sitio carga. Si la base cambia, se corre de nuevo y
el gráfico del sitio queda actualizado. Los chequeos del notebook imprimen 435 y 302, las dos
cifras que usa el texto.

---

## 5. Las 246 listas donde el primero no era el que más gastó

**Dónde:** capítulo 5.
**Tipo:** rejilla de figuras, una por lista, en HTML, CSS y JavaScript.
**Datos:** `duelos246.json`.

**Qué comunica.** El control por dinero, que es el que la hipótesis ponía a prueba. Cada figura
es una lista donde el primer nombre y el mayor gastador son dos personas distintas. Azul si ganó
el que iba primero, verde si ganó el que más gastó. Quedan 161 azules y 85 verdes.

**Por qué una figura por lista.** Un porcentaje se olvida. 246 figuras en pantalla, con dos
tercios de un color, se ve antes de leerse. Al pasar el cursor por cada figura aparece quién ganó
ese duelo y en qué circunscripción, para que el lector pueda comprobar que detrás de cada figura
hay un caso real y no una categoría.

**Versión en Altair.** La misma pieza está generada también con Python y Altair, en
[`codigo/vis_06_duelos_altair.py`](codigo/vis_06_duelos_altair.py), como gráfico de unidades con
los mismos 246 cuadrados y el mismo orden por color. En el sitio va la versión hecha a mano,
porque la figura de persona, la cascada de entrada y el globo con los dos nombres y sus votos
son cosas que necesitábamos controlar al detalle.

---

## 6. Las 351 listas sin consejero en ejercicio

**Dónde:** capítulo 6.
**Tipo:** rejilla de 351 cuadrados, en HTML, CSS y JavaScript.
**Datos:** `resta_sin_inc.json`.

**Qué comunica.** El segundo control, el de la incumbencia, que no estaba en la hipótesis
original. De las 435 listas sacamos las 84 que encabeza un consejero en ejercicio y quedan 351.
En esas, el primero gana 251 y pierde 126, el 66,6 %.

**Por qué una rejilla y no barras.** El capítulo es una resta: 435 menos 84. Que la rejilla tenga
exactamente 351 cuadrados, y no una barra que representa 351, deja ver que lo que se restó es una
parte chica del total.

---

## 7. Los 98 electos que no iban primeros

**Dónde:** capítulo 7.
**Tipo:** rejilla de 98 figuras agrupadas en tres bloques, en HTML, CSS y JavaScript.
**Datos:** `los98.json`.

**Qué comunica.** El contrapeso del reportaje. De los 302 consejeros electos, 98 no iban primeros
en su lista. Los tres bloques son los que iban segundos (46), terceros (24) y más atrás (28).

**Por qué importa el agrupamiento.** 70 de los 98 iban segundos o terceros. La pieza muestra que
la excepción tampoco viene de abajo: viene de muy cerca de arriba. Al pasar el cursor aparecen el
nombre, la circunscripción y en qué lugar de su lista iba cada uno.

---

## 8. Fichas de los cuatro casos

**Dónde:** capítulo 7, después de la rejilla.
**Tipo:** fichas con una tira que dibuja la lista completa y marca el lugar del candidato.
**Datos:** `fichas.json`, con el reporteo propio de cada caso.

**Qué comunica.** Qué tenían en común los que ganaron desde abajo. La tira de cada ficha dibuja
los nombres de su lista como casillas y resalta la suya, para que la posición se vea antes de
leerse. El texto de cada ficha sale de prensa regional y de los registros de Servel.

**De dónde viene la idea.** Es la respuesta a la retroalimentación de la Entrega 03, que pedía
elegir una candidatura que se saliera del patrón y contar qué pasó en ese caso, y a la de la
Entrega 04, que sugería buscar una candidatura fuerte en otro puesto de la lista.

---

## Dos visualizaciones que sacamos, y por qué

Las dejamos documentadas porque la decisión de sacarlas es parte del proceso.

**Dispersión de posición contra porcentaje de votos, coloreada por tramo de gasto.** Era la pieza
central de la propuesta original. La sacamos por dos razones. La primera es metodológica: mezcla
candidatos de circunscripciones distintas, que es justamente la comparación que el reportaje
decidió no hacer. La segunda es de lectura: obliga a entender dos ejes y una escala de color
antes de entender el dato. La pregunta que ese gráfico quería responder, si el efecto sobrevive
al dinero, la responde mejor la rejilla de las 246, que compara a dos personas de la misma lista.

**Fuerza del efecto según tamaño de lista.** La sacamos porque el tamaño de lista pasó a cumplir
otra función: define qué listas entran en la medición y cómo se calcula el azar de cada una. Dejó
de ser un hallazgo para convertirse en un criterio, y los criterios van en el capítulo de método.

### Sobre la línea de tendencia

La retroalimentación de la Entrega 03 pedía una línea de tendencia rotulada en el gráfico de
gasto contra votos, para ver la relación de un vistazo. Ese gráfico ya no está en el reportaje,
por las razones de arriba. La función que la línea cumplía, dar un punto de referencia contra el
cual leer cada valor, está resuelta en las piezas que quedaron: la línea de corte del azar en la
regla de las 435 y la marca negra del azar en cada barra de vis_04.

---

## Accesibilidad y comportamiento

- Cada rejilla tiene un `aria-label` que describe en palabras lo que la figura muestra, para quien
  la lea con lector de pantalla.
- Las figuras con información al pasar el cursor son también alcanzables con el teclado.
- Todas las animaciones de entrada se desactivan con `prefers-reduced-motion`.
- El recorrido automático de la papeleta se corta apenas el lector toca la rueda, el teclado o la
  pantalla.
