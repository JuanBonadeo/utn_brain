# Final 29-09-2026 resuelto

Resolución modelo del examen final de Probabilidad y Estadística (UTN FRRo) del 29-09-2026, escrita como se entrega. Notación de la cátedra. Los valores de probabilidad salen de la app *Probability Distributions*; con tabla pueden diferir en el cuarto decimal.

---

## Ejercicio 1: tiempo de respuesta de un sistema de protección térmica

> Se seleccionaron al azar 24 ensayos realizados bajo condiciones normales de funcionamiento. Tiempo en ms:
> $x_{min} = 82$, $q_1 = 96$, $\tilde x = 104$, $q_3 = 118$, $x_{max} = 151$, $\bar x = 108$, $s = 17$.

### a) Unidad elemental, población, variable

- **Unidad elemental:** un ensayo del sistema de protección térmica realizado bajo condiciones normales de funcionamiento.
- **Población:** **todos** los ensayos (posibles) del sistema de protección térmica bajo condiciones normales de funcionamiento.
- **Variable:** $X$ = tiempo de respuesta del sistema en un ensayo, medido en milisegundos, desde que se detecta el aumento anormal de temperatura hasta que se activa el mecanismo de seguridad.
- **Clasificación:** cuantitativa **continua** (un tiempo puede tomar cualquier valor de un intervalo).

**¿Estadísticos o parámetros?** Son **estadísticos**: se calcularon con los datos de una **muestra** de 24 ensayos, no con toda la población. Si se tomara otra muestra de 24 ensayos darían otros valores. Los parámetros correspondientes ($\mu$, $\sigma$, la mediana poblacional) son desconocidos.

### b) Diagrama de caja, RIQ y atípicos

$$RIQ = q_3 - q_1 = 118 - 96 = 22 \qquad 1{,}5\,RIQ = 33$$

$$LI = q_1 - 1{,}5\,RIQ = 96 - 33 = 63 \qquad LS = q_3 + 1{,}5\,RIQ = 118 + 33 = 151$$

Un dato es atípico si es **menor** que 63 o **mayor** que 151:

- $x_{min} = 82 \ge 63$ → no hay atípicos abajo.
- $x_{max} = 151$ **no es mayor** que 151: queda justo en el límite → no es atípico.

**No hay valores atípicos.** Los bigotes van hasta el mínimo (82) y el máximo (151).

![Box-plot de los tiempos de respuesta](../../../figs/final-2026-09-29-boxplot.png)

> **Ojo:** el máximo coincide exactamente con el límite superior. La regla dice "mayor que", así que 151 no es atípico. Escribilo explícito: es el detalle que el ejercicio está probando.

### c) ¿Simétrica?

**No.** Todas las medidas resumen indican **asimetría a derecha** (positiva):

| Indicio | Valores | Lectura |
|---|---|---|
| Media vs. mediana | $\bar x = 108 > \tilde x = 104$ | la media se corre hacia la cola derecha |
| Posición de la mediana en la caja | $\tilde x - q_1 = 8$ vs. $q_3 - \tilde x = 14$ | la mediana está más cerca de $q_1$ |
| Bigotes | $q_1 - x_{min} = 14$ vs. $x_{max} - q_3 = 33$ | el bigote derecho es mucho más largo |

Los valores altos están más dispersos que los bajos: hay una cola hacia los tiempos largos.

### d) Medida de dispersión para comparar con otra variable

Se usa el **coeficiente de variación**, porque no tiene unidades: permite comparar la dispersión de variables medidas en unidades distintas (ms y s) o con medias muy diferentes. El desvío estándar no sirve, porque está en la unidad de cada variable.

$$CV = \frac{s}{\bar x}\cdot 100\,\% = \frac{17}{108}\cdot 100\,\% = 15{,}74\,\%$$

**Interpretación:** el desvío estándar de los tiempos de respuesta representa aproximadamente el **15,7 %** del tiempo medio. Al comparar, la variable con **menor CV** es la más homogénea (relativamente menos dispersa).

> Pasar los tiempos de ms a s es un cambio de escala ($y = x/1000$): $\bar x$ y $s$ se dividen por 1000 y el CV no cambia. Por eso el CV es la medida correcta para esta comparación.

### e) ¿Regla empírica?

