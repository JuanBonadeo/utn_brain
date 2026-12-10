# PyE — Ejercicios de final resueltos

Un ejercicio por tipo, resuelto como se entrega en el final. Las probabilidades llevan 4 decimales. Los finales de 2025 y 2026 quedan para los simulacros.

## 1. Descriptiva (Final 18/05/2021, ej. 1 a–c)

Velocidad de 100 vehículos en un punto de una autopista:

| km/h | (92;98] | (98;104] | (104;110] | (110;116] | (116;122] |
|---|---|---|---|---|---|
| Vehículos | 12 | 18 | 42 | 15 | 13 |

**a)**

- **Variable:** $X$, velocidad de un vehículo al pasar por ese punto, en km/h. Es **cuantitativa continua**.
- Los datos son una **muestra**: 100 vehículos de todos los que pasan por la autopista.

**b)** Histograma: en el eje horizontal los intervalos de velocidad y en el vertical la cantidad de vehículos, con barras contiguas de igual ancho (6 km/h). Para este tipo de variable también se pueden hacer un **polígono de frecuencias**, una **ojiva** (frecuencias acumuladas) o un **diagrama de caja**.

**c)** Frecuencias acumuladas: 12, 30, **72**, 87, 100. La mediana ocupa la posición $n/2 = 50$, que cae en el intervalo **(104 ; 110]** km/h.

- Es un **estadístico**: se calcula con la muestra y cambiaría con otra muestra.

## 2. Normal: inversa y suma (Final 14/02/2023, ej. 1)

$X$: longitud de una pieza, en mm, con $X \sim N(\mu = 250 \text{ mm} ;\ \sigma)$.

**a) Desvío, si el 10 % mide menos de 240 mm.**
$$P(X < 240) = 0{,}10 \ \Rightarrow\ \frac{240 - 250}{\sigma} = z_{0,10} = -1{,}2816 \ \Rightarrow\ \sigma = \frac{-10}{-1{,}2816} = 7{,}8027 \text{ mm}$$

**b) Porcentaje que se aleja más de 15 mm de 250.** Es la zona **afuera** del intervalo (235 ; 265):
$$P(X<235) + P(X>265) = 2\,P\!\left(Z > \frac{15}{7{,}8027}\right) = 2\,P(Z > 1{,}9223) = 2 \cdot 0{,}0273 = 0{,}0546$$

Conclusión: el 5,46 % de las piezas se aleja más de 15 mm de los 250 mm.

**c) Longitud total de 5 piezas en serie mayor a 1260 mm.**

- $S = \sum_{i=1}^{5} X_i$: longitud total de las 5 piezas, en mm. Las longitudes son independientes, porque las piezas se eligen al azar.
- $E(S) = 5 \cdot 250 = 1250$ mm.
- $V(S) = 5 \cdot 7{,}8027^2 = 304{,}41$ mm², así que $\sigma_S = 17{,}4474$ mm.
- Por la **propiedad reproductiva de la normal**, $S \sim N(1250 ;\ 17{,}4474)$ de forma **exacta**.
$$P(S > 1260) = P\!\left(Z > \frac{1260 - 1250}{17{,}4474}\right) = P(Z > 0{,}5732) = 0{,}2833$$

Conclusión: la probabilidad de que la longitud total de 5 piezas supere los 1260 mm es 0,2833.

<div style="page-break-before: always"></div>

## 3. Exponencial, Poisson y binomial (Final 01/12/2020, ej. 2)

El tiempo de atención de pasajeros sin pasaje es exponencial, con promedio de 5 minutos.

**a)** $T$: tiempo de atención de un pasajero sin pasaje, en minutos. Como $E(T) = 1/\lambda = 5$, $\lambda = 0{,}2$ por minuto y $T \sim Exp(\lambda = 0{,}2)$.
$$P(T < 3{,}5) = 1 - e^{-0{,}2 \cdot 3{,}5} = 1 - e^{-0{,}7} = 0{,}5034$$

**b)** $X_1$: cantidad de pasajeros sin pasaje atendidos en 1 minuto.

- Por la **vinculación entre exponencial y Poisson** (mismo $\lambda$, misma unidad), $X_t \sim Po(\lambda t = 0{,}2\,t)$, así que $X_1 \sim Po(0{,}2)$.
- Se atienden en promedio $E(X_1) = 0{,}2$ pasajeros por minuto.

**c)** $Y$: cantidad, de los 10 pasajeros, atendidos en menos de 3,5 minutos.

- $Y \sim Bi(n = 10 ;\ \pi = 0{,}5034)$, ya que:
  - cada pasajero se atiende en menos de 3,5 min o no;
  - la probabilidad 0,5034 (del ítem a) es la misma para todos;
  - los pasajeros se eligen al azar, así que son independientes;
  - $n = 10$ es fijo.
