# Proporción: intervalo y prueba de hipótesis (timeouts de una API) resuelto

Ejercicio **inventado** con el estilo de los finales, para practicar inferencia sobre una proporción. Resolución modelo escrita como se entrega, con la notación de la cátedra (Material Teórico U5 2024, p. 16 y PH de proporción): $X \sim Be(\pi)$, $\hat\pi = f_r = Y/n$, $Y \sim Bi(n;\pi)$, $f_o$ = frecuencia relativa observada.

## Enunciado

> Una empresa de software monitorea las solicitudes que recibe su API de pagos. Una solicitud "da timeout" si tarda más de 2 segundos en responder. El equipo de infraestructura sostiene que la proporción de solicitudes que dan timeout es **mayor al 10 %**, y con eso quiere justificar la compra de un servidor nuevo. Se seleccionaron al azar **150** solicitudes y **21** de ellas dieron timeout.
>
> a) Defina la población, la unidad elemental, la variable y el parámetro de interés.
> b) Dé una estimación puntual de la proporción de solicitudes que dan timeout y un intervalo de confianza del 95 %. Interprete el intervalo.
> c) Con $\alpha = 0{,}05$, ¿los datos permiten afirmar lo que sostiene el equipo de infraestructura? Plantee los 5 pasos, informe el $\alpha$ real, grafique la región de rechazo y concluya en el contexto del problema.
> d) Calcule la cota correspondiente del intervalo de confianza unilateral del 95 % y verifique que la conclusión coincide con la de c).
> e) ¿Qué tamaño de muestra haría falta para estimar la proporción con un error de a lo sumo 0,03 y una confianza del 95 %?

## a) Población, variable y parámetro

- **Unidad elemental:** una solicitud a la API de pagos.
- **Población:** **todas** las solicitudes que recibe la API de pagos.
- **Variable:** se observa en **cada** solicitud si da timeout o no.
$$X = \begin{cases} 1 & \text{si la solicitud da timeout (éxito)} \\ 0 & \text{si no} \end{cases} \qquad X \sim Be(\pi)$$
- **Parámetro:** $\pi$ = proporción de **todas** las solicitudes a la API de pagos que dan timeout.

> **Ojo:** "la cantidad de solicitudes con timeout en la muestra" **no** es la variable de la población: es el **estadístico** $Y$. Si en la definición aparece $n$ o "en la muestra", se está definiendo el estadístico.

## b) Estimación puntual e intervalo de confianza del 95 %

**Estimador:** $\hat\pi = f_r = \dfrac{Y}{n}$, con $Y$ = cantidad de solicitudes con timeout en una muestra de $n = 150$.

$$Y = X_1 + X_2 + \dots + X_{150} \sim Bi(150;\ \pi)$$

ya que hay dos resultados posibles por solicitud, $\pi$ es constante, las solicitudes son independientes (muestra aleatoria) y $n = 150$ es fijo.

Como $n$ es grande, $f_r$ se aproxima por la normal:
$$f_r \ \dot\sim\ N\!\left(\pi;\ \sqrt{\frac{\pi(1-\pi)}{n}}\right) \qquad \text{control: } n f_o = 21 \ge 5,\ \ n(1-f_o) = 129 \ge 5$$

**Estimación puntual:**
$$f_o = \frac{21}{150} = 0{,}14$$

**Intervalo de confianza** (fórmula aproximada de la cátedra: se reemplaza $\pi$ por $f_o$ en el desvío):
$$IC_{\pi;\,95\%} = \left(f_o - z_{0,975}\sqrt{\frac{f_o(1-f_o)}{n}}\ ;\ f_o + z_{0,975}\sqrt{\frac{f_o(1-f_o)}{n}}\right)$$

$$\sqrt{\frac{0{,}14 \cdot 0{,}86}{150}} = \sqrt{0{,}00080267} = 0{,}02833 \qquad \varepsilon = 1{,}96 \cdot 0{,}02833 = 0{,}0555$$

$$IC_{\pi;\,95\%} = (0{,}14 - 0{,}0555\ ;\ 0{,}14 + 0{,}0555) = (0{,}0845\ ;\ 0{,}1955)$$

**Interpretación:** con una confianza del 95 %, la proporción de **todas** las solicitudes a la API que dan timeout está entre 8,45 % y 19,55 %. Antes de tomar la muestra, el intervalo aleatorio tenía probabilidad 0,95 de contener a $\pi$. Una vez calculado ya no hay probabilidad: o lo contiene o no, y lo que se tiene es una **confianza** del 95 %.

## c) Prueba de hipótesis

