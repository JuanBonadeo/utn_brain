# PyE — Los 6 ejercicios tipo del final

Sale de los últimos 6 finales (2023–2026). Cada examen trae **4 o 5 problemas**, y casi siempre son estos seis tipos. La teoría viene adentro, como V/F o "Responda". Los ejemplos resueltos son de finales **anteriores a 2025**, porque los de 2025 y 2026 quedan para los simulacros.

| # | Tipo | Aparece en los últimos 6 |
|---|---|---|
| 1 | Descriptiva (U1): boxplot o histograma | 5/6 |
| 2 | Suma de variables: combinación lineal o TCL | 6/6 |
| 3 | Discreta: binomial o Poisson | 4/6 |
| 4 | Continua: normal (con inversa) o exponencial | 3/6, y además dentro de las sumas |
| 5 | Inferencia sobre la media: IC y PH | 5/6 |
| 6 | Inferencia sobre una proporción: PH | 5/6 |

**En todos:** definí población, variable (con unidad) y parámetro con palabras; nombrá la distribución **con sus parámetros**; arrastrá 4 decimales; cerrá cada ítem con una **conclusión en palabras**.

<div style="page-break-before: always"></div>

## 1. Descriptiva (U1)

**Cómo viene:** un histograma, una tabla agrupada o un boxplot con medidas resumen (mín, Q1, mediana, Q3, máx, $\bar x$, $s$). A veces compara dos conjuntos.

**Qué piden siempre:**

1. Unidad elemental, población, variable y su **clasificación** (cuantitativa discreta o continua, cualitativa). ¿Muestra o población? ¿Estadístico o parámetro?
2. En qué intervalo está la mediana, la moda o los cuartiles.
3. $\bar x$, $s$ y **CV** $= s/\bar x$ (sirve para comparar dispersión entre variables con distinta unidad).
4. **Simetría:**
   - $\bar x > \tilde x$ → asimetría a derecha; $\bar x < \tilde x$ → asimetría a izquierda.
   - En el boxplot: comparar $Q_3 - \tilde x$ con $\tilde x - Q_1$, y el largo de los bigotes.
5. **Atípicos:** RIQ $= Q_3 - Q_1$. Los límites son $Q_1 - 1{,}5\,\text{RIQ}$ y $Q_3 + 1{,}5\,\text{RIQ}$; es atípico lo que queda **estrictamente** afuera.
6. **Regla empírica** ($\mu \pm \sigma$: 68 %; $\pm 2\sigma$: 95 %; $\pm 3\sigma$: 99,7 %): sólo si la distribución es aproximadamente normal (simétrica, campana).

**Ejemplo resuelto (Final 24/02/2021, ej. 1).** Consumo eléctrico (kWh) de 149 empresas elegidas al azar, en clases de amplitud 60 desde 100 hasta 580. Frecuencias: 9, 11, 14, 17, 21, 30, 33, 14.

- **Variable:** consumo mensual de energía de una empresa, en kWh. Cuantitativa continua. Los datos son una **muestra**, así que $\bar x$ y $s$ son **estadísticos**.
- **Frecuencias acumuladas:** 9, 20, 34, 51, 72, 102, 135, 149.
  - Mediana: posición 74,5 → clase [400 ; 460).
  - $Q_1$: posición 37,25 → [280 ; 340).
  - $Q_3$: posición 111,75 → [460 ; 520).
  - Moda: la clase de mayor frecuencia, [460 ; 520).
- **Medidas** (con puntos medios, en la calculadora): $\bar x = 379{,}66$ kWh, $s = 120{,}82$ kWh, $CV = 120{,}82 / 379{,}66 = 31{,}8\,\%$.
- **Media y mediana:** $\bar x = 379{,}66 < \tilde x$ (≈ 405). La distribución es **asimétrica a izquierda**: los pocos consumos bajos tiran la media hacia abajo, y la mediana no se ve afectada por los extremos.

**Ojo:**

- Calculadora en modo SD: la frecuencia se carga con `SHIFT ,` (el `;`), no con el punto. Usá $x\sigma_{n-1}$ y controlá $n$ y $\Sigma x$.

## 2. Suma de variables (U4)

**Cómo viene:** "se fabrica una pieza atrás de otra", "peso total de una caja", "costo total de 40 máquinas", "$W = aX + bY$".

**Receta:**

