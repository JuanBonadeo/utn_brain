# PyE — U5b: pruebas de hipótesis

**Lectura de la cátedra:** `archivo/Material de Cursado/5 - Distribuciones Muestrales e Inferencia Estadística/Material Teórico - 2024.pdf`, §5.3, págs. 18–25.

## Hoja mínima

**Hipótesis** (teórico p. 19)

- $H_a$ (**alternativa**) es la **sospecha**, el cambio que se quiere **probar** con la muestra.
- $H_0$ (**nula**) es el no cambio, y **siempre lleva el igual**.

| Sospecha del enunciado | $H_0$ | $H_a$ | Prueba |
|---|---|---|---|
| "cambió", "es distinto" | $\theta = \theta_0$ | $\theta \ne \theta_0$ | bilateral |
| "aumentó", "es mayor" | $\theta = \theta_0$ | $\theta > \theta_0$ | unilateral derecha |
| "disminuyó", "es menor" | $\theta = \theta_0$ | $\theta < \theta_0$ | unilateral izquierda |

**Errores** (p. 20)

| | $H_0$ cierta | $H_0$ falsa |
|---|---|---|
| Se rechaza $H_0$ | **Error tipo I** (prob. máx. $\alpha$, nivel de significación) | Decisión correcta |
| No se rechaza $H_0$ | Decisión correcta | **Error tipo II** (prob. $\beta$) |

- **No rechazar $H_0$ no prueba que $H_0$ sea cierta.** Sólo significa que no hubo evidencia suficiente para rechazarla. Se dice "no se rechaza" (o "se retiene"), **nunca "se acepta"**.

**Procedimiento de 5 pasos** (p. 21)

1. Plantear $H_0$ y $H_a$.
2. Definir el estadístico de prueba y su distribución **bajo $H_0$**.
3. Fijar $\alpha$.
4. Regla de decisión: valor(es) crítico(s) y **región de rechazo**, con un gráfico.
5. Calcular el valor observado del estadístico y **concluir en el contexto**.

**Estadísticos de prueba**

| Parámetro | Condición | Estadístico bajo $H_0$ |
|---|---|---|
| $\mu$ | $\sigma$ conocido | $Z = \dfrac{\bar X - \mu_0}{\sigma/\sqrt n} \sim N(0;1)$ |
| $\mu$ | $\sigma$ desconocido, población normal | $T = \dfrac{\bar X - \mu_0}{S/\sqrt n} \sim t_{n-1}$ |
| $\pi$ | — | $Y$ = cantidad de éxitos en la muestra $\sim Bi(n;\ \pi_0)$ |
| $\sigma^2$ | población normal | $\chi^2 = \dfrac{(n-1)S^2}{\sigma_0^2} \sim \chi^2_{n-1}$ |

- **Región de rechazo con $\alpha$:**
  - bilateral: dos valores críticos, $\alpha/2$ en cada cola;
  - unilateral: un solo valor crítico, con todo $\alpha$ en la cola que indica $H_a$.
- **Proporción** (p. 24): se trabaja directo con la binomial $Y \sim Bi(n;\ \pi_0)$. El valor crítico es un percentil de la binomial.
  - Como es **discreta**, no es lo mismo $<$ que $\le$.
  - El **$\alpha$ real** (lo que acumula el valor crítico) casi nunca coincide con el planteado.
- **Varianza:** el teórico no desarrolla la prueba, pero sí la distribución (p. 8). En los finales aparece como "¿se modificó la variancia/el desvío?". Se resuelve con el estadístico $\chi^2$ o con el intervalo de $\sigma^2$.

**Prueba con un intervalo de confianza** (p. 23). Si el intervalo **no incluye** a $\theta_0$, se rechaza $H_0$.

- Prueba bilateral con nivel $\alpha$ → intervalo de nivel $1-\alpha$.
- Prueba unilateral → hay que "adaptar" el intervalo y dejar todo $\alpha$ de un solo lado.

**Conclusión, siempre con el nivel y en contexto:**