**No tiene sentido.** La regla empírica ($\bar x \pm s$ ≈ 68 %, $\bar x \pm 2s$ ≈ 95 %, $\bar x \pm 3s$ ≈ casi todos) vale sólo para distribuciones **aproximadamente simétricas y con forma de campana** (aproximadamente normales). En c) se vio que estos datos son **asimétricos a derecha**, así que los porcentajes de la regla no se pueden garantizar. Además $n = 24$ es una muestra chica.

<div style="break-before: page"></div>

## Ejercicio 2: tiempo entre fallas de un módulo electrónico

### a) Variable y distribución

$X$ = tiempo (en horas) entre dos fallas consecutivas del módulo electrónico.

El dato de 18 h es la **media**, no $\lambda$. En la exponencial $E(X) = 1/\lambda$:

$$E(X) = \frac{1}{\lambda} = 18\ \text{h} \ \Rightarrow\ \lambda = \frac{1}{18}\ \text{fallas por hora} \approx 0{,}0556$$

$$X \sim Exp\!\left(\lambda = \tfrac{1}{18}\right) \qquad f(x) = \frac{1}{18}\,e^{-x/18},\ x \ge 0 \qquad F(x) = P(X \le x) = 1 - e^{-x/18}$$

$$E(X) = 18\ \text{h} \qquad V(X) = \frac{1}{\lambda^2} = 324\ \text{h}^2 \qquad \sigma = 18\ \text{h}$$

### b) Más de 24 horas sin falla

$$P(X > 24) = 1 - F(24) = e^{-24/18} = e^{-1{,}3333} = 0{,}2636$$

### c) Que ocurra una falla durante las primeras 10 horas

"Que ocurra una falla en las primeras 10 h" = el tiempo hasta la falla es de **a lo sumo 10 h**. Equivale a que haya **al menos una** falla en esas 10 h, no exactamente una:

$$P(X \le 10) = F(10) = 1 - e^{-10/18} = 1 - 0{,}5738 = 0{,}4262$$

> **Otra forma (Poisson).** $X_{10}$ = número de fallas en 10 h, $X_{10} \sim P(\lambda t = 10/18 = 0{,}5556)$. Entonces $P(X_{10} \ge 1) = 1 - P(X_{10} = 0) = 1 - e^{-0{,}5556} = 0{,}4262$, lo mismo. **No** es $P(X_{10} = 1) = 0{,}3189$: eso deja afuera los casos con 2 o más fallas.

![Áreas de b) y c) bajo la densidad exponencial](../../../figs/final-2026-09-29-exponencial.png)

### d) Afirmación del técnico

**No estoy de acuerdo.** La exponencial tiene la propiedad de **falta de memoria**: el tiempo que ya pasó sin fallas no cambia la probabilidad de lo que falta.

$$P(X \le 18 \mid X > 12) = \frac{P(12 < X \le 18)}{P(X > 12)} = \frac{e^{-12/18} - e^{-18/18}}{e^{-12/18}} = 1 - e^{-6/18} = P(X \le 6)$$

$$P(X \le 6) = 1 - e^{-1/3} = 1 - 0{,}7165 = 0{,}2835$$

La probabilidad de que falle en las próximas 6 horas es **0,2835**, haya pasado tiempo o no. **No es menor**: es **igual**. En general $P(X > s + t \mid X > s) = P(X > t)$: el módulo "no envejece".

<div style="break-before: page"></div>

## Ejercicio 3: peso y fallas de los componentes de un módulo

$X_i$ = peso (g) del componente $i$ de un módulo, $X_i \sim N(12{,}5;\ 0{,}8)$, $i = 1, \dots, 40$. Se suponen **independientes**.

### a) Peso total mayor a 505 g

$S = X_1 + \dots + X_{40}$. Como cada $X_i$ es normal y son independientes, la suma es **exactamente** normal (no hace falta TCL):

$$E(S) = 40 \cdot 12{,}5 = 500 \qquad \sigma_S = 0{,}8\sqrt{40} = 5{,}0596 \qquad S \sim N(500;\ 5{,}0596)$$

$$P(S > 505) = P\!\left(Z > \frac{505 - 500}{5{,}0596}\right) = P(Z > 0{,}988) = 1 - 0{,}8385 = 0{,}1615$$

### b) Peso promedio entre 12,3 g y 12,7 g

$$\bar X = \frac{S}{40} \sim N\!\left(12{,}5;\ \frac{0{,}8}{\sqrt{40}}\right) = N(12{,}5;\ 0{,}1265)$$

