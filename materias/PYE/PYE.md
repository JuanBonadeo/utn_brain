# Probabilidad y Estadística — Wiki

> Materia de 3° (pendiente: se rinde el final). **Mesa: martes 15/12/2026.** Plan de preparación en [[plan-final-15-12]] (`estudio/final/plan-final-15-12.md`). Teoría con respuestas modelo en [[banco-preguntas-teoria]].
>
> **Consulta:** jueves 10/12/2026, 20 hs, por Zoom con Sara De Federico — [utn.zoom.us/j/4503847178](https://utn.zoom.us/j/4503847178), ID 450 384 7178 (figura como "Consulta PyE UTN FRRo ISI").
>
> **Formato del final (2023–2026):** 4 o 5 problemas, con la teoría adentro (un ejercicio de V/F o "Responda"). Casi siempre arranca con U1 (histograma o boxplot). Siempre trae una suma de v.a. (normales o TCL), y casi siempre pruebas de hipótesis de media y de proporción con la región de rechazo graficada. Piden mucho definir población, variable y parámetro. Inferencia (U5) entró en los 34 finales del Drive (2010–2026). Desde 2020, Bayes aparece poco.

## Índice
1. Unidad 1 — Tratamiento de datos
2. Unidad 2 — Probabilidad
3. Unidad 3 — Variables aleatorias y sus distribuciones
4. Unidad 4 — Distribuciones de probabilidad conjunta, sumas de v.a. y TCL
5. Unidad 5 — Distribuciones muestrales e inferencia estadística

**Cómo está armada cada unidad:** Conceptos clave → Desarrollo → Ejercicios resueltos tipo → Dudas / pendientes → Fuentes.

## Desarrollo

### Unidad 1 — Tratamiento de datos

#### Conceptos clave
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

#### Desarrollo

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
| Moda $\hat x$ | Valor (o intervalo) de mayor frecuencia | La cátedra la anota $\hat x$. Puede no existir o haber varias. **Única que sirve para variables cualitativas** |
| Cuartiles $q_1, q_2, q_3$ | Menores valores que acumulan al menos el 25 %, 50 % y 75 % | $q_2 = \tilde x = p_{50}$ |

**Forma de la distribución**
- **Simétrica** y unimodal: media = mediana = moda.
- **Asimétrica a derecha** (cola hacia los valores altos): moda < mediana < media.
- **Asimétrica a izquierda:** media < mediana < moda.
- El lado de la asimetría lo marca **la cola**, no el pico. La media se corre hacia la cola porque es sensible a los extremos.
- Regla rápida: **media > mediana → asimétrica a derecha**; media < mediana → asimétrica a izquierda. Lo confirma el gráfico del *Material Teórico 2023* (p. 25, `archivo/Material de Cursado/1 - Tratamiento de datos/`): pico a la izquierda, cola a la derecha y, de izquierda a derecha, $\hat x < \tilde x < \bar x$.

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
- **Criterio del box-plot** (usado en el final 2026-09): son atípicos los valores fuera de $[q_1 - 1{,}5\,RIQ;\ q_3 + 1{,}5\,RIQ]$.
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

#### Ejercicios resueltos tipo
- Se completa a medida que se resuelven los ejercicios del plan.

#### Dudas / pendientes
- La cátedra define la mediana como "el menor valor que acumula al menos el 50 %". En los finales con tabla agrupada sólo piden **el intervalo** de la mediana o de los cuartiles, no interpolar.

- **Fuentes:** `fuentes/resumen-pye-gdoc.docx` §Tratamiento de datos. En la reserva: `archivo/Material de Cursado/1 - Tratamiento de datos/`.

### Unidad 2 — Probabilidad
- Pendiente de desarrollar.
- **Fuentes:** resumen §Probabilidad. En la reserva: `archivo/Material de Cursado/2 - Probabilidad/`.

### Unidad 3 — Variables aleatorias y sus distribuciones
- Pendiente de desarrollar.
- **Fuentes:** resumen §Variables aleatorias discretas y continuas. En la reserva: `archivo/Material de Cursado/3 - Variables aleatorias y sus distribuciones/`.

### Unidad 4 — Distribuciones de probabilidad conjunta, sumas de v.a. y TCL
- Pendiente de desarrollar.
- **Fuentes:** resumen §Variables aleatorias en dos dimensiones y §Suma de variables aleatorias. En la reserva: `archivo/Material de Cursado/4 - Distribuciones de probabilidad conjunta/`.

### Unidad 5 — Distribuciones muestrales e inferencia estadística
- Pendiente de desarrollar.
- **Fuentes:** resumen §Inferencia estadística. En la reserva: `archivo/Material de Cursado/5 - Distribuciones Muestrales e Inferencia Estadística/`.

## Log
- 2026-12-06: alta de la materia. Se bajó el Drive de la facu a `archivo/`. A `fuentes/` se copiaron los finales 2020–2026, la teoría de finales y las tablas, y se sumó el resumen compartido (Google Doc). Se clasificaron por tema los 34 finales de práctica (2010–2026) y se armó el plan para la mesa del 15/12.
- 2026-12-06: banco de preguntas de teoría con respuestas modelo (`estudio/final/teoria/banco-preguntas-teoria.md` + PDF). Junta la teoría de los finales 2020–2026, los *Fundamentos teóricos de Exámenes* y la *Autoevaluación* de la cátedra (50 puntos).
- 2026-12-06: U1 desarrollada (conceptos, fórmulas de posición y dispersión, forma, regla empírica, atípicos, box-plot, transformación lineal) a partir del resumen.
- 2026-12-09: se anotó la consulta con De Federico (jueves 10/12, 20 hs, Zoom).