- Si se rechaza: "Con un nivel de significación de 0,05, existe evidencia para afirmar que μ > 260."
- Si no se rechaza: "…no hay suficiente evidencia para afirmar que…"

<div style="page-break-before: always"></div>

## Ejercicios de final — media

### Ejercicio 1 (Final 14/02/2023, ejercicio 3)

En un proceso de producción, una de las características más importantes es la dureza de las piezas. Se pretende que la media (de todo el proceso) de la dureza sea superior a 3 unidades. En la empresa desean saber si el proceso cumple con lo pretendido en relación a la dureza y a tal fin toman una muestra aleatoria de 40 piezas y miden la dureza en cada una de ellas. Con los datos obtienen: media de la muestra 3,200479; desvío de la muestra 0,343.

**c)** En cuanto a lo que se pretende (que se indica en el enunciado), defina el parámetro que se debe estimar y su estimador. Indique la distribución (con sus parámetros) de dicho estimador; justifique.

**d)** Realice inferencia y concluya sobre lo que se pretende.

### Ejercicio 2 (Final 15/12/2020, ejercicio 4)

La resistencia a la rotura de los cables producidos por un fabricante tiene una media de 90 kg y una desviación estándar de 5 kg. Mediante una nueva técnica en el proceso de fabricación se aspira a que la resistencia media sea incrementada (también con la nueva técnica podría cambiar el desvío). Se ensaya una muestra de 20 unidades del nuevo proceso y se encuentra que su resistencia media es de 93 kg y el desvío estándar de 5,5 kg.

**a)** ¿Puede sostenerse, con un 95 % de confianza, que existe un aumento en la resistencia media de los cables?

**b)** Interprete el significado del 95 % de confianza.

**c)** ¿Existe suficiente evidencia para inferir que la variancia se ha modificado? Justifique.

### Ejercicio 3 (Final 09/03/2021, ejercicio 4)

En una oficina, el tiempo que le demanda a un operario experimentado la ejecución de un determinado trabajo es una variable aleatoria con distribución normal, con media y desviación estándar igual a 5 y 0,3 minutos respectivamente. El gerente de planta sospecha que para un empleado recientemente incorporado dicha media es diferente. Se selecciona una muestra de 11 tiempos que le demanda al operario recientemente incorporado la ejecución de dicho trabajo, obteniéndose los siguientes valores en minutos:

4,8 — 5,6 — 5,3 — 5,2 — 4,9 — 4,7 — 5,7 — 4,9 — 5,7 — 4,9 — 4,6

**a)** Defina la unidad de análisis, la población, la característica en estudio y su clasificación.

**b)** ¿Existe suficiente evidencia para considerar que el tiempo medio de operación para dicho empleado es distinto a 5 minutos? Considere un nivel de confianza de 0,95. Justifique su respuesta.

**c)** ¿Qué puede concluir para el desvío estándar del tiempo de operación para dicho empleado? Considere un nivel de confianza de 0,95. Justifique su respuesta.

### Ejercicio 4 (Final 20/05/2025, ejercicio 2)

*(Del ejercicio 1 de ese final.)* Se compara el cemento fabricado por dos proveedores. Interesa estudiar la resistencia a la compresión del cemento. Se cuenta con una muestra de 25 probetas de cada proveedor, a las que se les midió la resistencia a la compresión en MPa:

| Variable | N | Media | Desv. Est. |
|---|---|---|---|
| Resist. C1 | 25 | 47,97 | 5,58 |
| Resist. C2 | 25 | 39,65 | 5,57 |

Considere que se desea hacer inferencia sobre la media de la resistencia para ambos proveedores, la cual se requiere que sea mayor a 45 MPa.

**a)** Defina parámetro de interés y estimador muestral. ¿Qué distribución tiene el estimador? Indique si debe hacer algún supuesto para poder afirmar dicha distribución.

**b)** Realice las inferencias correspondientes para ambos proveedores y analice el requerimiento.

**c)** Realice una prueba de hipótesis (para cada proveedor) para analizar el requerimiento.

### Ejercicio 5 (Final 29/09/2026, ejercicio 4, ítems d, e y f)

