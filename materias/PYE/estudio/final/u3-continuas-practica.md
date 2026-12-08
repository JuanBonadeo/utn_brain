# PyE — U3 continuas: hoja mínima y ejercicios de final

**Lectura de la cátedra (~30 min):** `archivo/Material de Cursado/3 - Variables aleatorias y sus distribuciones/Material teórico V.A.C 2023.pdf`

| Págs. | Tema | Prioridad |
|---|---|---|
| 2–3 | Esperanza y varianza de una v.a. continua | hojear |
| 4–7 | **Normal**: parámetros, normal estándar, estandarización, ejemplo de uso | leer ★★★ |
| 7–8 | Problemas resueltos de normal (el 2 y el 4 despejan σ y un tiempo de garantía) | leer ★★★ |
| 8–10 | **Exponencial** y su **vinculación con Poisson** | leer ★★★ |
| 11 | **Uniforme**: probabilidad como área, $E$ y $V$ | leer ★★ |
| 11–12 | Triangular y Weibull | saltear |

## Hoja mínima

**Normal** $X \sim N(\mu, \sigma)$ — la cátedra usa el **desvío** como segundo parámetro, no la varianza.

- Estandarización: $Z = \dfrac{X - \mu}{\sigma} \sim N(0, 1)$, así que $P(X < x) = P\!\left(Z < \dfrac{x-\mu}{\sigma}\right)$.
- Simetría: $P(Z < -z) = P(Z > z) = 1 - P(Z < z)$.
- **Normal inversa** (despejar): si se conoce una probabilidad, se busca el $z$ con esa área a izquierda y se despeja de $x = \mu + z\,\sigma$. Sirve para sacar $\sigma$, $\mu$ o un percentil (por ejemplo, un tiempo de garantía).
- $z$ que más aparecen: $P(Z < 1{,}645) = 0{,}95$; $P(Z < 1{,}96) = 0{,}975$; $P(Z < 1{,}2816) = 0{,}90$; $P(Z < 2{,}326) = 0{,}99$.

**Exponencial** $T \sim \text{Exp}(\lambda)$ — tiempo hasta (o entre) eventos.

- $P(T \le t) = 1 - e^{-\lambda t}$ $\qquad P(T > t) = e^{-\lambda t}$
- $E(T) = \dfrac{1}{\lambda} \qquad V(T) = \dfrac{1}{\lambda^2}$ (media y desvío son iguales).
- **Vínculo con Poisson** (V.A.C p. 9–10): con $X_t$: cantidad de eventos en $(0, t)$ y $T$: tiempo hasta el próximo evento, $X_t \sim P(\lambda t) \iff T \sim \text{Exp}(\lambda)$. **El mismo $\lambda$** en las dos, medido en la misma unidad de tiempo. $\lambda$ = eventos promedio por unidad de tiempo y $1/\lambda$ = tiempo promedio entre eventos.

**Uniforme** $X \sim U(a, b)$

- La densidad es constante: la probabilidad de un intervalo dentro de $(a, b)$ es su amplitud sobre $(b - a)$.
- $E(X) = \dfrac{a + b}{2} \qquad V(X) = \dfrac{(b-a)^2}{12}$

**En continuas** $P(X = x) = 0$, así que $P(X < x) = P(X \le x)$: no hay que cuidar el igual como en las discretas.

**En el examen:** definí la variable con palabras y su unidad, escribí su distribución con los parámetros y, cuando aparezca una cantidad de piezas o personas, preguntate si lo que se cuenta es otra variable.

<div style="page-break-before: always"></div>

## Ejercicio 1 (Final 09/03/2021, ejercicio 1)

El tiempo hasta que se produce la primera falla en una unidad de cierta marca de impresoras es una variable aleatoria distribuida normalmente con esperanza matemática 1500 horas y desvío estándar 250 horas.

**a)** Calcule el porcentaje de impresoras de esta marca que fallarán antes de las 1000 horas.

