# Verificación del reportaje

Revisión hecha el 5 de diciembre de 2026, pensando en que el texto pueda salir en un medio. Se
revisó el proyecto desde el origen: primero los archivos crudos del Servel, después la base limpia,
después cada cifra publicada y por último cada afirmación del texto.

---

## 1. La base, auditada contra los archivos originales del Servel

Esto es lo primero que había que descartar: que hubiera un error de origen arrastrado desde el
comienzo. La base limpia se comparó entera contra los archivos crudos, sin pasar por ningún archivo
intermedio del proyecto.

| Qué se comparó | Contra qué | Resultado |
|:--|:--|:--|
| Cuántas candidaturas hay | `database_raw_01.xlsx`, el archivo de declaración del Servel, con 18.036 candidaturas de las cuatro elecciones | 2.515 son de consejero regional: exactamente las de la base |
| Listas, letras, posición en la lista y partido | el mismo archivo, ordenando por número de cédula dentro de cada lista | 2.515 filas comparadas, **cero diferencias** |
| Votos de cada candidato | los 16 archivos `votacion_XX.csv`, uno por región | **2.515 de 2.515 idénticos** |
| Quiénes salieron electos | `database_03_listado_electos.csv` | 302 de 302, con los mismos votos y las mismas circunscripciones |
| Gasto declarado y estado de la cuenta | `base_gasto_core_2024_limpia.csv` | cero diferencias |
| Las columnas calculadas (gasto de la lista, votos de la lista, quién gastó más, porcentajes) | recalculadas desde cero | cero diferencias |
| La papeleta de Antofagasta | `database_raw_01.xlsx` | 85 candidatos, 13 listas, 8 cupos, números de cédula del 100 al 184, cero diferencias |
| Los escaños por circunscripción en 2021 y en 2024 | las dos bases entre sí | las mismas 66 circunscripciones con los mismos cupos |

Y como control extra: ningún candidato repetido, nadie con cero votos, ningún empate en el más
votado de una lista, ningún empate en el mayor gasto de las 435 listas (así que los 246 duelos del
capítulo 5 no tienen ninguno ambiguo), y los tamaños de los 16 consejos regionales (14, 16, 20, 28
y 34) calzan con los que fija la Ley 19.175.

El total de 18.036 candidaturas del archivo del Servel coincide con el que informó La Tercera días
antes de la elección, lo que confirma que es el archivo completo y no un recorte.

**Conclusión: no hay error de origen.** La base sobre la que está hecho todo el reportaje reproduce
los archivos del Servel fila por fila.

### Las cifras publicadas

Las 45 cifras del texto se recalcularon desde la base sin mirar lo que decía la página. Cuadran
todas: las 702 listas (110 de un nombre, 157 de dos, 435 de tres o más, con 2.091 candidaturas), el
69,4 % contra el 23,7 % del azar, los promedios de voto de 39,0 % y 19,9 %, las listas de dos
nombres (118 de 157), los 189 y los 246 del capítulo del gasto, los 98 electos no primeros repartidos
en 46, 24 y 28, los 204 de 302, los 56 de 69 de la Metropolitana, las seis regiones con menos de 20
listas, los 185 con gasto cero repartidos en 55, 110 y 20, y que la papeleta más larga es la de
Arica con 125 nombres.

### El pipeline se puede rehacer

`generar_datos_del_sitio.py`, corriendo sobre los dos CSV publicados, produce archivos idénticos
byte a byte a los que usa la página.

---

## 2. Errores encontrados y corregidos

### a) Los consejeros en ejercicio estaban mal contados

El cruce entre los electos de 2021 y los candidatos de 2024 exigía que el nombre completo calzara
letra por letra, y el Servel no escribe los nombres igual en las dos elecciones. Dejaba fuera a 56
personas que sí estaban en el cargo, 49 de ellas dentro de las 435 listas del reportaje. El cruce
nuevo pide nombre de pila, los dos apellidos y la circunscripción, y no produce ningún calce doble
ni ningún par ambiguo.