1. Definí la variable de **una** unidad, $X_i$, y la suma $S = \sum_{i=1}^{n} X_i$ (o la combinación lineal).
2. Escribí el supuesto de **independencia**.
3. **Esperanza:** $E(S) = \sum E(X_i)$, o $n\mu$ si son todas iguales.
4. **Varianza:** se trabaja **con V**:
   - $V(S) = \sum V(X_i)$, o $n\sigma^2$;
   - $V(aX) = a^2 V(X)$;
   - $V(X + k) = V(X)$;
   - recién al final, $\sigma_S = \sqrt{V(S)}$. **Nunca se suman σ.**
5. **Distribución:**
   - si las $X_i$ son normales → **propiedad reproductiva**, $S$ es normal **exacta**;
   - si no son normales y $n$ es grande → **TCL**, $S$ es normal **aproximada**.
6. Estandarizá, calculá la probabilidad y concluí.

- **Uniforme** en $[a ; b]$: $E = (a+b)/2$ y $V = (b-a)^2/12$.
- **Promedio:** $\bar X \sim N(\mu ;\ \sigma/\sqrt n)$.

**Ejemplo resuelto (Final 28/11/2023, ej. 2).** 8 archivos pdf con peso $N(4 ; 1)$ Mb y 12 jpg con peso $U[8 ; 16]$ Mb. Se pide $P(\text{total} > 190)$.

- $S = \sum_{i=1}^{8} P_i + \sum_{j=1}^{12} J_j$, con todos los pesos independientes.
- $E(S) = 8 \cdot 4 + 12 \cdot 12 = 176$ Mb.
- $V(J) = 8^2/12 = 5{,}333$, así que $V(S) = 8 \cdot 1 + 12 \cdot 5{,}333 = 72$ Mb² y $\sigma_S = 8{,}4853$ Mb.
- Son 20 sumandos independientes y simétricos → **TCL**: $S \approx N(176 ;\ 8{,}4853)$.
- $P(S > 190) = P(Z > 1{,}65) = 0{,}0495$.
- **Conclusión:** la probabilidad de que el peso total supere los 190 Mb es 0,0495.

## 3. Discreta: binomial o Poisson (U3)

**Cómo reconocerla:**

- **Binomial** $Y \sim Bi(n ; \pi)$: $n$ pruebas **fijas**, éxito o fracaso, $\pi$ constante, pruebas **independientes**. Hay que **escribir esos supuestos**.
- **Poisson** $X_t \sim Po(\lambda t)$: cantidad de eventos en un intervalo de tiempo o espacio, con **tasa** $\lambda$. $\lambda$ **se escala** al intervalo pedido.
- Suma de Poisson independientes → Poisson con la suma de los $\lambda$.

**Receta:**

1. Definí la variable con palabras y con el $n$ (o el intervalo) concreto.
2. Escribí la distribución con sus parámetros y los supuestos.
3. Traducí la frase:
   - "a lo sumo $k$" → $\le k$;
   - "al menos $k$" → $1 - P(\le k-1)$, mostrando el complemento;
   - "menos de $k$" → $\le k - 1$.
4. Calculá y concluí.

- $E = n\pi$ y $V = n\pi(1-\pi)$ en la binomial; $E = V = \lambda t$ en Poisson.

**Ejemplo resuelto (Final 05/03/2024, ej. 2).** Accidentes por semana con Poisson de promedio 3.

- **A) Menos de 7 accidentes en 2 semanas.** $X_2$: cantidad de accidentes en 2 semanas, $X_2 \sim Po(\lambda t = 3 \cdot 2 = 6)$. $P(X_2 < 7) = P(X_2 \le 6) = 0{,}6063$.
- **B) Más de 4 en una semana.** $X_1 \sim Po(3)$. $P(X_1 > 4) = 1 - P(X_1 \le 4) = 1 - 0{,}8153 = 0{,}1847$.
- **Conclusión de B:** como $0{,}1847 > 0{,}10$, la empresa **implementa** el plan de seguridad.

<div style="page-break-before: always"></div>

## 4. Continua: normal (con inversa) o exponencial (U3)

**Normal** $X \sim N(\mu ;\ \sigma)$, con el **desvío** como segundo parámetro:

- **Directa:** $P(X < x) = P\!\left(Z < \dfrac{x - \mu}{\sigma}\right)$. Dibujá la cola antes de calcular.
- **Inversa:** te dan un porcentaje y piden $\mu$, $\sigma$ o un valor (garantía, percentil).
  1. Identificar la cola.
  2. Buscar el $z$ de esa área.
  3. Despejar de $x = \mu + z\sigma$.
  4. Redondear hacia el lado que **cumple** la condición.

