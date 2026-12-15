# Entrega 06 · Webstory final

**Primero en la lista, primero en el cargo**

Fernanda Diez y Amanda González
COM-208 Narración Gráfica de No Ficción · Facultad de Comunicaciones, Pontificia Universidad Católica de Chile
Segundo semestre de 2026

- **Sitio publicado:** https://amanda-gonzalezz.github.io/Repo_Proyecto_Diez_Gonzalez/
- **Repositorio:** https://github.com/amanda-gonzalezz/Repo_Proyecto_Diez_Gonzalez
- **Código del sitio:** `docs/`

---

## 1. Resumen del reportaje

En la elección de consejeros regionales de 2024 se presentaron 2.515 candidaturas en 66
circunscripciones. Casi nadie sabe qué hace un consejero regional, las papeletas llegaban a
tener 125 nombres y la mayoría de esos nombres no le decía nada a nadie. El reportaje pregunta
qué pasa cuando un elector tiene que decidir en esas condiciones, y la respuesta es que el lugar
donde está impreso un nombre mueve votos por sí solo.

La medición no compara candidatos de distintas partes del país, porque ahí se mezclan demasiadas
cosas. Compara **dentro de cada lista**: los mismos cupos, la misma circunscripción, el mismo
pacto, el mismo día y los mismos votantes. Lo único que cambia entre ellos es el orden en que
están impresos.

De las 435 listas que llevaban tres nombres o más, **el que iba primero fue el más votado en
302**. Si el orden no influyera, el azar daría 103. Son 199 listas de más.

El reportaje después le quita al orden sus dos explicaciones alternativas más obvias:

- **No es la plata.** En las 246 listas donde el que iba primero no era el que más gastó, igual
  ganó 161 veces, el 65,4 %.
- **No es que arriba vayan los consejeros en ejercicio.** En las 351 listas que no encabeza un
  consejero en ejercicio, el primero ganó 232 veces, el 66,1 %, contra un 23,9 % que daría el azar.

Cierra con los 98 consejeros electos que no iban primeros, y con cuatro casos que ganaron desde
abajo de la lista.

---

## 2. Análisis de hipótesis

### La hipótesis con la que partimos

> La posición de un candidato en la papeleta de la elección CORE predice su resultado electoral,
> incluso al comparar candidatos con niveles de gasto de campaña parecidos.

### ¿La demostramos?

Sí, y con un margen más amplio del que esperábamos. Los dos componentes de la hipótesis quedaron
respondidos con datos de la propia elección:

| Lo que afirmaba la hipótesis | Lo que encontramos |
|:--|:--|
| La posición predice el resultado | En 302 de 435 listas (69,4 %) el más votado fue el primero. El azar daría 23,7 % |
| El efecto se mantiene con gasto parecido | En las 246 listas donde el primero no era el mayor gastador, igual ganó el 65,4 % de las veces |

La segunda fila es la que importa, porque es la que la hipótesis ponía a prueba. Si el orden
fuera un reflejo del dinero, al sacar el dinero de la ecuación el efecto debería desaparecer.
Bajó cuatro puntos, de 69,4 % a 65,4 %.

### Cómo evolucionó

**Primer cambio: de comparar candidatos a comparar compañeros de lista.** La propuesta original
era un gráfico de dispersión de posición contra porcentaje de votos para todo el país, con los
puntos coloreados por tramo de gasto. Al construirlo nos dimos cuenta de que ese gráfico mezcla
cosas que no se pueden mezclar: un candidato en Santiago y uno en Aysén no compiten por lo mismo,
no enfrentan al mismo electorado y no están en papeletas comparables. La comparación que sí
aísla el orden es dentro de la lista, y eso cambió toda la medición y, con ella, la estructura
del reportaje.

**Segundo cambio: apareció una explicación alternativa que no estaba en la hipótesis.** El gasto
era el control que teníamos previsto. Trabajando los datos nos encontramos con otro: los partidos
suelen poner arriba a quien ya tiene el cargo. Si los consejeros en ejercicio van primeros y ganan
porque ya son conocidos, el orden no estaría explicando nada. Lo medimos: 134 consejeros en
ejercicio se repostularon, encabezan 84 de las 435 listas y ganan 70 de esas 84. Es un efecto
real, pero chico en volumen. Al sacar esas 84 listas quedan 351 y el primero sigue ganando el
66,1 %. Ese control no estaba en la hipótesis inicial y terminó siendo el capítulo 6.

**Tercer cambio: la pregunta por el tamaño de la lista se volvió un criterio de muestra.** Una de
las preguntas de la Entrega 01 era si el efecto es más fuerte en listas largas. Al trabajarla
entendimos que en una lista de dos nombres el primero gana la mitad de las veces por puro azar,
así que el porcentaje no significa lo mismo según el tamaño. En vez de un gráfico, el tamaño de
lista pasó a definir qué entra en la medición: solo las 435 listas de tres nombres o más, y el
azar se calcula lista por lista como 1 dividido por su tamaño.

### Lo que no pudimos responder