*(Continúa el ejercicio 3 de la práctica de U5a.)* Válvulas hidráulicas, presión máxima normal. Muestra de 36 válvulas, $IC_{\mu;\,98\%} = (72{,}4 ;\ 75{,}6)$ MPa. La especificación establece que la presión media debe ser superior a 70 MPa.

**d)** Plantee las hipótesis necesarias para determinar si existe evidencia de que la presión media supera los 70 MPa.

**e)** Utilizando el intervalo de confianza dado, concluya respecto de las hipótesis planteadas.

**f)** Realice nuevamente el contraste mediante una región de rechazo, utilizando un nivel de significación compatible con el intervalo anterior. Indique el estadístico de prueba, su distribución y grafique la región de rechazo.

### Ejercicio 6 (Final 11/03/2025, ejercicio 2, ítems c y d)

*(Continúa el ejercicio 4 de U5a.)* Resúmenes de aproximadamente 200 palabras; muestra de 35: $\bar x = 192$, $s = 21$.

**c)** Plantee hipótesis para analizar si el promedio de palabras de los resúmenes es 200 o no. Escriba el estadístico de prueba y su distribución bajo $H_0$.

**d)** Observando el intervalo de confianza, indique si se rechaza o no la hipótesis nula. Concluya.

### Ejercicio 7 (Final 28/09/2021, ejercicio 4)

Una máquina automática envasa aceite en latas de capacidad fija. La cantidad envasada en cada lata es una variable aleatoria $X$ distribuida normalmente.

| Cantidad envasada (litros) | Número de latas |
|---|---|
| $4{,}2 \le x < 4{,}3$ | 5 |
| $4{,}3 \le x < 4{,}4$ | 25 |
| $4{,}4 \le x < 4{,}5$ | 40 |
| $4{,}5 \le x < 4{,}6$ | 26 |
| $4{,}6 \le x < 4{,}7$ | 4 |
| Total | 100 |

**a)** A los efectos de cumplir con las especificaciones interesa controlar si el promedio de la cantidad envasada en cada lata es de 4,5 litros. A tal fin se toma una muestra al azar de 100 latas (tabla). ¿Puede usted concluir en base a estos datos que se cumplen las especificaciones con respecto al promedio de 4,5 litros por lata? Justifique su respuesta.

**b)** Estime puntualmente la proporción de latas con contenido superior a 4,5 litros y dé una cota del error de la estimación.

<div style="page-break-before: always"></div>

## Ejercicios de final — proporción

### Ejercicio 8 (Final 11/03/2025, ejercicio 3)

Una empresa tiene un equipo informático que funciona 24 hs todos los días del año. Cuando el equipo levanta una determinada temperatura envía un aviso de precaución. Se quiere analizar la proporción de días en los que en algún momento del mismo se envía algún aviso por temperatura. Se piensa que esto ocurre en una proporción mayor al 20 %. En una muestra de 90 días, se encontró que en 25 se envió algún aviso.

**a)** Defina población y parámetro de interés.

**b)** Plantee hipótesis de manera que si rechaza $H_0$ se prueba lo que se piensa. Indique un estadístico de prueba y su distribución bajo $H_0$.

**c)** Realice la prueba de hipótesis. Muestre todos los pasos y realice un gráfico mostrando la distribución del estimador indicada en b, agregue el valor crítico, la región de rechazo y el valor observado en la muestra.

### Ejercicio 9 (Final 20/05/2025, ejercicio 3, ítems b y d)

*(Continúa el ejercicio 9 de U5a.)* Proporción de días con interrupción del servicio en algún transformador. Se piensa que es menor al 15 %. En una muestra de 80 días, en 10 se interrumpió el servicio.

**b)** Se define la variable (antes de tomar la muestra): cantidad de días en los que se interrumpe el servicio en algún transformador en una muestra de 80 días. ¿Cuál es la probabilidad de que en menos de 10 días se interrumpa el servicio? ¿Cuánto vale la esperanza de dicha variable? (Sólo para este ítem suponga que el parámetro vale 0,15.)