$$P(Y \ge 2) = 1 - P(Y=0) - P(Y=1) = 1 - 0{,}0009 - 0{,}0092 = 0{,}9898$$

Conclusión: la probabilidad de que al menos 2 de los 10 pasajeros sean atendidos en menos de 3,5 minutos es 0,9898.

## 4. Combinación lineal de normales (Final 24/08/2021, ej. 3)

$T_A \sim N(30 ;\ 3)$ días y $T_B \sim N(20 ;\ 2)$ días, independientes. La etapa B empieza 5 días después de terminar la A.

- $T = T_A + 5 + T_B$: tiempo total de la obra, en días.
- $E(T) = 30 + 5 + 20 = 55$ días.
- $V(T) = V(T_A) + V(T_B) = 3^2 + 2^2 = 13$ días². La constante 5 no aporta varianza. Así, $\sigma_T = \sqrt{13} = 3{,}6056$ días.
- Por la **propiedad reproductiva de la normal**, $T \sim N(55 ;\ 3{,}6056)$, exacta.
$$P(T > 70) = P\!\left(Z > \frac{70 - 55}{3{,}6056}\right) = P(Z > 4{,}16) = 0{,}0000159$$

Conclusión: es prácticamente imposible (probabilidad 0,0000159) que la obra demore más de 70 días. El valor es razonable: 70 está a más de 4 desvíos de la media.

## 5. Teorema central del límite (Final 18/05/2021, ej. 3)

El tiempo de fabricación de una pieza tiene media 3 h y desvío 1 h, con distribución desconocida. ¿Probabilidad de que 110 h alcancen para fabricar 35 piezas?

- $X_i$: tiempo de fabricación de la pieza $i$, en horas. $S = \sum_{i=1}^{35} X_i$: tiempo total de las 35 piezas. Los tiempos son independientes.
- $E(S) = 35 \cdot 3 = 105$ h.
- $V(S) = 35 \cdot 1^2 = 35$ h², así que $\sigma_S = \sqrt{35} = 5{,}9161$ h.
- Como la distribución de $X_i$ es desconocida y $n = 35$ es grande, por el **TCL** $S \approx N(105 ;\ 5{,}9161)$, **aproximada**.
- "Alcanza" significa $S \le 110$:
$$P(S \le 110) \approx P\!\left(Z \le \frac{110 - 105}{5{,}9161}\right) = P(Z \le 0{,}8452) = 0{,}8010$$

Conclusión: la probabilidad de que 110 horas alcancen para fabricar las 35 piezas es aproximadamente 0,8010.

<div style="page-break-before: always"></div>

## 6. Intervalo de confianza inverso (Final 18/05/2021, ej. 4)

Peso de los panes normal con $\sigma = 30$ g; $n = 100$; $IC = (128{,}12 ;\ 140{,}88)$; la cadena exige un promedio de al menos 130 g.

- Población: los panes producidos después de las modificaciones.
- $X$: peso de un pan, en g, con $X \sim N(\mu ;\ 30)$.
- $\mu$: peso promedio poblacional.

**a)** El intervalo $\bar x \pm z_{1-\alpha/2}\,\sigma/\sqrt n$ está centrado en $\bar x$:
$$\bar x = \frac{128{,}12 + 140{,}88}{2} = 134{,}5 \text{ g} \qquad \varepsilon = \frac{140{,}88 - 128{,}12}{2} = 6{,}38 \text{ g}$$
$$z_{1-\alpha/2} = \frac{\varepsilon\sqrt n}{\sigma} = \frac{6{,}38 \cdot 10}{30} = 2{,}1267 \approx 2{,}13 \ \Rightarrow\ 1 - \alpha = 2\,P(Z < 2{,}13) - 1 = 2 \cdot 0{,}9834 - 1 = 0{,}9668$$

La estimación puntual es 134,5 g y el nivel de confianza, 96,7 %.

**b)** Antes de tomar la muestra, la probabilidad de que el intervalo que se iba a obtener **cubra al peso promedio poblacional μ** era 0,967. Una vez calculado, (128,12 ; 140,88) cubre o no a μ, y se habla de una **confianza** del 96,7 %.

**c)** Puesto que el extremo inferior (128,12 g) es menor que 130 g, con una confianza del 96,7 % hay valores posibles de μ por debajo de 130 g. **No se puede asegurar** que se cumpla la exigencia.

**d)** Para que $\varepsilon = 3$ g, con el mismo nivel de confianza:
$$n = \left(\frac{z_{1-\alpha/2}\,\sigma}{\varepsilon}\right)^2 = \left(\frac{2{,}1267 \cdot 30}{3}\right)^2 = 452{,}27 \ \Rightarrow\ n = 453$$

Hacen falta **353 observaciones más** que las 100 ya tomadas.

## 7. Prueba de hipótesis para la media y la varianza (Final 15/12/2020, ej. 4)

