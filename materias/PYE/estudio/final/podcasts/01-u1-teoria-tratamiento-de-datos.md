# Podcast PyE 1 — Unidad 1: las preguntas de teoría de Tratamiento de datos

Fuente para un episodio de podcast de estudio. Materia: Probabilidad y Estadística (UTN Facultad Regional Rosario, Ingeniería en Sistemas). Sirve para rendir el final. Las preguntas salen de los finales tomados entre 2010 y 2024. Las respuestas son respuestas modelo armadas a partir del apunte teórico de la cátedra y del resumen de la materia; no son la corrección oficial.

## Indicaciones para el episodio

El episodio es de **teoría**, no de cuentas. Está armado alrededor de las preguntas que la cátedra toma en los finales sobre la Unidad 1, ordenadas de la que más se repite a la que menos. Para cada pregunta: contá por qué la toman, dá la respuesta como habría que escribirla en el examen, con un ejemplo concreto, y marcá el error típico. No leas fórmulas símbolo por símbolo: decí qué significan y para qué sirven.

Hay tres ideas que tienen que quedar clarísimas porque son las que más se confunden:

1. Un valor calculado con la muestra es un **estadístico**, no el parámetro, aunque se parezca.
2. El lado de la asimetría lo marca **la cola**, no el pico. **La media siempre apunta hacia la cola.** Si la media es mayor que la mediana, la distribución es asimétrica **a derecha**.
3. La regla empírica es una **aproximación** para distribuciones con forma de campana cuando no se tienen los datos. Si se tienen los datos, se cuentan.

## Cómo entra la teoría de la Unidad 1 en el final

El final tiene cuatro o cinco problemas, y casi siempre el primero es de la Unidad 1: una tabla de frecuencias, un histograma o un diagrama de caja, con un par de medidas resumen. Las cuentas son cortas. **Lo que define la nota son los ítems de teoría que vienen adentro del ejercicio**: "defina población y variable", "¿es un parámetro o un estadístico?", "¿qué información dan estas medidas?", "justifique", o un verdadero o falso. En los finales viejos, además, había una parte aparte de "Fundamentos teóricos" con preguntas como "¿qué medida es más sensible a valores extremos?".

La cátedra corrige la justificación: una respuesta sin el porqué no suma.

## Pregunta 1 — Población, unidad elemental, muestra y variable (la más repetida)

**Cómo la preguntan.** "Defina población y variable y clasifique esta última." "Indique la unidad elemental." "¿Los datos corresponden a una muestra o a una población? Justifique."

**Respuesta.**

- La **población** es el conjunto de **todas** las unidades sobre las que se quiere sacar una conclusión. Puede ser finita, de tamaño N, o infinita, como la producción de un proceso que sigue funcionando.
- La **unidad elemental** es cada elemento de la población: cada pieza, cada vehículo, cada empresa.
- La **muestra** es el subconjunto que efectivamente se observa, de tamaño n. Sólo una muestra **aleatoria** permite extender las conclusiones a la población. Una muestra por conveniencia, por ejemplo "los primeros que entregaron", puede estar sesgada.
- La **variable** es la característica que se mide en cada unidad elemental. Se escribe con mayúscula, X, y sus valores con minúscula. Puede ser:
  - **cualitativa** o atributo, si clasifica en categorías;
  - **cuantitativa discreta**, si cuenta: cantidad de defectos;
  - **cuantitativa continua**, si mide: dureza, tiempo, velocidad, peso.

**Ejemplo armado para el examen.** Una empresa mide la dureza de 40 piezas elegidas al azar de su producción.

- Población: todas las piezas producidas por el proceso.
- Unidad elemental: cada pieza.
- Muestra: las 40 piezas medidas.
- Variable: X = dureza de una pieza. Cuantitativa continua.

**Errores típicos.**

- Decir que la población son "las 40 piezas". Esas son la **muestra**. La población es todo aquello sobre lo que se quiere concluir.
- Definir la variable como "la dureza" a secas. Hay que decir **de qué**: "la dureza **de cada pieza**". Así queda clara la unidad elemental.
- Inventar una unidad de medida que el enunciado no da. Si no la da, se omite.
- Para "¿muestra o población?": son una muestra cuando se observó sólo una parte, por ejemplo 100 vehículos de todos los que pasan por la autopista. Se justifica diciendo **qué parte** se observó y **de qué total**.

