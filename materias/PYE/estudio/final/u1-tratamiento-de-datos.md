# Probabilidad y Estadística — Unidad 1: Tratamiento de datos

Teoría y fórmulas para el final del 15/12.

## Conceptos clave
- **Población:** conjunto de **todas** las unidades elementales sobre las que se quiere concluir. Puede ser finita, de tamaño $N$, o infinita.
- **Unidad elemental:** cada elemento de la población.
- **Muestra:** subconjunto observado, de tamaño $n$. Sólo una muestra **aleatoria** (probabilística) permite extender las conclusiones a la población. Una muestra **por conveniencia** puede estar sesgada.
- **Variable** (mayúscula, $X$; sus valores en minúscula, $x$). Puede ser:
  - **cualitativa** o atributo: clasifica en categorías;
  - **cuantitativa discreta:** conteos, valores enteros;
  - **cuantitativa continua:** mediciones.
- **Parámetro y estadístico:**
  - El **parámetro** resume a la población y se escribe con letras griegas: $\mu$, $\sigma$, $\pi$.
  - El **estadístico** resume a la muestra: $\bar x$, $s$, $\hat p$.
  - Con un **censo** se obtienen los parámetros directamente. Con un **muestreo**, hay que **inferir**: eso es la U5.
- **Análisis descriptivo vs. inferencial:** el descriptivo resume con tablas, gráficos e indicadores. El inferencial extiende las conclusiones de la muestra a la población con un riesgo controlado.

## Desarrollo

**Distribución de frecuencias**
- $n_k$: frecuencia absoluta.
- $f_k = n_k/n$: frecuencia relativa; $\sum f_k = 1$.
- $N_k$, $F_k$: frecuencias acumuladas, es decir, cuántos o qué proporción tiene valores $\le x_k$.
- Si la variable es continua, se agrupa en intervalos de clase **semiabiertos** $[a;b)$, preferentemente de igual amplitud.

**Gráficos según el tipo de variable**
- Cualitativa: circular, barras, Pareto.
- Discreta: bastones.
- Continua:
  - **histograma**: base igual a la amplitud del intervalo y **área proporcional a la frecuencia**;
  - polígono de frecuencias y polígono acumulado;
  - tallo y hoja.
- **Serie de tiempo:** muestra tendencias y ciclos. Si los hay, no tiene sentido resumir los datos ignorando el tiempo.

**Medidas de posición**

| Medida | Cálculo | Notas |
|---|---|---|
| Media | $\bar x = \frac{1}{n}\sum x_i$; agrupados: $\bar x = \frac{1}{n}\sum x_k\, n_k$, con $x_k$ = **punto medio** del intervalo | **Sensible** a valores extremos. Poblacional: $\mu$ |
| Mediana $\tilde x$ | Menor valor que acumula al menos el 50 %. Con $n$ impar, el dato central; con $n$ par, el promedio de los dos centrales | **No sensible** a extremos. En una tabla, se busca en $F_k$ dónde se pasa de 0,5 |
| Moda | Valor (o intervalo) de mayor frecuencia | Puede no existir o haber varias. **Única que sirve para variables cualitativas** |
| Cuartiles $q_1, q_2, q_3$ | Menores valores que acumulan al menos el 25 %, 50 % y 75 % | $q_2 = \tilde x = p_{50}$ |

**Forma de la distribución**
- **Simétrica** y unimodal: media = mediana = moda.
- **Asimétrica a derecha** (cola hacia los valores altos): moda < mediana < media.
- **Asimétrica a izquierda:** media < mediana < moda.
- El lado de la asimetría lo marca **la cola**, no el pico. La media se corre hacia la cola porque es sensible a los extremos.

**Medidas de dispersión**