**d)** Plantee hipótesis de manera que si rechaza $H_0$ se prueba lo que se piensa. Realice la prueba de hipótesis. Muestre todos los pasos y realice un gráfico mostrando la distribución del estimador bajo $H_0$, agregue el valor crítico, la región de rechazo y el valor observado en la muestra.

### Ejercicio 10 (Final 29/09/2026, ejercicio 5)

Una empresa desarrolla sensores para sistemas de monitoreo industrial. Uno de los indicadores de calidad es la proporción de sensores que presentan una falla durante el ensayo final. Antes de implementar una modificación en el proceso de fabricación, la proporción histórica de sensores defectuosos era del 5 %. Luego de implementar la modificación, se seleccionaron aleatoriamente 120 sensores, de los cuales 3 presentaron fallas durante el ensayo. La empresa quiere determinar si existe evidencia de que la proporción de sensores defectuosos disminuyó.

**a)** Defina la población, el parámetro de interés y el estadístico utilizado para realizar inferencia. Indique su distribución exacta.

**b)** Plantee las hipótesis estadísticas correspondientes al objetivo del estudio.

**c)** A partir de la muestra se obtuvo el siguiente intervalo de confianza unilateral del 95 % para la proporción: $IC_{\pi;\,95\%} = (0 ;\ 0{,}049)$. Utilizando el intervalo, concluya respecto de las hipótesis planteadas.

**d)** Indique qué distribución tiene el estadístico de prueba bajo $H_0$ y qué aproximación podría utilizarse para realizar el contraste. Justifique.

**e)** Explique qué diferencia conceptual existe entre no rechazar $H_0$ y afirmar que $H_0$ es verdadera.

### Ejercicio 11 (Final 14/02/2023, ejercicio 4)

En un sistema de recepción de llamadas de emergencias el 15 % de los llamados resultaban ser falsos. Con el objeto de reducir este porcentaje, se realizaron campañas de concientización. Después de realizada la campaña se observó la veracidad de los llamados durante un cierto período. Se encontró que de 100 llamados, 6 eran falsos.

**a)** Defina el parámetro que se está estimando y su estimador muestral.

**b)** ¿Puede concluir que se logró reducir el porcentaje de llamados falsos?

### Ejercicio 12 (Final 05/03/2024, ejercicio 4)

Un fabricante sostiene que el porcentaje de productos defectuosos de su producción no es mayor del 5 %. Una compañía decide poner a prueba la afirmación del comerciante y selecciona al azar de su inventario 200 unidades de ese producto. En la muestra encuentra 14 unidades defectuosas.

**A)** ¿Tiene razones la compañía para sospechar de la afirmación del fabricante? Justifique.

**B)** Si se quisiera disminuir el error de estimación en un 10 %, ¿cuál debería ser el nivel de confianza?

**C)** Calcule la probabilidad de que en una muestra de tamaño 200 haya 14 o más unidades defectuosas, cuando el 5 % de los productos del proceso de producción es defectuoso.

**D)** Ejemplifique con los datos del problema los conceptos de parámetros y estadísticos.

## Teoría de pruebas de hipótesis que tomaron en estos finales

1. **(29/09/2026)** ¿Qué diferencia conceptual existe entre no rechazar $H_0$ y afirmar que $H_0$ es verdadera? *(Es el 10e.)*
2. **(11/03/2025)** V/F, justifique: en una prueba de hipótesis, si no se rechaza $H_0$, se prueba lo planteado en $H_0$ con un determinado nivel de confianza elegido.
3. **(15/12/2020)** Interprete el significado del 95 % de confianza. *(Es el 2b.)*
4. **(09/03/2021)** a) Ejemplifique en el contexto del ejercicio 4 cuáles de los valores dados o calculados son parámetros o estadísticos, indicando además la diferencia conceptual entre los mismos. f) ¿Cuál es el estimador de la proporción poblacional? ¿Cómo se distribuye?
5. **(Plan, sale como teoría)** Defina error de tipo I y de tipo II. ¿Cuál de los dos se controla con α? ¿Cuál se puede cometer si no se rechaza $H_0$?