## Pregunta 2 — ¿Parámetro o estadístico? (en casi todos los finales desde 2020)

**Cómo la preguntan.** "¿Esto es un parámetro o un estadístico?" "¿Por qué se dice que los parámetros son fijos y los estadísticos variables?" "¿Sería correcto decir que el promedio poblacional es 3,2? Justifique."

**Respuesta.**

- Un **parámetro** resume a la **población**: la media poblacional μ, el desvío poblacional σ, la proporción poblacional π. Una vez definida la población es un número **fijo**, pero en general **desconocido**, porque no se observa a la población entera. Se escribe con letras griegas.
- Un **estadístico** resume a la **muestra**: la media muestral x̄, el desvío muestral s, la proporción muestral p̂, la mediana de la muestra. Depende de qué unidades salieron elegidas, así que **cambia de una muestra a otra**: antes de tomar la muestra es una variable aleatoria. Cuando se usa para estimar un parámetro se llama **estimador**.
- Con un **censo** se obtienen los parámetros directamente. Con una muestra, hay que **inferir**: eso es la Unidad 5.

**Por qué los parámetros son fijos y los estadísticos variables.** La población es una sola, así que su media es una sola. Muestras distintas de la misma población dan medias distintas: si se vuelven a elegir 40 piezas, la media no va a dar exactamente lo mismo.

**Respuesta modelo para "¿es correcto decir que el promedio poblacional es 3,2?".** No. El 3,2 es la media de la muestra, x̄, un estadístico: depende de las 40 piezas elegidas y con otra muestra daría otro valor. El promedio poblacional μ es un parámetro, fijo pero desconocido. x̄ = 3,2 es sólo una **estimación puntual** de μ. Para afirmar algo sobre μ hay que hacer inferencia, por ejemplo un intervalo de confianza, que da un rango de valores con un nivel de confianza.

**La trampa.** Si el número se calculó con los datos observados, es un estadístico, aunque el enunciado diga "el promedio es 3,2" sin aclarar nada. La mediana, el coeficiente de variación o el rango calculados con la muestra también son estadísticos. Es parámetro sólo si viene de la población entera o de un modelo supuesto.

## Pregunta 3 — ¿Qué medida es más sensible a los valores extremos? ¿Por qué?

**Respuesta.** La **media aritmética**. En su cálculo interviene el **valor** de todos los datos, así que un valor muy alejado cambia la suma y arrastra a la media hacia él. La **mediana**, en cambio, depende sólo de la **posición** central de los datos ordenados, no de cuán grandes o chicos sean los extremos. La **moda** depende sólo del valor más frecuente. Por eso se dice que la mediana es **resistente** o robusta.

**Ejemplo para decir en el examen.** Con los datos 2, 3, 4, 5 y 6, la media y la mediana valen 4. Si el 6 se cambia por 60, la media pasa a 14,8 y la mediana sigue siendo 4.

**Lo mismo con la dispersión.** El desvío estándar y el rango también son sensibles a los extremos, porque usan los valores. El rango intercuartílico, que es el ancho del 50 % central de los datos, no lo es.

**Para qué sirve saberlo.** Con valores atípicos o con asimetría marcada, la mediana describe mejor el centro que la media. Por eso, para una distribución simétrica se informa media con desvío, y para una asimétrica, mediana con rango intercuartílico.

## Pregunta 4 — La forma de la distribución: media, mediana y moda

**Cómo la preguntan.** "¿La media, mediana y moda se encuentran en el mismo intervalo? Justifique." "¿En qué casos la mediana coincide con la media?" "Explique a qué se debe la diferencia entre la media y la mediana." Verdadero o falso: "la moda y la mediana se encuentran en el mismo intervalo de clase".

**Respuesta.**