| Medida | Cálculo | Notas |
|---|---|---|
| Rango | $x_{max} - x_{min}$ | Muy sensible a un solo valor extremo |
| Varianza muestral | $s^2 = \frac{1}{n-1}\sum (x_i-\bar x)^2$; agrupados: $\frac{1}{n-1}\sum (x_k-\bar x)^2 n_k$ | Poblacional: $\sigma^2 = \frac1N\sum(x_i-\mu)^2$. Si no se aclara, se usa la muestral |
| Desvío estándar | $s=\sqrt{s^2}$ | En la **misma unidad** que los datos. Sensible a extremos |
| Rango intercuartílico | $RIQ = q_3 - q_1$ | Rango del 50 % central. **No sensible** a extremos |
| Coef. de variación | $CV = \frac{s}{\bar x}\cdot 100\%$ | Sin unidades. Sirve para comparar dispersión entre unidades distintas o medias muy dispares. **Menor CV = más homogéneo** |

**Regla empírica**
- Vale para distribuciones aproximadamente simétricas y campanulares.
- $\bar x \pm s$ contiene alrededor del 68 % de los datos; $\bar x \pm 2s$, alrededor del 95 %; $\bar x \pm 3s$, casi el 100 %.
- Error común: creer que $\bar x\pm s$ es "el rango de variación". Sólo cubre alrededor del 68 %.

**Valores anómalos (outliers)**
- **Criterio z:** $z = \frac{x-\bar x}{s}$. Si $|z|>3$, el valor es anómalo.
- **Criterio del box-plot**: son atípicos los valores fuera de $[q_1 - 1{,}5\,RIQ;\ q_3 + 1{,}5\,RIQ]$.
- **Causas posibles:** error de registro, otra población o un suceso poco común.

**Box-plot**
- Partes:
  - caja de $q_1$ a $q_3$, con una línea en la mediana;
  - bigotes hasta el mínimo y el máximo, o hasta el último valor no atípico.
- La longitud de la caja es el RIQ.
- Muestra simetría y dispersión de un vistazo. Es la herramienta para **comparar** dos grupos.
- Cómo leer la asimetría: si la mediana está corrida hacia $q_1$ y el bigote derecho es largo, hay asimetría a derecha.

**Transformación lineal** $y_i = a x_i + b$
- $\bar y = a\bar x + b$, y lo mismo para la mediana y los cuartiles.
- $s_y = |a|\, s_x$: la constante $b$ no dispersa.
- El CV no cambia si $b=0$ (cambio de escala), pero sí cambia si $b\ne 0$.

**Media combinada:** $\bar x = \frac{n_1\bar x_1 + n_2 \bar x_2}{n_1+n_2}$.

## Ejemplo para fijar ideas
Un servidor responde 5 pedidos en estos tiempos (ms): 12, 13, 14, 15, 50.

**Centro**
- $\bar x = 104/5 = 20{,}8$ ms.
- $\tilde x = 14$ ms.
- Sin el 50, media y mediana valen 13,5. Un solo extremo arrastró la media 7 ms y no movió la mediana.
- La media es mayor que la mediana porque la cola está a la derecha: **asimetría a derecha**.

**Dispersión**
- $s^2 = 1070{,}8/4 = 267{,}7$, así que $s \approx 16{,}4$ ms.
- $CV \approx 79\%$: muy heterogéneo.

**Cuartiles.** Cada dato acumula un 20 %.
- $q_1 = 13$, porque con el segundo dato se acumula el 40 %.
- $q_3 = 15$, porque con el cuarto dato se acumula el 80 %.
- $RIQ = 2$.

**¿El 50 es atípico?**
- **Criterio del box-plot:** el intervalo es $[13-3;\ 15+3] = [10;\ 18]$. **El 50 es atípico.**
- **Criterio z:** $z = (50-20{,}8)/16{,}4 \approx 1{,}8 < 3$, así que **no** saldría atípico.
- **Por qué no coinciden:** el propio 50 infla la media y el desvío. El RIQ, en cambio, es resistente.

**Lo que piden siempre al principio del ejercicio**
- **Población:** todos los pedidos que atiende el servidor.
- **Variable:** $X$ = tiempo de respuesta (ms), cuantitativa continua.
- **Parámetro y estadístico:** $\mu$ (media de todos los pedidos) es fijo y desconocido; $\bar x = 20{,}8$ es un estadístico de esta muestra.

## A tener en cuenta
- La cátedra define la mediana como "el menor valor que acumula al menos el 50 %". En los finales con tabla agrupada sólo piden **el intervalo** de la mediana o de los cuartiles, no interpolar.