**b)** Calcule el tiempo de garantía para estas impresoras si el fabricante desea que sólo presente fallas el 5 % de las impresoras dentro del tiempo de garantía.

**c)** Se seleccionan al azar 20 impresoras. Calcule la probabilidad de que a lo sumo una impresora falle antes de las 1000 horas.

## Ejercicio 2 (Final 14/02/2023, ejercicio 1)

Una fábrica produce cierto tipo de piezas para las cuales su longitud es una característica crítica. Se conoce que la distribución de las longitudes se puede describir adecuadamente con una distribución normal de parámetro $\mu = 250$ mm.

**a)** Si se sabe que el 10 % de las piezas miden menos de 240 mm, ¿cuál es el valor del desvío estándar?

**b)** ¿Qué porcentaje de las piezas se alejan en más de 15 mm del valor 250?

**c)** Si se eligen 5 piezas al azar y se las instala una a continuación de la otra, ¿cuál es la probabilidad de que la longitud total supere los 1260 mm? *(Es de U4: queda para el miércoles.)*

## Ejercicio 3 (Final 01/12/2020, ejercicio 2)

En una aerolínea, el tiempo de atención a los pasajeros sin pasaje en el mostrador del aeropuerto sigue una distribución exponencial con un promedio de 5 minutos.

**a)** ¿Cuál es la probabilidad de que el tiempo de atención de los pasajeros sin pasaje sea menor que 3,5 minutos?

**b)** Calcule el promedio de pasajeros sin pasaje atendidos en un minuto. Identifique la variable y su distribución.

**c)** Se seleccionan al azar 10 pasajeros sin pasaje. Calcule la probabilidad de que al menos dos pasajeros sean atendidos en menos de 3,5 minutos.

## Ejercicio 4 (Final 14/02/2023, ejercicio 2)

En una gran empresa de transporte, han estudiado la ocurrencia de accidentes en los traslados. A partir de eso se llegó a que los mismos ocurren según un proceso de Poisson con un promedio de 1,5 por mes.

**a)** ¿Qué probabilidad hay de que pasen 10 días o más entre un accidente y el siguiente? (Considere el mes de 30 días.)

**b)** ¿Cuál es el tiempo promedio entre accidentes?

## Ejercicio 5 (Práctica extra de la cátedra, ejercicio 8)

La demanda diaria de un determinado artículo es una variable aleatoria $X$ con distribución uniforme en el intervalo $[0 ; 6]$, donde $X$ viene expresada en miles de unidades.

**a)** Determine la cantidad de unidades que hay que tener disponibles a la venta, diariamente, para poder satisfacer la demanda con probabilidad 0,95.

**b)** Si se producen 5000 unidades diarias y cada día sólo se pueden consumir las unidades producidas ese día, calcule la probabilidad de que durante 20 días, en ninguno de ellos haya una demanda superior a las unidades producidas en ese día.

**Ítem extra.** Calcule $E(X)$ y el desvío estándar de $X$.

## Si sobra tiempo (Final 24/02/2021, ejercicio 2)

El tiempo que lleva la reparación de un determinado tipo de máquina se puede describir adecuadamente con una ley normal con $\mu = 6$ hs.

**a)** Se sabe que el 5 % de las reparaciones lleva menos de 5 horas. Obtenga el valor de $\sigma$.

**b)** Calcule la probabilidad de que de las próximas 10 reparaciones, 2 tarden más de 7 hs.

**c)** Por otro lado, se estudió el tiempo que pasa hasta que se rompe una máquina y se obtuvo que la variable tiene una distribución exponencial con media igual a 20 hs. Calcule la probabilidad de que pasen menos de 10 hs hasta que se rompa una máquina.

**d)** En un momento se cuenta con dos máquinas: una está rota y se debe reparar, y la otra está en condiciones de funcionamiento. La rota se comienza a reparar y la sana se pone a funcionar. Calcule la probabilidad de que ambas estén en condiciones de funcionar luego de 7 hs. (Considere que si la sana se rompe, no se repara, y además que los tiempos de reparación y hasta que se rompe la máquina son independientes.)