**Exponencial** $T \sim Exp(\lambda)$, tiempo hasta o entre eventos:

- $P(T > t) = e^{-\lambda t}$ y $P(T \le t) = 1 - e^{-\lambda t}$.
- $E(T) = 1/\lambda$: **si te dan la media de 18 h, $\lambda = 1/18$ por hora**.
- **Vínculo con Poisson:** $X_t \sim Po(\lambda t) \iff T \sim Exp(\lambda)$, con el mismo $\lambda$ y la misma unidad.
- **Falta de memoria:** $P(T > s + t \mid T > s) = P(T > t)$. Lo que ya pasó no cambia la probabilidad de lo que viene.

**Ejemplo resuelto (Final 14/02/2023, ej. 1 y 2).**

- **1a) Desvío.** $X$: longitud de una pieza, en mm, $X \sim N(250 ;\ \sigma)$, y el 10 % mide menos de 240.
  - $P(X < 240) = 0{,}10$, así que $z_{0,10} = -1{,}2816$.
  - $\sigma = (240 - 250)/(-1{,}2816) = 7{,}8027$ mm.
- **1b) Se alejan más de 15 mm de 250.** Es **afuera** del intervalo: $P(X < 235) + P(X > 265) = 2\,P(Z > 1{,}9223) = 0{,}0546$.
- **2a) 10 días o más entre accidentes.** Hay 1,5 accidentes por mes de 30 días, así que $\lambda = 0{,}05$ por día y $T \sim Exp(0{,}05)$.
  - $P(T \ge 10) = e^{-0{,}05 \cdot 10} = 0{,}6065$.
  - Conclusión: la probabilidad de que pasen 10 días o más entre un accidente y el siguiente es 0,6065.

## 5. Inferencia sobre la media (U5)

**Cómo viene:** una muestra con $\bar x$ y $s$ (o los datos), y una sospecha o exigencia ("se pretende que la media sea superior a…", "¿se cumple…?").

**Receta (5 pasos):**

1. **Definiciones:** población, variable, parámetro $\mu$, estimador $\bar X$.
2. **Hipótesis:** $H_a$ es la **sospecha**; $H_0$ siempre lleva el **=**.
3. **Estadístico bajo $H_0$:**
   - $\sigma$ conocido → $Z = \dfrac{\bar X - \mu_0}{\sigma/\sqrt n} \sim N(0;1)$;
   - $\sigma$ desconocido → $T = \dfrac{\bar X - \mu_0}{S/\sqrt n} \sim t_{n-1}$, con el supuesto de población normal (o $n$ grande).
4. **$\alpha$ y región de rechazo**, con el gráfico.
   - Bilateral: $\pm\, t_{n-1;\,1-\alpha/2}$.
   - Unilateral: $t_{n-1;\,1-\alpha}$, del lado que indica $H_a$.
   - **Escribí la cuenta $1-\alpha/2$ antes de ir a la tabla.**
5. **Valor observado, decisión y conclusión** con el nivel.

- **Con intervalo:**
  - $\bar x \pm t\,s/\sqrt n$; se rechaza $H_0$ si $\mu_0$ queda **afuera**.
  - Para concluir, mirá el **extremo** del intervalo, no $\bar x$.
- **IC inverso:** $\bar x$ = centro y $\varepsilon$ = semiamplitud. $NC = 2P(Z<z) - 1$.
- **Tamaño de muestra:** $n = (z\sigma/\varepsilon)^2$, redondeado **hacia arriba**.

**Ejemplo resuelto (Final 14/02/2023, ej. 3).** Dureza de piezas; se pretende media superior a 3. Muestra de 40: $\bar x = 3{,}2005$, $s = 0{,}343$.

1. $\mu$: dureza media de todas las piezas del proceso. Estimador: $\bar X$.
2. $H_0)\ \mu = 3$ y $H_a)\ \mu > 3$ (unilateral derecha).
3. $\sigma$ desconocido: $T = \dfrac{\bar X - 3}{S/\sqrt{40}} \sim t_{39}$. Con $n = 40$ y un histograma sin asimetría fuerte, la t es aplicable.
4. $\alpha = 0{,}05$: $t_{39;\,0{,}95} = 1{,}6849$. Se rechaza $H_0$ si $t_{obs} > 1{,}6849$.
5. $t_{obs} = \dfrac{3{,}2005 - 3}{0{,}343/\sqrt{40}} = 3{,}697 > 1{,}6849$ → **se rechaza $H_0$**.