- Si la distribución es **simétrica** y tiene una sola moda, las tres medidas **coinciden**. Esa es la respuesta a "¿en qué casos la mediana coincide con la media?".
- Si es **asimétrica**, de un lado hay valores extremos más alejados y menos frecuentes: eso es **la cola**. La media, por ser sensible a esos valores, **queda corrida hacia el lado de la cola**. La mediana y la moda no.
- **El nombre de la asimetría es el lado de la cola, no el lado del pico.**
  - **Asimétrica a derecha:** el pico está a la izquierda y la cola se estira hacia los valores altos. El orden es moda < mediana < media. En el apunte de la cátedra está dibujado así: de izquierda a derecha, la moda, la mediana y la media.
  - **Asimétrica a izquierda:** el pico está a la derecha y la cola va hacia los valores bajos. El orden es media < mediana < moda.

**Regla para no equivocarse: la media apunta hacia la cola.** Si la media es mayor que la mediana, la cola está a la derecha y la distribución es asimétrica a derecha. Si la media es menor que la mediana, es asimétrica a izquierda. El error más común en el final es nombrar la asimetría por el lado del pico y decir "a izquierda" cuando la media es mayor.

**Ejemplo.** Consumo eléctrico de 149 empresas: la media da 379,66 kWh y la mediana está en el intervalo de 400 a 460. La media es menor, así que la cola está hacia los consumos bajos: unas pocas empresas consumen muy poco y arrastran la media hacia abajo. Es asimétrica **a izquierda**.

**Con datos agrupados.** Sólo se puede decir en qué **intervalo** está cada medida. La moda está en el intervalo de mayor frecuencia; la mediana, en el primer intervalo cuya frecuencia relativa acumulada llega al 50 %. Que dos medidas caigan en el mismo intervalo no prueba que sean iguales, porque el intervalo tiene un ancho. Y un detalle que la cátedra pone a propósito: si los intervalos son cerrados a izquierda y abiertos a derecha, un valor que cae justo en el límite pertenece al intervalo de arriba. Por eso a veces dan la media con muchos decimales.

## Pregunta 5 — El coeficiente de variación y las medidas de dispersión

**Cómo la preguntan.** "¿Cuánto vale el coeficiente de variación y el rango? ¿Qué información dan estas medidas?" "¿Este valor es un parámetro o un estadístico?" "Compare la dispersión de los dos conjuntos usando más de una medida." "Demuestre que si todos los sueldos aumentan un 20 % el coeficiente de variación no cambia."

**Qué informa cada medida.**

- **Rango**, el máximo menos el mínimo: la amplitud total de los datos. Usa sólo dos valores, así que un solo atípico lo cambia mucho.
- **Desvío estándar**: cuánto se apartan los datos de la media, en promedio, en la **misma unidad** que los datos. Es la raíz de la varianza, y la varianza muestral se calcula dividiendo por n menos 1. Es sensible a los extremos.
- **Rango intercuartílico**, el tercer cuartil menos el primero: el ancho del 50 % central. No es sensible a los extremos.
- **Coeficiente de variación**: el desvío expresado como porcentaje de la media. Es la **dispersión relativa**, y **no tiene unidades**.

**Qué dice el coeficiente de variación y qué no.** Indica cuán grande es la dispersión **en relación con el valor medio**. Un coeficiente de 6,5 % dice que el desvío es apenas un 6,5 % de la media: datos **homogéneos**, concentrados alrededor de la media. Como no tiene unidades, sirve para **comparar la dispersión** de conjuntos medidos en unidades distintas, por ejemplo milisegundos contra segundos, o con medias muy diferentes. **El de menor coeficiente de variación es el más homogéneo.** Lo que **no** indica es la forma de la distribución: la simetría se analiza comparando media, mediana y moda.

**La demostración del aumento del 20 %.** Si cada sueldo se multiplica por 1,2, la media queda multiplicada por 1,2, y el desvío también, porque multiplicar todos los datos por una constante multiplica el desvío por esa constante. En el cociente el 1,2 se cancela: el coeficiente de variación **no cambia** ante un cambio de escala. En cambio, si a todos se les **suma** una cantidad fija, por ejemplo diez mil pesos, el desvío no cambia, porque correr todos los datos no los separa, pero la media sube. Entonces el coeficiente de variación **baja**.