- **No podemos afirmar causalidad.** El orden dentro de la lista no se sortea en Chile: lo
  decide el partido. Que el primero gane más puede deberse al lugar o a que los partidos ponen
  arriba a sus candidatos más fuertes. Lo que hicimos fue descontar las dos versiones más
  concretas de esa objeción, el dinero y el cargo previo, y el efecto sobrevivió a las dos. No es
  lo mismo que un experimento, y el reportaje lo dice en el capítulo 8.
- **El mapa regional del efecto quedó como gráfico de barras.** La propuesta original pedía un
  mapa de calor de Chile con buscador por región y macrozona. Terminó siendo un gráfico de barras
  ordenado de norte a sur, que permite comparar valores con precisión, cosa que un mapa de calor
  no hace bien. El territorio igual quedó en la pieza, como esquema de las 66 circunscripciones.
- **La Solicitud de Transparencia por el desglose de gasto.** Pedimos a Servel un desglose más
  detallado del gasto por candidato. Trabajamos con el reporte consolidado público, que entrega
  los montos de forma más agregada de lo que nos habría servido.

### Preguntas de la Entrega 01, una por una

| Pregunta | Respuesta | Dónde está en el sitio |
|:--|:--|:--|
| ¿Los que van primeros obtienen más votos que el resto? | Sí. 69,4 % de las listas de tres o más las gana el primero, contra 23,7 % por azar | Capítulo 4 |
| ¿Se mantiene comparando gasto parecido? | Sí. 65,4 % en las 246 listas donde el primero no era el mayor gastador | Capítulo 5 |
| ¿El efecto es más fuerte en listas largas? | Se transformó en criterio de muestra: solo listas de 3 o más, con el azar ajustado por tamaño | Capítulo 9 |
| ¿Hay quienes ganaron sin ir primeros ni gastar más? ¿Qué tienen en común? | 98 electos no iban primeros, y 70 de ellos iban segundos o terceros. Los cuatro casos que mostramos tenían trayectoria local previa | Capítulo 7 |

---

## 3. Tabla de autoría

El trabajo de esta entrega fue parejo: las dos discutimos la estructura, los textos y cada
decisión editorial, y revisamos lo que hizo la otra. La tabla distingue quién llevó cada
elemento, no quién lo aprobó.

| Elemento | Fernanda Diez | Amanda González |
|:--|:--|:--|
| Hipótesis y preguntas de investigación | Sí | Sí |
| Base de gasto de campaña (Servel, limpieza y cruce) | Lideró | Revisó |
| Base de resultados electorales (BCN y Servel) | Revisó | Lideró |
| Base cruzada final `base_core_2024_posicion_y_gasto.csv` | Sí | Sí |
| Cálculo de las cifras del reportaje | Sí | Sí |
| Visualizaciones en Python y Altair (vis_04, vis_05 y vis_06) | Revisó | Lideró |
| Papeleta interactiva de Antofagasta | Lideró | Revisó |
| Rejillas de las 246, las 351 y las 98 | Sí | Sí |
| Mapa esquemático de las 66 circunscripciones | Lideró | Revisó |
| Fichas de los casos del capítulo 7 | Lideró | Revisó |
| Reporteo de los cuatro casos (prensa regional) | Lideró | Revisó |
| Estructura narrativa y orden de capítulos | Sí | Sí |
| Redacción de los textos | Sí | Sí |
| Identidad visual (paleta, tipografías, bandas) | Revisó | Lideró |
| HTML y CSS del sitio | Sí | Sí |
| JavaScript e interacciones | Lideró | Revisó |
| Capítulo 9, método y fuentes | Sí | Sí |
| Documentación de esta entrega | Sí | Sí |

### Qué hicimos nosotras y qué hizo la IA

Usamos asistencia de IA solo para la implementación técnica del sitio, que es lo que el enunciado
permite. El detalle completo, encargo por encargo, está en
[`proceso_desarrollo_y_uso_ia.md`](proceso_desarrollo_y_uso_ia.md). En resumen:

- **Nuestro, sin excepción:** la hipótesis, la búsqueda y limpieza de datos, todos los cálculos,
  la decisión de comparar dentro de la lista, qué controles aplicar, qué entra y qué queda fuera
  de la muestra, el reporteo de los casos del capítulo 7, todos los textos, la estructura
  narrativa, la identidad visual y qué se muestra y qué no.
- **Con apoyo de IA:** escritura y depuración de HTML, CSS y JavaScript, y la verificación
  técnica del sitio en distintos tamaños de pantalla.

---

## 4. Contenido de esta carpeta

```
Entrega_06/
├── README.md                          este archivo
├── VERIFICACION.md                    qué se comprobó, contra qué fuente y qué se corrigió
├── proceso_desarrollo_y_uso_ia.md     el proceso completo y el registro de uso de IA
├── visualizaciones/
│   ├── analisis_visualizaciones.md    qué comunica cada pieza y por qué está donde está
│   ├── codigo/                        el cuaderno de Altair y los cinco scripts de Python,
│   │                                  incluido verificar_cifras.py, que recalcula desde la
│   │                                  base las 49 cifras del texto y avisa si alguna no calza
│   ├── base_datos/                    los CSV y la ficha técnica
│   └── imagenes/                      imagen de referencia de cada visualización
└── diseno-historia/
    ├── analisis_diseno.md             estructura narrativa, recorrido, textos y decisiones visuales
    └── recursos/
```