**Conclusión:** con un nivel de significación de 0,05, hay evidencia para afirmar que la dureza media del proceso es superior a 3 unidades. El proceso cumple con lo pretendido.

<div style="page-break-before: always"></div>

## 6. Inferencia sobre una proporción (U5)

**Cómo viene:** "el X % de … era …; después de una campaña o modificación, en una muestra de $n$ hubo $y$ casos. ¿Se redujo / aumentó?"

**Receta:**

1. **Definiciones:**
   - población;
   - variable de Bernoulli en la población ($X = 1$ si cumple, 0 si no);
   - parámetro $\pi$;
   - estadísticos: $Y$ (cantidad de éxitos en la muestra) y $f_r = Y/n$.
2. **Hipótesis:** $H_0)\ \pi = \pi_0$ y $H_a)$ la sospecha ($<$, $>$ o $\ne$).
3. **Estadístico bajo $H_0$:** $Y \sim Bi(n ;\ \pi_0)$, con $E(Y) = n\pi_0$.
4. **Valor crítico:** el percentil de la binomial (con la app).
   - Para $H_a)\ \pi < \pi_0$: el mayor $y_c$ con $P(Y \le y_c) \le \alpha$.
   - Para $H_a)\ \pi > \pi_0$: el menor $y_c$ con $P(Y \ge y_c) \le \alpha$.
   - El **$\alpha$ real** es esa probabilidad acumulada.
   - En la regla, **no es lo mismo $<$ que $\le$**.
5. **Comparar $y_{obs}$** con la región de rechazo y concluir.

- **Gráfico:** la distribución de $Y$ bajo $H_0$, con el valor crítico, la región de rechazo y $y_{obs}$ marcados.
- **Aproximación normal** (si no hay app): $Z = \dfrac{f_o - \pi_0}{\sqrt{\pi_0(1-\pi_0)/n}} \approx N(0;1)$.

**Ejemplo resuelto (Final 14/02/2023, ej. 4).** El 15 % de los llamados eran falsos; después de la campaña, 6 de 100 fueron falsos. ¿Se redujo?

1. $\pi$: proporción de llamados falsos después de la campaña. Estimador: $f_r = Y/100$, con $f_o = 0{,}06$.
2. $H_0)\ \pi = 0{,}15$ y $H_a)\ \pi < 0{,}15$.
3. $Y$: cantidad de llamados falsos de los 100, con $Y \sim Bi(100 ;\ 0{,}15)$ bajo $H_0$ y $E(Y) = 15$.
4. $\alpha = 0{,}05$: $y_c = 8$, porque $P(Y \le 8) = 0{,}0275 \le 0{,}05$. Se rechaza $H_0$ si $y_{obs} \le 8$; el $\alpha$ real es 0,0275.
5. $y_{obs} = 6 \le 8$ → **se rechaza $H_0$**. Con la aproximación: $z = -2{,}52 < -1{,}645$, la misma decisión.

**Conclusión:** con un nivel de significación de 0,05, hay evidencia para afirmar que la campaña redujo el porcentaje de llamados falsos.

## Teoría que más se repite

- **No rechazar $H_0$ ≠ $H_0$ es verdadera:** sólo significa que no hubo evidencia suficiente para rechazarla.
- **Errores:**
  - **Tipo I** (prob. máx. $\alpha$): rechazar $H_0$ cuando es cierta.
  - **Tipo II** ($\beta$): no rechazar $H_0$ cuando es falsa.
- **Nivel de confianza:** antes de la muestra, la probabilidad de que el intervalo aleatorio **cubra a μ** es $1-\alpha$. Después, hay **confianza**, no probabilidad.
- **Parámetro vs estadístico:**
  - parámetro: describe la población, es fijo y desconocido ($\mu$, $\sigma$, $\pi$);
  - estadístico: se calcula con la muestra y varía de muestra en muestra ($\bar x$, $s$, $f_o$).
- **TCL:**
  - $n$ variables **independientes**, con **cualquier distribución**;
  - con $n$ grande, la suma es **aproximadamente normal**, $N(\sum\mu_i ;\ \sqrt{\sum\sigma_i^2})$;
  - si los sumandos ya son normales, la suma es normal **exacta** (propiedad reproductiva).
- **Precisión del intervalo:** a mayor $n$, más preciso; a mayor nivel de confianza, menos preciso (más ancho).