**Transformación lineal en general.** Si a cada dato se lo multiplica por a y se le suma b: la media, la mediana, la moda y los cuartiles se transforman igual que los datos. El desvío se multiplica por el valor absoluto de a y **no lo afecta el b**. La varianza se multiplica por a al cuadrado. Verdadero o falso típico: "si la varianza de X es 2 e Y es 2,5 X más 3, la varianza de Y es 2,5 al cuadrado más 3". Es **falso**: es 2,5 al cuadrado por 2, o sea 12,5. El 3 no dispersa.

**Desvío cero.** Verdadero o falso: "si el desvío es cero, todos los datos valen cero". **Falso.** Desvío cero significa que no hay dispersión: todos los datos son **iguales entre sí**, pero pueden valer cualquier cosa. Por ejemplo 5, 5, 5.

## Pregunta 6 — La regla empírica y la desigualdad de Chebyshev

**Cómo la preguntan.** Verdadero o falso: "el intervalo que va de la media menos tres desvíos a la media más tres desvíos contiene el 100 % de los datos de la muestra". "¿Tiene sentido usar la regla empírica para estos datos?" "¿Qué porcentaje de los datos cae entre la media menos un desvío y la media más un desvío?"

**Respuesta.**

- La **regla empírica** vale **sólo** para distribuciones aproximadamente simétricas y con forma de campana. Dice que, aproximadamente, la media más y menos un desvío contiene el 68 % de los datos; más y menos dos desvíos, el 95 %; y más y menos tres desvíos, casi todos, el 99,7 %. Para una distribución Normal esos porcentajes son exactos y salen de la tabla.
- **Chebyshev** vale para **cualquier** distribución, sin conocer su forma. Dice que la proporción de datos que está a menos de k desvíos de la media es **por lo menos** 1 menos 1 sobre k al cuadrado. Por ejemplo, a menos de dos desvíos y medio está por lo menos el 84 %. Es una cota mínima, más conservadora que la regla empírica.

**Cuándo se usa cada cosa.** La regla empírica sirve cuando **no se tienen los datos**, sólo la media y el desvío, y se sabe que la distribución es campanular. Si la distribución es claramente asimétrica, por ejemplo con la media bastante corrida respecto de la mediana, **no tiene sentido** aplicarla. Si no se conoce la forma, se usa Chebyshev.

**La trampa del 100 %.** En el verdadero o falso de la media más y menos tres desvíos, la tentación es decir "falso, la regla dice 99,7 %". Pero si se tienen los datos, **se cuentan**: se calculan los dos extremos del intervalo y se mira si cubren desde el dato más chico hasta el más grande. En el ejercicio de 300 probetas, con media 315,9 y desvío 48,06, el intervalo va de 171,72 a 460,08 y todos los datos están entre 200 y 410: contiene el 100 % y la afirmación es **verdadera**. El 99,7 % es una aproximación y no contradice un 100 % real.

**La otra trampa.** Creer que la media más y menos un desvío es "el rango de variación" de los datos. Sólo contiene alrededor del 68 %. En el ejercicio de las velocidades de 100 vehículos, ese intervalo va de 99,99 a 113,89 km/h, y hay autos a 92 y a 122: es **falso** que contenga a todos.

## Pregunta 7 — Los gráficos y el diagrama de caja

**Cómo la preguntan.** "Realice un gráfico que muestre la distribución de frecuencias y mencione otros gráficos que podrían realizarse para este tipo de variables." "¿Qué representa el área de un histograma sobre un intervalo?" "¿Qué gráfico usaría para estudiar la precisión de una balanza y si comete errores sistemáticos?"

**Qué gráfico va con cada tipo de variable.**

- Cualitativa: circular, de barras, de Pareto.
- Cuantitativa discreta: de bastones.
- Cuantitativa continua: **histograma**, polígono de frecuencias, polígono de frecuencias acumuladas, tallo y hoja, y diagrama de caja.
- Una serie de tiempo muestra tendencias y ciclos. Si los hay, no tiene sentido resumir los datos como si el tiempo no importara.

**El área del histograma.** En un histograma bien construido, el **área** de cada barra es proporcional a la frecuencia del intervalo. Por eso el área sobre un intervalo representa la **proporción de observaciones** que caen en él. Es la misma idea que, en la población, se convierte en la función de densidad: el área bajo la curva entre dos valores es la probabilidad de caer entre ellos.