$$P(12{,}3 < \bar X < 12{,}7) = P\!\left(\frac{12{,}3 - 12{,}5}{0{,}1265} < Z < \frac{12{,}7 - 12{,}5}{0{,}1265}\right) = P(-1{,}581 < Z < 1{,}581)$$

$$= 2\,\Phi(1{,}581) - 1 = 2 \cdot 0{,}9431 - 1 = 0{,}8862$$

> **Ojo:** en a) el desvío se **multiplica** por $\sqrt n$; en b) se **divide** por $\sqrt n$. Confundirlos es el error clásico de U4.

### c) Al menos dos componentes defectuosos

$Y$ = cantidad de componentes defectuosos en un módulo de 40 componentes.

$$Y \sim Bi(40;\ 0{,}03)$$

porque cada componente es defectuoso o no, con probabilidad constante 0,03, las fallas son independientes y $n = 40$ es fijo.

$$P(Y = 0) = 0{,}97^{40} = 0{,}2957$$
$$P(Y = 1) = \binom{40}{1}\,0{,}03 \cdot 0{,}97^{39} = 0{,}3658$$

$$P(Y \ge 2) = 1 - P(Y = 0) - P(Y = 1) = 1 - 0{,}2957 - 0{,}3658 = 0{,}3385$$

### d) Módulo aceptable (como máximo un defectuoso)

$$P(Y \le 1) = P(Y = 0) + P(Y = 1) = 0{,}2957 + 0{,}3658 = 0{,}6615$$

Es el complemento de c): $0{,}6615 = 1 - 0{,}3385$.

<div style="break-before: page"></div>

## Ejercicio 4: presión máxima de válvulas

> $n = 36$, $X$ normal, $IC_{\mu;\,98\%} = (72{,}4\ ;\ 75{,}6)$ MPa. Especificación: $\mu > 70$ MPa.

### a) Población, variable y parámetro

- **Población:** **todas** las válvulas para sistemas hidráulicos que fabrica la planta.
- **Variable:** $X$ = presión máxima (en MPa) que soporta una válvula. Cuantitativa continua, $X \sim N(\mu;\ \sigma)$.
- **Parámetro:** $\mu$ = presión máxima media de **todas** las válvulas que fabrica la planta.

### b) Estadístico y supuestos

**Estimador:** $\bar X$ = presión máxima media en una muestra aleatoria de 36 válvulas.

$$\bar X \sim N\!\left(\mu;\ \frac{\sigma}{\sqrt{36}}\right)$$

Como $\sigma$ es desconocido, se trabaja con:

$$T = \frac{\bar X - \mu}{S/\sqrt{36}} \sim t_{35}$$

**Supuestos:**
- muestra aleatoria (observaciones independientes);
- $X$ con distribución normal (lo indican los estudios previos);
- $\sigma$ desconocido, por eso $T$ con $n - 1 = 35$ grados de libertad.

### c) Promedio y desvío muestral a partir del IC

El IC es simétrico alrededor de $\bar x$:

$$\bar x = \frac{72{,}4 + 75{,}6}{2} = 74\ \text{MPa} \qquad \varepsilon = \frac{75{,}6 - 72{,}4}{2} = 1{,}6\ \text{MPa}$$

El error es $\varepsilon = t_{35;\,0,99}\,\dfrac{s}{\sqrt{36}}$. Con 98 % de confianza, $\alpha = 0{,}02$ y el percentil es $1 - \alpha/2 = 0{,}99$: $t_{35;\,0,99} = 2{,}4377$.

$$s = \frac{\varepsilon\,\sqrt{36}}{t_{35;\,0,99}} = \frac{1{,}6 \cdot 6}{2{,}4377} = 3{,}938\ \text{MPa}$$

> Si se usara $z_{0,99} = 2{,}3263$ daría $s = 4{,}127$. No corresponde: $\sigma$ es desconocido y el IC se construyó con $t$.

### d) Hipótesis

Lo que se quiere probar ("supera los 70 MPa") va en $H_a$:

$$H_0)\ \mu = 70 \qquad H_a)\ \mu > 70$$

### e) Conclusión con el intervalo

El IC bilateral del 98 % deja 1 % en cada cola. Su límite inferior es

$$\bar x - t_{35;\,0,99}\frac{s}{\sqrt n} = 72{,}4$$

