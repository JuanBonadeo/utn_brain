# Simulacro: final 20/05/2025, ejercicios 1 y 2 resueltos

Resolución modelo de los ítems que corresponden a ISI (1 completo, 2a y 2c), escrita como se entrega en el final. Los valores del diagrama de caja son lecturas aproximadas del gráfico del enunciado.

## Ejercicio 1: resistencia del cemento de dos proveedores

> Muestra de 25 probetas de cada proveedor, resistencia a la compresión en MPa. Diagrama de caja y medidas: C1 con $\bar x = 47{,}97$ y $s = 5{,}58$; C2 con $\bar x = 39{,}65$ y $s = 5{,}57$.

**Lectura del diagrama de caja (aproximada):**

| Proveedor | mín | $q_1$ | mediana | $q_3$ | máx | RIQ | media | $s$ |
|---|---|---|---|---|---|---|---|---|
| C1 | ≈ 36,5 | ≈ 43,5 | ≈ 47,5 | ≈ 51,2 | ≈ 59,5 | ≈ 7,7 | 47,97 | 5,58 |
| C2 | ≈ 33 | ≈ 35,3 | ≈ 38 | ≈ 43,8 | ≈ 54 | ≈ 8,5 | 39,65 | 5,57 |

### a) Variable y poblaciones

- **Unidad elemental:** una probeta de cemento.
- **Variable:** $X_i$ = resistencia a la compresión de una probeta de cemento fabricado por el proveedor $i$ ($i = 1, 2$), en MPa. Es **cuantitativa continua**.
- **Poblaciones (son dos):**
  - todas las probetas de cemento fabricado por el proveedor 1;
  - todas las probetas de cemento fabricado por el proveedor 2.

### b) Diferencias entre las distribuciones

Se comparan los cuatro aspectos:

- **Centro:** el proveedor 1 tiene resistencias más altas. Su mediana (≈ 47,5 MPa) y su media (47,97 MPa) superan claramente a las del proveedor 2 (≈ 38 y 39,65 MPa). Toda la caja de C1 está por encima de la mediana de C2.
- **Dispersión:** es prácticamente la misma. Los desvíos son casi iguales (5,58 y 5,57 MPa) y los rangos intercuartílicos son parecidos (≈ 7,7 y ≈ 8,5 MPa).
- **Forma:**
  - C1 es aproximadamente **simétrica**: la mediana está en el centro de la caja, los bigotes tienen largos parecidos y $\bar x \approx$ mediana.
  - C2 es **asimétrica a derecha**: la mediana está pegada a $q_1$, el bigote superior es mucho más largo que el inferior y $\bar x = 39{,}65 >$ mediana ≈ 38.
- **Atípicos:** no se observan en ninguno de los dos.

### c) Verdadero o falso

**c1) "Para el proveedor 2, la mediana será menor a la media": VERDADERO.**
La distribución de C2 es asimétrica a derecha: la mediana está corrida hacia $q_1$ y la cola (el bigote) se extiende hacia los valores altos. La media es sensible a esos valores altos y se corre hacia la cola, mientras que la mediana no. En los datos, mediana ≈ 38 < $\bar x$ = 39,65 MPa.

**c2) "Si se toma al azar una probeta del proveedor 1 y una del proveedor 2, la del proveedor 1 tendrá mayor resistencia": FALSO.**
Las dos distribuciones **se superponen**: C2 llega hasta ≈ 54 MPa y C1 tiene valores desde ≈ 36,5 MPa. Una probeta del proveedor 2 puede tener mayor resistencia que una del proveedor 1 (por ejemplo, 50 contra 40 MPa). El proveedor 1 tiene mayor resistencia **en promedio**, pero eso no se cumple para cada par de probetas.

## Ejercicio 2: inferencia sobre la resistencia media (requerimiento: mayor a 45 MPa)

### a) Parámetro, estimador y distribución

- **Parámetro de interés:** $\mu_i$ = resistencia media a la compresión de **todas** las probetas de cemento del proveedor $i$, en MPa ($i = 1, 2$).
- **Estimador:** $\bar X_i$ = resistencia media de una muestra aleatoria simple de $n = 25$ probetas del proveedor $i$:
$$\bar X_i = \frac{X_{i1} + X_{i2} + \dots + X_{i25}}{25}.$$
- **Distribución:** **suponiendo** que $X_i \sim N(\mu_i;\ \sigma_i)$, por la **propiedad reproductiva** de la normal (combinación lineal de normales independientes):
$$\bar X_i \sim N\!\left(\mu_i;\ \frac{\sigma_i}{\sqrt{25}}\right) \quad\text{(exacta).}$$
- **Supuestos:** población normal y muestra aleatoria simple. Con $n = 25 < 30$ no se puede usar el TCL, así que la normalidad hay que suponerla.
- Como $\sigma_i$ es desconocido, para inferir se usa
$$T = \frac{\bar X_i - \mu_i}{S_i/\sqrt{25}} \sim t_{24}.$$

### c) Prueba de hipótesis para cada proveedor

**1) Hipótesis.** Se quiere probar que se cumple el requerimiento, así que eso va en $H_a$:
$$H_0)\ \mu_i = 45 \qquad H_a)\ \mu_i > 45 \qquad (i = 1, 2).$$

**2) Estadístico y distribución bajo $H_0$:**
$$T = \frac{\bar X_i - 45}{S_i/\sqrt{25}} \sim t_{24} \quad\text{suponiendo } X_i \text{ normal.}$$

**3) Nivel de significación:** se adopta $\alpha = 0{,}05$.

**4) Región de rechazo.** $H_a$ tiene ">", así que la región está en la cola **derecha**. Se rechaza $H_0$ si
$$t_{obs} > t_{24;\,0,95} = 1{,}7109.$$

**5) Valores observados y decisión.**

- **Proveedor 1:**
$$t_{obs,1} = \frac{47{,}97 - 45}{5{,}58/\sqrt{25}} = \frac{2{,}97}{1{,}116} = 2{,}6613 > 1{,}7109 \ \Rightarrow\ \text{se rechaza } H_0.$$
- **Proveedor 2:**
$$t_{obs,2} = \frac{39{,}65 - 45}{5{,}57/\sqrt{25}} = \frac{-5{,}35}{1{,}114} = -4{,}8025 < 1{,}7109 \ \Rightarrow\ \text{no se rechaza } H_0.$$

![Distribución de T bajo H0 con la región de rechazo y los dos valores observados](../../figs/final-2025-05-20-ph-t24.png)

**Conclusiones en contexto:**

- **Proveedor 1:** con un nivel de significación de 0,05, **hay evidencia suficiente** para afirmar que la resistencia media a la compresión del cemento del proveedor 1 es mayor a 45 MPa. **Cumple el requerimiento.**
- **Proveedor 2:** con un nivel de significación de 0,05, **no hay evidencia suficiente** para afirmar que la resistencia media del cemento del proveedor 2 sea mayor a 45 MPa. **No se puede asegurar que cumpla el requerimiento.** La prueba no permite concluir que la media sea menor a 45: no rechazar $H_0$ no afirma nada.

> **Las tres cosas que se cruzaron en tu resolución:**
> - Con $H_a$ de ">", el crítico es $+1{,}7109$ (en la app, $P(X \le x) = 0{,}95$), no $-1{,}7109$.
> - La $t$ está centrada en **0**, no en $\bar x$.
> - Una prueba con $H_a: \mu > 45$ sólo puede concluir "es mayor" o "no hay evidencia de que sea mayor", **nunca** "es menor".