La cátedra hace la prueba de proporción **directo con la binomial**: "al asignarle a $\pi$ el valor $\pi_0$, se facilite el procedimiento trabajando directamente con la distribución binomial sin necesidad de definir ninguna fórmula aproximada" (Teórico U5 2024).

**Paso 1. Hipótesis.** Lo que se quiere probar ("mayor al 10 %") va en $H_a$:
$$H_0)\ \pi = 0{,}10 \qquad H_a)\ \pi > 0{,}10$$

**Paso 2. Estadístico de prueba y su distribución bajo $H_0$:**
$$Y = \text{cantidad de solicitudes con timeout en una muestra de 150} \qquad Y \overset{H_0}{\sim} Bi(150;\ 0{,}10)$$

**Paso 3. Nivel de significación:** $\alpha = 0{,}05$.

**Paso 4. Región de rechazo:** se rechaza $H_0$ si $Y \ge 22$, con $\alpha$ real $= P(Y \ge 22) = 0{,}0440$. Cómo se arma, en el recuadro de abajo.

**Paso 5. Valor observado y decisión:**
$$y_{obs} = 21 < 22 \ \Rightarrow\ y_{obs} \text{ no pertenece a la región de rechazo} \ \Rightarrow\ \text{no se rechaza } H_0$$

**Conclusión:** con un nivel de significación de 0,05, los datos **no permiten afirmar** que la proporción de solicitudes a la API que dan timeout sea mayor al 10 %. La muestra no alcanza para justificar la compra del servidor.

### Cómo se arma la región de rechazo, paso a paso

**1. ¿De qué lado va?** Lo decide $H_a$. Con $H_a)\ \pi > 0{,}10$, si fuera cierta se esperarían **muchos** timeouts en la muestra, más que los $n\pi_0 = 150 \cdot 0{,}10 = 15$ esperables bajo $H_0$. Entonces los valores de $Y$ que hablan en contra de $H_0$ son los **grandes**, y la región va a la **derecha**:
$$RR = \{\,Y \ge y_c\,\}$$

| $H_a$ | Valores de $Y$ que la apoyan | Región de rechazo |
|---|---|---|
| $\pi > \pi_0$ | grandes | $Y \ge y_c$ (derecha) |
| $\pi < \pi_0$ | chicos | $Y \le y_c$ (izquierda) |
| $\pi \ne \pi_0$ | muy grandes o muy chicos | $Y \le y_1$ o $Y \ge y_2$, con $\alpha/2$ en cada cola |

**2. ¿Qué condición tiene que cumplir $y_c$?** La región de rechazo es el conjunto de valores que, **siendo $H_0$ cierta**, tienen probabilidad **a lo sumo** $\alpha$. Esa probabilidad es la de cometer error de tipo I (rechazar $H_0$ cuando es cierta). Por eso se calcula con $\pi_0 = 0{,}10$:
$$P(Y \ge y_c \mid \pi = 0{,}10) \le 0{,}05$$
y de todos los $y_c$ que la cumplen se toma el **menor**, para que la región sea lo más grande posible sin pasarse de $\alpha$.

**3. ¿Por qué no da exactamente 0,05?** Porque $Y$ es **discreta**: sólo toma valores enteros, así que la probabilidad de la cola "salta" de un entero al siguiente y en general no hay ningún $y_c$ que dé justo 0,05. Se prueban los enteros de la cola:

| $y$ | $P(Y \ge y)$ bajo $H_0$ | ¿$\le 0{,}05$? |
|---|---|---|
| 20 | 0,1130 | no |
| 21 | 0,0721 | no: con $Y \ge 21$ el error de tipo I sería 7,2 %, más que el permitido |
| **22** | **0,0440** | **sí: es el primero que cumple** |
| 23 | 0,0256 | sí, pero achica la región sin necesidad |

$$y_c = 22 \qquad RR = \{Y \ge 22\} \qquad \alpha_{real} = P(Y \ge 22) = 0{,}0440$$

El $\alpha$ real es la probabilidad **verdadera** de rechazar $H_0$ siendo cierta con esa región. Siempre queda $\le \alpha$, y la cátedra pide informarlo.

**4. Cómo sacarlo con la app** (Probability Distributions → Binomial, $n = 150$, $p = 0{,}1$):

- **Opción directa:** calcular $P(X \ge x)$ con $x = 21, 22, \dots$ hasta que dé $\le 0{,}05$. Es la tabla de arriba.
- **Con el percentil:** "Value x from $P(X \le x)$" con $0{,}95$ devuelve **21**, porque $P(Y \le 21) = 0{,}9560$ es el primero que llega a 0,95. **Pero la región no empieza en 21:**
$$P(Y \ge 22) = 1 - P(Y \le 21) = 1 - 0{,}9560 = 0{,}0440$$
En la cola derecha, $y_c$ = percentil + 1. Confirmalo siempre calculando $P(Y \ge y_c)$: si tomás 21, el $\alpha$ real es 0,0721 y te pasaste.
- **Cola izquierda** ($H_a$ con $<$): se busca el **mayor** $y_c$ con $P(Y \le y_c) \le \alpha$, y se calcula directo con $P(X \le x)$.