| | Antes | Ahora |
|:--|--:|--:|
| Consejeros en ejercicio que se repostularon | 85 | **134** |
| Los demás candidatos | 2.006 | **1.957** |
| De ellos, quedan primeros en su lista | 68,2 % | **62,7 %** |
| Listas que encabeza un consejero en ejercicio | 58 | **84** |
| De esas, las gana el primero | 51 (87,9 %) | **70 (83,3 %)** |
| Listas sin consejero en ejercicio | 377 | **351** |
| De esas, las gana el primero | 251 (66,6 %) | **232 (66,1 %)** |
| Ganaron sin ninguna ventaja conocida | 15 | **14** |

**El hallazgo no se movió**: 66,1 % contra un 23,9 % que daría el azar.

### b) Una ficha decía que Carlos Ojeda fue el más votado de su lista. No lo fue

Hubo alguien con 1.593 votos contra sus 1.302, de otro partido del mismo pacto. Ganó el cupo porque
la ley reparte primero entre los partidos del pacto. Esto pasa en 21 de los 302 electos, así que
también se agregó esa regla a la explicación del capítulo 2, que antes solo servía para listas de un
solo partido.

### c) La misma ficha decía "candidato a concejal en 2008 y en 2016"

Fue candidato a **alcalde** en 2004 y 2008, y **salió electo concejal** de Arica en 2016. Y el
Partido Humanista dice "egresado" en 1981, no "titulado".

### d) Un error de lógica en el capítulo 7

Decía: "los que sí venían de atrás casi siempre traían algo en la mano. De los 98, 42 habían puesto
la campaña más cara". El 42 es sobre los 98, no sobre los que venían de atrás. De los 28 que venían
del cuarto lugar o más atrás, los que tenían la campaña más cara o ya eran consejeros son 14: la
mitad exacta, no "casi siempre". Corregido con el dato real.

### e) Un error de origen sobre el período 2021

El texto decía "un consejero que lleva cuatro años en el cargo". Los elegidos en noviembre de 2021
estuvieron **1.032 días**, del 11 de marzo de 2022 al 6 de enero de 2025: fue un período de
transición para que la elección quedara junta con la municipal. También se corrigió "se renuevan
cada cuatro años" por "duran cuatro años", que es la regla y sigue valiendo para los elegidos en
2024.

### f) Darren Grant estaba citado de más

El paper mide el salto del último al primer lugar, y da entre siete y diez puntos en los cargos
judiciales de bajo perfil. En los cargos conocidos el efecto no "casi desaparece": baja a uno o dos
puntos.

### g) Otras precisiones

- "los que ya eran consejeros cuando se armaron las listas" era más amplio que el filtro real, que
  es "los que salieron electos consejeros en 2021".
- "el que más gastó debería ganar casi siempre estos enfrentamientos" → "la mayoría".
- "estar en el cargo te pone en la punta de la lista" afirmaba una causa que el dato no prueba →
  "los que están en el cargo quedan en la punta de la lista".
- "reuniones internas que no quedan en ningún registro público" → "que ninguna ley los obliga a
  publicar", que es lo que sí se puede afirmar.
- La nota del gasto cero se contradecía con la ficha de Gallardo: decía que solo se muestran cuentas
  aprobadas y la de él está rechazada.
- La cita de la Ley 19.175 se acortó a la frase que se pudo verificar textualmente.
- La cortina de apertura crecía un mes cada mes. Ahora dura lo mismo siempre.

---

## 3. Lo que se sacó por no estar verificado al 100 %