**El diagrama de caja.** Se arma con cinco números: mínimo, primer cuartil, mediana, tercer cuartil y máximo. La caja va del primer al tercer cuartil, con una línea en la mediana, así que el largo de la caja es el rango intercuartílico. Los bigotes llegan hasta el último valor que no es atípico.

- **Atípicos:** son los valores que quedan más allá de 1,5 rangos intercuartílicos por debajo del primer cuartil o por encima del tercero. Otro criterio: un valor que está a más de tres desvíos de la media. Las causas posibles son un error de registro, que el dato venga de otra población o un suceso poco común.
- **Cómo se lee la asimetría:** si la mediana está corrida hacia el primer cuartil y el bigote derecho es largo, es asimétrica a derecha.
- **Cómo se leen los cuartiles:** por debajo del primer cuartil queda el 25 % de los datos, así que el 75 % está por encima. Entre el primero y el tercero está el 50 % central.
- **Para qué sirve:** es la herramienta para **comparar dos grupos** de un vistazo, en posición y en dispersión.

**La balanza.** Se pesan siete veces un objeto de 10 kg. Se hace un diagrama de caja de las siete mediciones con una línea en 10 kg. La **precisión** se ve en la **dispersión**: cuanto más angosta la caja, más precisa la balanza. El **error sistemático** se ve en la **posición**: si la mediana queda corrida de los 10 kg, la balanza mide de más o de menos siempre.

**Error típico al comparar grupos.** Que la media de un grupo sea mayor no significa que **cada** dato de ese grupo sea mayor que **cada** dato del otro. Las medidas resumen describen a los conjuntos, y los valores individuales varían y se superponen.

## Pregunta 8 — Preguntas cortas de razonamiento

**La media combinada.** "Una facultad tiene 50 alumnos con promedio 6,40; los 30 del turno tarde tienen 6,50. ¿Se puede calcular el promedio del turno noche?" Sí. La media del total es el promedio de las medias **ponderado por la cantidad de cada grupo**. El total suma 50 por 6,40, que es 320; la tarde suma 30 por 6,50, que es 195; la noche suma 125 entre 20 alumnos, o sea 6,25. El error es promediar las dos medias sin ponderar.

**Los tres ejecutivos.** Verdadero o falso: "si la remuneración media de tres ejecutivos es 180 000 pesos, ninguno puede cobrar 550 000". **Verdadero**: entre los tres suman 540 000, y como nadie cobra un sueldo negativo, ninguno puede cobrar más que el total.

**La media con datos agrupados.** Se usa el punto medio de cada intervalo **multiplicado por su frecuencia**, y se divide por el total de datos. El error es promediar los puntos medios como si cada intervalo tuviera un solo dato.

## Repaso final en formato pregunta y respuesta

1. ¿Quién es la población cuando se miden 40 piezas de una producción? Todas las piezas que produce el proceso. Las 40 son la muestra.
2. La media de la muestra dio 3,2. ¿Es correcto decir que la media poblacional es 3,2? No: 3,2 es un estadístico, una estimación puntual de μ, que es fijo y desconocido. Para afirmar algo sobre μ hay que hacer inferencia.
3. ¿Qué medida es más sensible a los valores extremos? La media, porque usa el valor de todos los datos. La mediana depende sólo de la posición.
4. La media es mayor que la mediana. ¿Hacia dónde es la asimetría? A derecha: la media apunta hacia la cola.
5. ¿Qué indica un coeficiente de variación del 11 %? Que el desvío es el 11 % de la media: dispersión relativa baja, datos homogéneos. No dice nada de la forma.
6. Si a todos los datos se les suma una constante, ¿qué pasa con el desvío y con el coeficiente de variación? El desvío no cambia; el coeficiente de variación baja si la constante es positiva, porque la media sube.
7. ¿Cuándo se puede usar la regla empírica? Sólo con distribuciones aproximadamente simétricas y campanulares, y cuando no se tienen los datos. Si se tienen, se cuentan.
8. ¿Qué porcentaje de datos hay por encima del primer cuartil? El 75 %.