**5. El gráfico.** Como $Y$ es discreta se dibujan **barras** (la función de probabilidad), no una curva. Se pintan las barras de la región de rechazo, se marca $y_c$ y se ubica $y_{obs}$:

![Distribución de Y bajo H0 con la región de rechazo Y ≥ 22 y el valor observado 21](../../../figs/proporcion-timeouts-ph-binomial.png)

**6. Control de coherencia** (ítem 6 del checklist): $H_a$ con $>$ → región a la derecha → $y_c$ por encima de $n\pi_0 = 15$ → $y_{obs} = 21 < 22$, cae del lado de no rechazo → la conclusión **no** afirma $H_a$. Una prueba con $H_a$ de $>$ sólo puede concluir "es mayor" o "no hay evidencia de que sea mayor", nunca "es menor".

> **Trampas de este ítem:**
> - Pensar "$f_o = 14\,\% > 10\,\%$, entonces se cumple". Si $\pi$ fuera 0,10, saldrían 21 o más timeouts el 7,2 % de las veces (p-valor $= P(Y \ge 21) = 0{,}0721 > 0{,}05$): la diferencia puede ser azar.
> - **No rechazar $H_0$ no prueba que $\pi = 0{,}10$**: sólo dice que la evidencia no alcanza.
> - Usar $Z = \dfrac{f_r - \pi_0}{\sqrt{\pi_0(1-\pi_0)/n}}$ como método. Da $z_{obs} = 0{,}04/0{,}02449 = 1{,}633 < 1{,}6449$, la misma decisión pero por un pelo (p-valor aproximado 0,051 contra 0,072 exacto). Cerca del borde puede discrepar con la binomial, y la cátedra resuelve con la binomial. Sirve sólo como control.

## d) Intervalo unilateral del 95 %

$H_a$ tiene $>$, así que interesa la **cota inferior**. Va con $z_{0,95}$, no con $z_{0,975}$, porque todo el $\alpha$ queda de un lado:
$$\text{cota inf} = f_o - z_{0,95}\sqrt{\frac{f_o(1-f_o)}{n}} = 0{,}14 - 1{,}6449 \cdot 0{,}02833 = 0{,}14 - 0{,}0466 = 0{,}0934$$

$$IC_{\pi;\,95\%} = (0{,}0934\ ;\ 1)$$

El intervalo **incluye valores menores o iguales a 0,10** (por ejemplo 0,0934), así que no permite afirmar que $\pi > 0{,}10$. Coincide con la decisión de c): no se rechaza $H_0$.

## e) Tamaño de muestra

$$n = \frac{z_{0,975}^2\ \pi(1-\pi)}{\varepsilon^2}$$

$\pi$ es desconocido. Se usa la estimación de esta muestra como **muestra piloto**:
$$n = \frac{1{,}96^2 \cdot 0{,}14 \cdot 0{,}86}{0{,}03^2} = \frac{3{,}8416 \cdot 0{,}1204}{0{,}0009} = 513{,}9 \ \Rightarrow\ n = 514$$

Sin estimación previa, lo conservador es $\pi = 0{,}5$, que hace máximo a $\pi(1-\pi)$:
$$n = \frac{3{,}8416 \cdot 0{,}25}{0{,}0009} = 1067{,}1 \ \Rightarrow\ n = 1068$$

Se redondea **siempre hacia arriba**: con 513 el error quedaría apenas por encima de 0,03.

## Resumen

| Ítem | Clave |
|---|---|
| Variable | $X \sim Be(\pi)$, definida en **cada** solicitud, no en la muestra |
| Estimador | $\hat\pi = f_r = Y/n$, con $Y \sim Bi(n;\pi)$; estimación $f_o$ |
| IC | fórmula aproximada con $f_o$ y $z_{0,975}$ |
| PH | $Y \sim Bi(n;\pi_0)$ bajo $H_0$; región del lado de $H_a$; menor $y_c$ con $P(Y \ge y_c) \le \alpha$; informar el $\alpha$ real |
| App, cola derecha | $y_c$ = percentil + 1; verificar $P(Y \ge y_c) \le \alpha$ |
| IC unilateral | $H_a$ con $>$ → cota inferior con $z_{0,95}$; con $<$ → cota superior |
| Tamaño de muestra | redondear hacia arriba; sin dato previo, $\pi = 0{,}5$ |