- **La frase de Freddy Gallardo a La Estrella de Chiloé** ("estaba eufórico, había ganado con una
  campaña casi imperceptible"). Es prensa regional impresa, no está en línea y no se pudo comprobar.
  Fuera, junto con la mención del diario en las fuentes. Si aparece el recorte, se puede reponer.
- **"Locutor de radio por más de 35 años"**, en la misma ficha. Ninguna fuente lo respalda. En su
  lugar quedó lo que sí está documentado: concejal en cuatro períodos entre 1996 y 2016 y
  folclorista de los conjuntos Llauquil, Agüero Manquemilla y Los de la Isla.
- **"Está medido en miles de elecciones afuera"** y **"no es una sospecha ni una impresión: es un
  efecto real"**. Ninguna de las fuentes citadas sostiene el número ni la rotundidad, y la
  literatura no es unánime: Ho e Imai encuentran efectos mínimos para los candidatos de partidos
  grandes en California. Quedó: el efecto está medido sobre todo donde el orden se sortea y su
  tamaño cambia mucho de una elección a otra.
- **"El primer nombre salía mejor parado que sus compañeros, una y otra vez"** sobre Morales y
  Becerra. Su efecto es más débil en 2012 que en 2008. Quedó sin el "una y otra vez", y se agregó el
  límite que ellos mismos anotan, que es también el de este reportaje: el orden dentro de la lista no
  se sortea.
- **InfoProbidad** como fuente. No hay ningún dato de patrimonio en el reportaje.
- **Los registros de los consejos regionales de Arica y Parinacota y de Los Lagos**. Las fichas no
  usan nada de ahí. Quedaron solo Biobío y Coquimbo, que sí se usaron.
- **Diez candidaturas sin estado de cuenta**, por un cruce que falla con apellidos compuestos. No
  afecta ninguna cifra publicada, pero ahora está dicho en el capítulo 9 y en la ficha técnica.

---

## 4. Fuentes externas comprobadas una por una

| Afirmación | Fuente |
|:--|:--|
| Sorteo de las letras el jueves 1 de agosto de 2024, 26 listas declaradas | Servel (aviso del 29 de julio) y El Tipógrafo |
| Cédula verde para consejeros regionales | Cartilla de mesa del Servel |
| Elección el 26 y 27 de octubre de 2024, y el 26 fue sábado | Sentencia del Tribunal Electoral de Los Lagos |
| 18.036 candidaturas en total en las cuatro elecciones | La Tercera, citando al Servel |
| Ley 19.175 art. 96: cifra repartidora, reparto dentro de la lista y la frase "las más altas mayorías individuales" | Texto refundido (DFL 1), citado igual por el TER de Los Lagos en 2024 |
| Ley 18.700 art. 23: el Director del Servel sortea el orden de precedencia | BCN; el propio Servel lo aplica a municipales en su cartilla de 2016 |
| Tamaños de los consejos regionales (14, 16, 20, 28, 34) | Ley 19.175, y calzan con los electos reales |
| Período 2022-2025 de 1.032 días para los elegidos en 2021 | Wikipedia, Diario La Quinta, Illapel Chile, Linares en Línea |
| Morales y Becerra, Colombia Internacional 96 (2018), pp. 29-55, sobre concejales 2008 y 2012 | Uniandes, Dialnet, SciELO |
| Que ellos escribieron que no existía ningún trabajo del tema en Chile | el propio artículo |
| Morales y Navia (2015), working paper UDP, citado en ese artículo | la bibliografía del artículo |
| Grant, Public Choice 172 (2017), pp. 421-442 | Springer y el PDF del autor |
| Ho e Imai, Public Opinion Quarterly, 2008 | copia en Stanford |
| DecideChile (Unholster), 2021 | el enlace funciona |
| Gallardo: concejal electo en 1996, 2000, 2008 y 2012; en los escenarios es "Colivoro" y lleva más de cuarenta años en el folclore y el humor costumbrista chilote | DecideChile, El Quellonino, El Insular (1 de febrero de 2021) |
| Chacana: profesora de historia y geografía, 26 años, dirigenta de la FES de Coquimbo y de la CONES, asesora en la Cámara y en el Senado, candidata a consejera constitucional en mayo de 2023 y no electa | Core Coquimbo, Crónica Digital, El Siglo, Diario El Día, Diario El Día del 7 de mayo de 2023 |
| Chandía: jefe de la división de presupuesto del Gore Ñuble 2018-2021, director regional del IND 2021-2023, administrador municipal de Ñiquén; ingeniero civil industrial, de Santa Clara, Bulnes | ficha del Consejo Regional de Ñuble, La Discusión (16 de febrero de 2021), acta del concejo de Ñiquén del 8 de agosto de 2023 |
| Ojeda: "Profe Ojeda" (El Morrocotudo); "el hombre del megáfono" por treinta años de marchas, contado por él mismo y atribuido así en el texto; egresado en 1981, fundador del PH en los 80, candidato a alcalde en 2004 y 2008, concejal de Arica 2016, dirigente del Colegio de Profesores hasta 2023 | sitio del Partido Humanista, El Morrocotudo, El Mostrador, DecideChile |
| Mamani (Tamarugal) e Inostroza (General Carrera) como electos en 2021, usados para probar la base de ese año | Radio Paulina, Diario Regional Aysén, El Divisadero |

Dos avisos que no son errores:

- Radio Neura Arica publicó 1.285 votos para Ojeda y el Servel dice 1.302. Es la diferencia entre el
  conteo de la noche y el resultado calificado. La cifra buena es la del Servel.
- La prensa de Chiloé llama "UDI" a Gallardo. En el Servel está inscrito como independiente dentro
  del pacto Chile Vamos UDI - Independientes. Las dos cosas son ciertas.

---

## 5. Tercera revisión (5 de diciembre)

Una pasada más, buscando lo que un fact-checker hostil atacaría.

- **Los cuatro nombres de las fichas** calzan letra por letra con el registro del Servel.
- **Seis números viejos seguían escritos en el HTML** como valor de respaldo: 85, 68 %, 2.006, 19 %
  y 15. El JavaScript los reemplaza al cargar, así que el lector nunca los vio, pero quedaban en el
  código fuente y en cualquier copia archivada de la página. Sincronizados con la base.
- **Las etiquetas de accesibilidad** que llevan cifras (246, 98, 702, 110, 157, 435) están todas
  correctas.
- **Ningún número aparece dos veces con valores distintos** en el texto.
- **Los enlaces externos** cargan. Los dos de la Biblioteca del Congreso se abren por JavaScript,
  así que un robot ve una pantalla de espera, pero los identificadores son los correctos: 243771 es
  el texto refundido de la Ley 19.175 y 30082 es la Ley 18.700.
- **El artículo 36 de la Ley 19.175** confirma lo que dice la entrada: al consejo regional le
  corresponde aprobar el plan de desarrollo de la región y el proyecto de presupuesto regional, y
  resolver la distribución de los recursos del Fondo Nacional de Desarrollo Regional.

### La dieta, que se agregó en esta pasada

No es un sueldo, y decirle sueldo habría sido el error. El artículo 39 de la Ley 19.175 establece
una dieta por asistencia: 20 UTM al mes por ir a todas las sesiones del consejo, que baja en
proporción a las inasistencias; 4 UTM por cada sesión de comisión, con un tope de 12 al mes; y 5 UTM
adicionales en enero si el año anterior se asistió al menos al 75 % de las sesiones. Quien preside
el consejo recibe la dieta mensual incrementada en 20 %.

Con la UTM de diciembre de 2026, que el Servicio de Impuestos Internos fija en $72.802, el tope
mensual de 32 UTM queda en $2.329.664. En la página se dice "unos 2,3 millones" y se deja anotado a
qué mes corresponde la UTM, porque cambia todos los meses.

---

## 6. Cuarta revisión (6 de diciembre): una pasada editorial que encontró un error

Haciendo una revisión de estilo sobre todo el texto, buscando repeticiones y frases confusas,
apareció una afirmación falsa que llevaba ahí desde el principio.

**El capítulo 4 decía: "Y mientras más larga la lista, más se nota la diferencia."** Es al revés.
La brecha entre el primero y el segundo, medida en puntos de la votación de su lista, se achica a
medida que la lista se alarga:

| Tamaño de la lista | Listas | Brecha media entre el 1º y el 2º |
|:--|--:|--:|
| 3 nombres | 138 | 24,0 puntos |
| 4 | 104 | 20,5 |
| 5 | 67 | 17,7 |
| 6 | 45 | 17,7 |
| 7 | 38 | 12,3 |
| 8 | 20 | 11,4 |
| 9 | 9 | 13,4 |
| 10 | 5 | 10,5 |
| 11 | 9 | 5,3 puntos |

Probé también la otra lectura posible, que el primero se lleve cada vez más por encima de lo que
le tocaría por partes iguales. Ahí sí hay una tendencia a subir (de 1,47 veces su parte justa en
las listas de tres a 2,27 en las de diez), pero no es pareja, se cae a 1,72 en las de once, y en
las listas largas hay muy pocos casos: 5, 9 y 9. No alcanza para afirmar nada.

La frase se eliminó. El párrafo ahora termina en el dato verificado: el primero obtiene en promedio
el 39,0 % de los votos de su lista y el segundo el 19,9 %, casi el doble.

### El resto de la pasada

Nada de esto cambia datos, solo el texto:

- "Queríamos saber si esto ocurre en todo el país... Y sí: en todo el país" decía lo mismo dos veces.
- La bajada del gráfico regional repetía entera la frase del título que tenía encima.
- El capítulo 7 empezaba un párrafo con "Siete de cada diez", que es exactamente el título del
  capítulo 4 y significa otra cosa. Ahora dice "Setenta de los 98".
- El capítulo 8 repetía el mismo giro del capítulo 4 para presentar los 204.
- La leyenda del capítulo 6 estaba en presente ("las gana") y la del capítulo 5 en pasado
  ("las ganó").
- Dos porcentajes de las fuentes llevaban espacio antes del signo y el resto del reportaje no.
- Dos párrafos de más empezaban con "Y".

---

## 7. Quinta revisión (8 de diciembre): móvil, accesibilidad e integridad

Esta ronda no buscaba datos sino que el reportaje funcione para cualquiera que lo abra.

**Móvil.** Se probó en 390 y 360 px. No hay barra horizontal ni bloques que se salgan. El mapa de
las 66 reordena bien, las fichas del capítulo 7 se leen cómodas y los anclas del índice caen por
debajo de la barra fija.

**Accesibilidad.** Tres arreglos reales, detallados en
[`diseno-historia/analisis_diseno.md`](diseno-historia/analisis_diseno.md): el verde del proyecto
se oscureció porque no llegaba al contraste mínimo en tres lugares, los 85 botones de la papeleta
no mostraban dónde estaba el foco del teclado, y el resultado de votar no se anunciaba a un lector
de pantalla.

**Integridad, después de más de veinte ediciones de texto.** Etiquetas HTML balanceadas, ningún
valor de respaldo descuadrado con `cifras.json`, ningún enlace interno roto, JavaScript sin errores
de sintaxis, consola limpia salvo las fuentes y la librería de gráficos que este entorno de prueba
no deja cargar, y las siete piezas generadas por código con sus totales correctos: 13 listas en la
papeleta, 66 casillas en el mapa, 246 duelos, 98 figuras, 351 cuadrados, 14 monitos y las 4 fichas.

**Documentación al día.** Se regeneraron las siete capturas del sitio, que seguían siendo del 2 de
diciembre y mostraban el texto y el verde antiguos, y se agregó una nueva de las catorce personas
del capítulo 7. El análisis de diseño ya no cita una frase destacada que se eliminó.

---

## 8. Sexta revisión (14 de diciembre): todas las cifras, una por una

Se recalcularon desde la base las **49 cifras** que aparecen en el texto y se compararon con
`cifras.json`. **Las 49 calzan.** También calzan los 80 valores de respaldo escritos en el HTML,
las cifras que van sueltas en la prosa (138 y 104 listas de tres y cuatro nombres, 2 y 11 cupos por
circunscripción, 6 de 16 regiones con menos de 20 listas, 46-24-28 lugares de los 98, 55-110-20
cuentas en cero, 32 UTM igual a $2.329.664) y todos los anchos de barra escritos a mano.

Para que esto se pueda repetir sin rehacer el trabajo, se agregó
[`visualizaciones/codigo/verificar_cifras.py`](visualizaciones/codigo/verificar_cifras.py), que
recalcula las 49 desde los CSV y avisa cuál no calza.

### a) Dos barras del capítulo 6 no medían lo que decían

La barra rotulada 63 % estaba dibujada ocupando el 67,8 % de su riel y la de 18 %, el 18,7 %. Los
anchos venían escritos a mano con los valores de **antes** de la corrección del punto 2a: cuando
los consejeros en ejercicio pasaron de 85 a 134, el porcentaje bajó de 68,2 % a 62,7 % en las
cifras, en el texto y en este documento, pero no en el ancho de la barra. Encima los dos anchos
quedaron en escalas distintas entre sí, así que la diferencia entre los dos grupos se veía mayor
de lo que es.

Es el único lugar del reportaje donde el ancho no era igual al valor: la regla del capítulo 4
(23,7 % y 69,4 %), la del 6 (66,1 % y 23,9 %) y el reparto del 9 (15,7 %, 22,4 % y 61,9 %) estaban
todos correctos. Corregido a 62,7 % y 17,9 %.

### b) El embudo del capítulo 7 invitaba a una resta que no daba

El texto decía que se iban sacando "esos dos grupos", los 70 que venían del segundo o el tercer
lugar y los 42 que más gastaron, y después los consejeros de 2021. Hecha esa resta sobre 98 da
un número negativo, porque el 42 está calculado sobre los 98 y el filtro se aplica sobre los 28.
Ahora el texto da el camino completo: de los 98 se van los 70 y quedan 28; de esos 28, 12 pusieron
la campaña más cara, 5 ya eran consejeros y 3 cumplían las dos cosas, así que quedan 14. En la
primera versión de esta corrección los dos últimos números se escribieron como 4 y 2, sacados de
un cruce de nombres más pobre que el del proyecto; el recálculo de este punto los dejó en 5 y 3.

### c) El 14 no se reproduce con un cruce automático

Quien una las dos bases publicadas por el nombre tal como viene escrito va a contar 15 personas y
no 14, porque Jacqueline Jorquera Reinoso aparece en la base de 2021 sin su segundo nombre. El
capítulo 9 ahora lo explica con ese caso, porque el mismo capítulo invita a rehacer las cuentas.

### d) Cambios en las fichas del capítulo 7

La ficha de Jaime Peñailillo salió. Sus fuentes se contradecían en el período en que había sido
consejero (*Sabes.cl* decía 2014-2018 y las actas del Biobío apuntaban a una vacante en noviembre
de 2019) y no se pudo resolver cuál era la correcta. En su lugar entró Carlos Chandía Bravo, de
Diguillín, último entre cinco, que además conecta con el tema: fue jefe de la división de
presupuesto del Gobierno Regional de Ñuble entre 2018 y 2021, y hoy es uno de los consejeros que
aprueban ese presupuesto.

En la ficha de Ojeda, "el hombre del megáfono" pasó a estar atribuido a él. La única fuente del
apodo es él mismo contándolo en el sitio del Partido Humanista. "Profe Ojeda" sí tiene respaldo
independiente en *El Morrocotudo*.

En la de Gallardo, "Llauquil, Agüero Manquemilla y Los de la Isla" no son tres conjuntos: el grupo
se llama "Colivoro, Agüero Manquemilla y Los de la Isla" y Colivoro es su nombre de escenario.

### e) Documentación

Se regeneraron las ocho capturas del sitio y la lámina del recorrido completo, que seguían siendo
del 8 de diciembre. El índice de imágenes ya no lista tres PNG de Altair que no están en la
carpeta. El `README.md` incluye `VERIFICACION.md` y el verificador en el árbol de archivos.

---

## 9. Qué queda sin comprobar

Nada. Después de esta revisión no queda en el reportaje ninguna afirmación que dependa de una fuente
que no se pueda abrir y leer.