Antes, la resistencia de los cables era de media 90 kg y desvío 5 kg. Con la nueva técnica, una muestra de $n = 20$ dio $\bar x = 93$ kg y $s = 5{,}5$ kg.

- $X$: resistencia a la rotura de un cable del nuevo proceso, en kg. Se supone $X \sim N(\mu ;\ \sigma)$.
- Parámetros: $\mu$ y $\sigma^2$ del nuevo proceso.

**a) ¿Aumentó la resistencia media?**

1. $H_0)\ \mu = 90$; $H_a)\ \mu > 90$, porque la sospecha es un aumento.
2. $\sigma$ es desconocido (puede haber cambiado), así que $T = \dfrac{\bar X - 90}{S/\sqrt{20}} \sim t_{19}$ bajo $H_0$.
3. $\alpha = 0{,}05$.
4. Unilateral derecha: $t_{19;\,0{,}95} = 1{,}7291$. Se rechaza $H_0$ si $t_{obs} > 1{,}7291$. *(Gráfico: curva $t_{19}$ con la cola derecha de área 0,05 sombreada a partir de 1,7291.)*
5. $t_{obs} = \dfrac{93 - 90}{5{,}5/\sqrt{20}} = 2{,}4393 > 1{,}7291$ → **se rechaza $H_0$**.

Conclusión: con un nivel de significación de 0,05, hay evidencia de que la nueva técnica aumentó la resistencia media de los cables.

**b)** Que $\alpha = 0{,}05$ significa que, si la media realmente siguiera siendo 90 kg, la probabilidad de concluir por error que aumentó (**error de tipo I**) es como máximo 0,05.

**c) ¿Se modificó la variancia?**

1. $H_0)\ \sigma^2 = 25$; $H_a)\ \sigma^2 \ne 25$.
2. $\chi^2 = \dfrac{(n-1)S^2}{25} \sim \chi^2_{19}$ bajo $H_0$, con población normal.
3. $\alpha = 0{,}05$.
4. Bilateral: $\chi^2_{19;\,0{,}025} = 8{,}9065$ y $\chi^2_{19;\,0{,}975} = 32{,}8523$. Se rechaza $H_0$ si $\chi^2_{obs}$ cae afuera de (8,9065 ; 32,8523).
5. $\chi^2_{obs} = \dfrac{19 \cdot 5{,}5^2}{25} = 22{,}99$, que queda dentro → **no se rechaza $H_0$**.

Conclusión: con un nivel de significación de 0,05, no hay evidencia suficiente para afirmar que la variancia cambió.

<div style="page-break-before: always"></div>

## 8. Prueba de hipótesis para una proporción (Final 05/03/2024, ej. 4)

El fabricante dice que el porcentaje de defectuosos no es mayor al 5 %. En 200 unidades hubo 14 defectuosas.

- Población: los productos del fabricante. Variable de Bernoulli: $X = 1$ si el producto es defectuoso.
- $\pi$: proporción de defectuosos en la producción.
- Estadísticos: $Y$, cantidad de defectuosos en la muestra de 200, y $f_r = Y/200$, con $f_o = 14/200 = 0{,}07$.

**A) ¿Tiene razones la compañía para sospechar?**

1. $H_0)\ \pi = 0{,}05$; $H_a)\ \pi > 0{,}05$, porque la compañía sospecha que es mayor.
2. Bajo $H_0$: $Y \sim Bi(200 ;\ 0{,}05)$, con $E(Y) = 10$.
3. $\alpha = 0{,}05$.
4. Se busca el menor $y_c$ con $P(Y \ge y_c) \le 0{,}05$: $P(Y \ge 15) = 0{,}0781$ (no sirve) y $P(Y \ge 16) = 0{,}0444$, así que $y_c = 16$. Se rechaza $H_0$ si $y_{obs} \ge 16$; el $\alpha$ real es 0,0444. *(Gráfico: barras de la $Bi(200;\,0{,}05)$, con la región $Y \ge 16$ marcada y $y_{obs} = 14$ señalado.)*
5. $y_{obs} = 14 < 16$ → **no se rechaza $H_0$**.
   - Con la aproximación normal: $z = \dfrac{0{,}07 - 0{,}05}{\sqrt{0{,}05 \cdot 0{,}95/200}} = 1{,}30 < 1{,}645$, la misma decisión.

Conclusión: con un nivel de significación de 0,05, **no hay evidencia suficiente** para sospechar de la afirmación del fabricante. Esto no prueba que el fabricante tenga razón.

**C) Probabilidad de 14 o más defectuosos si $\pi = 0{,}05$:**

$P(Y \ge 14) = 1 - P(Y \le 13) = 0{,}1299$. Con un 5 % de defectuosos, encontrar 14 o más en 200 no es raro, y eso es coherente con no haber rechazado $H_0$.