que es **exactamente** la cota inferior del IC **unilateral** del 99 %: $(72{,}4\ ;\ +\infty)$. Ese intervalo unilateral se corresponde con la prueba de $H_a: \mu > 70$ con $\alpha = 0{,}01$.

**70 no pertenece** a $(72{,}4\ ;\ +\infty)$: todos los valores plausibles de $\mu$ son mayores que 70 → **se rechaza $H_0$** con $\alpha = 0{,}01$.

**Conclusión:** con un nivel de significación del 1 %, hay evidencia suficiente para afirmar que la presión máxima media de las válvulas supera los 70 MPa: se cumple la especificación técnica.

### f) Región de rechazo

**Paso 1. Hipótesis:** $H_0)\ \mu = 70$, $H_a)\ \mu > 70$.

**Paso 2. Estadístico de prueba** (sin datos de la muestra):

$$T = \frac{\bar X - 70}{S/\sqrt{36}} \ \overset{H_0}{\sim}\ t_{35}$$

**Paso 3. Nivel de significación** compatible con el IC: $\alpha = 0{,}01$.

**Paso 4. Región de rechazo:** $H_a$ es "$>$" → cola derecha, percentil $1 - \alpha = 0{,}99$:

$$RR = \{\, t > t_{35;\,0,99} = 2{,}4377 \,\}$$

<p style="text-align:center"><img src="../../../figs/final-2026-09-29-region-t35.png" alt="Región de rechazo con t35" style="width:78%"></p>

**Paso 5. Decisión y conclusión:**

$$t_{obs} = \frac{74 - 70}{3{,}938/6} = \frac{4}{0{,}6563} = 6{,}09 > 2{,}4377$$

$t_{obs}$ cae en la región de rechazo → **se rechaza $H_0$**. Con $\alpha = 0{,}01$ hay evidencia suficiente para afirmar que la presión máxima media de las válvulas supera los 70 MPa. Coincide con e).

### g) Amplitud del intervalo si aumenta $n$

La amplitud es $2\,t_{n-1;\,0,99}\,s/\sqrt n$. Si $n$ aumenta (con el resto constante), $\sqrt n$ crece y además $t_{n-1;\,0,99}$ disminuye (más grados de libertad). Las dos cosas achican el error: **la amplitud disminuye** y la estimación de $\mu$ es más precisa, con la misma confianza del 98 %.

<div style="break-before: page"></div>

## Ejercicio 5: proporción de sensores defectuosos

> Proporción histórica: 5 %. Después de la modificación: $n = 120$ sensores, 3 con falla.

### a) Población, parámetro y estadístico

- **Población:** **todos** los sensores fabricados **después** de implementar la modificación en el proceso.
- **Variable** (en cada sensor): $X = 1$ si el sensor presenta falla en el ensayo final, $0$ si no. $X \sim Be(\pi)$.
- **Parámetro:** $\pi$ = proporción de sensores defectuosos entre **todos** los fabricados después de la modificación.
- **Estadístico:** $Y$ = cantidad de sensores con falla en una muestra aleatoria de 120 (el estimador es $f_r = Y/120$).

**Distribución exacta:**

$$Y = X_1 + \dots + X_{120} \sim Bi(120;\ \pi)$$

porque cada sensor falla o no, con probabilidad constante $\pi$, los sensores son independientes y $n = 120$ es fijo.

Valor observado: $y_{obs} = 3$, $f_o = 3/120 = 0{,}025$.

### b) Hipótesis

Se quiere probar que la proporción **disminuyó**; eso va en $H_a$:

$$H_0)\ \pi = 0{,}05 \qquad H_a)\ \pi < 0{,}05$$

### c) Conclusión con el intervalo unilateral

$$IC_{\pi;\,95\%} = (0\ ;\ 0{,}049)$$

Es el intervalo unilateral con cota superior, el que corresponde a $H_a$ con "$<$", con $\alpha = 0{,}05$. **0,05 no pertenece** al intervalo: todos los valores plausibles de $\pi$ son menores que 0,05 → **se rechaza $H_0$**.

**Conclusión:** con un nivel de significación del 5 %, hay evidencia suficiente para afirmar que la proporción de sensores defectuosos disminuyó después de la modificación.

> **Ojo con este ítem (análisis propio, no de la cátedra).** El intervalo dado es el aproximado: $0{,}025 + 1{,}6449\sqrt{0{,}025 \cdot 0{,}975/120} = 0{,}0484 \approx 0{,}049$. Esa aproximación es floja acá, porque $n f_o = 3 < 5$. Con la binomial exacta, el valor-p es $P(Y \le 3) = 0{,}1444 > 0{,}05$ y **no** se rechazaría $H_0$. En el examen respondé lo que pide el ítem (concluir **con el intervalo**: se rechaza) y, si hay tiempo, agregá una línea marcando esta limitación.

### d) Distribución bajo $H_0$ y aproximación

**Bajo $H_0$:**

$$Y \overset{H_0}{\sim} Bi(120;\ 0{,}05)$$

Esa es la distribución **exacta**. La cátedra resuelve la prueba directamente con ella.

**Aproximación posible: normal.** $Y$ es suma de 120 variables Bernoulli independientes; por el TCL, con $n$ grande:

$$Y \ \dot\sim\ N\!\left(n\pi_0;\ \sqrt{n\pi_0(1-\pi_0)}\right) = N(6;\ 2{,}387)$$

o, lo que es lo mismo, con la frecuencia relativa:

$$Z = \frac{f_r - \pi_0}{\sqrt{\pi_0(1-\pi_0)/n}} \ \dot\sim\ N(0;1)$$

**Justificación:** $n = 120$ es grande y se cumple la regla usual $n\pi_0 = 6 \ge 5$ y $n(1-\pi_0) = 114 \ge 5$, aunque $n\pi_0 = 6$ está cerca del borde.

Con esa aproximación: $z_{obs} = \dfrac{0{,}025 - 0{,}05}{0{,}0199} = -1{,}257$, valor-p $= P(Z \le -1{,}257) = 0{,}1045 > 0{,}05$. Tampoco rechaza, igual que la binomial exacta.

> Otra aproximación válida, de conocimiento general: como $n$ es grande y $\pi_0$ chico, $Y \ \dot\sim\ Po(n\pi_0 = 6)$.

### e) No rechazar $H_0$ vs. afirmar que $H_0$ es verdadera

**No son lo mismo.** La prueba sólo controla $\alpha = P(\text{rechazar } H_0 \mid H_0 \text{ verdadera})$. Rechazar $H_0$ es una conclusión fuerte: hay evidencia a favor de $H_a$.

**No rechazar** significa que **la muestra no aporta evidencia suficiente** contra $H_0$. Eso no prueba $H_0$:

- el valor verdadero puede ser distinto de $\pi_0$ y la muestra no alcanzar para detectarlo, por ejemplo por un $n$ chico;
- en ese caso se comete un **error de tipo II**, cuya probabilidad $\beta$ no se fijó y puede ser grande.

Por eso la conclusión correcta es "no hay evidencia suficiente para afirmar $H_a$", nunca "se demostró que $\pi = 0{,}05$".

Este ejercicio lo muestra: con la binomial exacta no se rechaza $H_0$, pero $f_o = 0{,}025$ es la mitad del 5 % histórico. Puede que la proporción sí haya bajado y 120 sensores no alcancen para afirmarlo.

<div style="break-before: page"></div>

## Resumen de resultados

| Ítem | Resultado |
|---|---|
| 1 b) | $RIQ = 22$; límites $(63\ ;\ 151)$; **sin atípicos** (151 no supera el límite) |
| 1 c) | asimétrica a derecha: $\bar x > \tilde x$, bigote derecho más largo |
| 1 d) | $CV = 15{,}74\,\%$ |
| 1 e) | no: los datos no son simétricos ni acampanados |
| 2 a) | $X \sim Exp(\lambda = 1/18)$ |
| 2 b), c) | $0{,}2636$; $0{,}4262$ |
| 2 d) | falta de memoria: $P = 0{,}2835$, **igual**, no menor |
| 3 a), b) | $0{,}1615$; $0{,}8862$ |
| 3 c), d) | $0{,}3385$; $0{,}6615$ |
| 4 c) | $\bar x = 74$; $s = 3{,}938$ |
| 4 e), f) | $\alpha = 0{,}01$; $t_{obs} = 6{,}09 > 2{,}4377$ → se rechaza $H_0$ |
| 4 g) | aumenta $n$ → la amplitud disminuye |
| 5 c) | 0,05 ∉ $(0\ ;\ 0{,}049)$ → se rechaza $H_0$ (con la binomial exacta, valor-p 0,144) |
| 5 d) | $Y \sim Bi(120;\ 0{,}05)$ bajo $H_0$; aproximación normal $N(6;\ 2{,}387)$ |
