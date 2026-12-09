# PyE — U4: hoja mínima y ejercicios de final

**Lectura de la cátedra:** `archivo/Material de Cursado/4 - Distribuciones de probabilidad conjunta/Material Teórico - 2023.pdf`, págs. 6–12 (§4.5 a §4.7.3).

## Hoja mínima

**Combinación lineal** $C = c_1X_1 + c_2X_2 + \dots + c_nX_n$ (teórico §4.6)

- $E(C) = c_1E(X_1) + \dots + c_nE(X_n)$. Vale siempre.
- Si las $X_i$ son **independientes**: $V(C) = c_1^2V(X_1) + \dots + c_n^2V(X_n)$.
- Caso particular: $V(X_1 - X_2) = V(X_1) + V(X_2)$. **La varianza siempre se suma**, aunque la variable reste.
- Se suman **varianzas**, nunca desvíos.
- Una constante corre la media pero no cambia la varianza: $E(X + k) = E(X) + k$ y $V(X + k) = V(X)$.
- Suma de $n$ variables con la misma media $\mu$ y la misma varianza $\sigma^2$: $E(S) = n\mu$ y $V(S) = n\sigma^2$, así que $\sigma_S = \sigma\sqrt n$.
- **Ojo:** $X_1 + \dots + X_n$ (n piezas distintas) **no** es lo mismo que $nX$ (una pieza multiplicada por $n$). La primera tiene $V = n\sigma^2$ y la segunda $V = n^2\sigma^2$.

**¿Qué distribución tiene $C$?** (teórico §4.7)

- **Propiedad reproductiva de la normal (§4.7.2):** si las $X_i$ son normales e independientes, $C$ es **normal exacta**, $C \sim N(\mu_C;\ \sigma_C)$.
- **Teorema central del límite (§4.7.1):** si se suman $n$ variables independientes con **cualquier** distribución (o desconocida), con $n$ suficientemente grande, la suma es **aproximadamente** normal. Cuanto más asimétricas son las sumadas, más grande tiene que ser $n$ (uniforme: con 6 ya alcanza; asimétricas: 20, 30 o más).
- **Otras reproductivas (§4.7.3):** suma de Poisson independientes → Poisson con $\lambda$ igual a la suma de los $\lambda$; suma de binomiales independientes con el mismo $\pi$ → binomial con $n$ igual a la suma de los $n$.

**En el examen**, en cada ejercicio:

1. Definí con palabras la variable de **una** unidad (una pieza, un día, una máquina) y después la **suma o combinación** que pide el problema, con $\Sigma$ y el rango de $i$.
2. Escribí el supuesto de **independencia** y de dónde sale.
3. Calculá $E$ y $V$ de la combinación mostrando la propiedad.
4. Nombrá **qué propiedad** te da la distribución (reproductiva o TCL) y si el resultado es **exacto o aproximado**.
5. Cerrá con la conclusión en palabras.

<div style="page-break-before: always"></div>

## Pendientes de ayer

### Ejercicio 1 (Final 14/02/2023, ejercicio 1c)

Una fábrica produce cierto tipo de piezas para las cuales su longitud es una característica crítica. Se conoce que la distribución de las longitudes se puede describir adecuadamente con una distribución normal de parámetro $\mu = 250$ mm. Se sabe que el 10 % de las piezas miden menos de 240 mm (de ahí salió $\sigma = 7{,}8027$ mm en el ítem a).

**c)** Si se eligen 5 piezas al azar y se las instala una a continuación de la otra, ¿cuál es la probabilidad de que la longitud total supere los 1260 mm?

### Ejercicio 2 (Final 24/08/2021, ejercicio 2a)

La demanda diaria de computadoras en una empresa varía aleatoriamente con la siguiente distribución de probabilidad:

| Demanda diaria | 0 | 1 | 2 |
|---|---|---|---|
| Probabilidad | 0,2 | 0,5 | 0,3 |

**a)** Si se tienen en existencia 40 computadoras, ¿cuál es la probabilidad de que las mismas resulten insuficientes para satisfacer la demanda de los próximos 30 días?

### Ejercicio 3 (Final 09/03/2021, ejercicio 2)

Existen dos puertas de ingreso, A y B, para entrar a una tienda. Sean $X_A$ y $X_B$ el número de personas que ingresan a la tienda a través de las puertas A y B respectivamente (entre las 8 y las 10 horas). $X_A$ se distribuye según una ley de Poisson a razón de 3 personas por minuto y $X_B$ se distribuye según una ley de Poisson a razón de 2 personas en 30 segundos.

**a)** ¿Cuál es la distribución del número de personas que ingresan a la tienda en 1 minuto? (Considere el período entre las 8 y las 10 hs.)

**b)** ¿Cuál es la probabilidad de que en un período de 5 minutos (entre las 8 y las 10 hs) ingresen por lo menos 40 personas?

**c)** Enuncie detalladamente la propiedad o teorema utilizado en la resolución del 2a).

## Ejercicios de final

### Ejercicio 4 (Final 24/08/2021, ejercicio 3)

Una obra se realiza en dos etapas, A y B. El tiempo que se emplea para realizar la etapa A es una variable aleatoria $T_A$ distribuida normalmente con esperanza matemática 30 días y desvío estándar 3 días; en cambio, el tiempo para la etapa B es una variable aleatoria $T_B$ distribuida normalmente con esperanza matemática 20 días y desvío estándar 2 días. La etapa B se inicia 5 días después de haber finalizado la etapa A.

Calcule la probabilidad de que se necesiten más de 70 días para la finalización de la obra.

### Ejercicio 5 (Final 01/12/2020, ejercicio 3)

La inspección de un tipo de piezas es destructiva. La longitud (en mm) de las piezas es una variable aleatoria distribuida normalmente con esperanza matemática 12 mm y desvío estándar 0,2 mm. El costo (en pesos) de las piezas es una variable aleatoria: $Y$ = 100 veces su longitud (en mm).

**a)** Exprese $Y$ en función de $X$, su distribución de probabilidad y parámetros respectivos.

**b)** Si se inspeccionan 10 piezas por día, ¿en qué proporción de días el costo diario por inspección superará \$ 12.100?

**Teórico de ese final:** explique detalladamente la propiedad o teorema utilizado en la resolución del ejercicio 3b).

### Ejercicio 6 (Final 05/03/2024, ejercicio 3)

Se aplican dos cargas a una viga voladiza. El momento de flexión en O (origen) debido a las cargas es una variable aleatoria $W = aX + bY$.

**a)** Calcule $E(W)$ y $V(W)$ cuando $X$ e $Y$ son variables aleatorias independientes, sabiendo que $E(X) = 4$ klbs, $E(Y) = 2$ klbs, $\sigma(X) = 0{,}5$, $\sigma(Y) = 1$, $a = 5$ y $b = 10$.

**b)** Calcule la probabilidad de que el momento de flexión supere los 75 klbs, bajo el supuesto de que las variables $X$ e $Y$ están normalmente distribuidas.

### Ejercicio 7 (Final 15/12/2020, ejercicio 3)

El tiempo de fabricación, en hs, de una pieza metálica es una variable aleatoria con distribución uniforme en el intervalo $[1{,}5 ;\ 2{,}5]$.

Suponiendo que se fabrica una pieza atrás de otra, de a una pieza por vez, ¿cuál es la probabilidad de que en un período de 24 hs alcance para fabricar 11 piezas? Justifique todos los pasos.

### Ejercicio 8 (Final 18/05/2021, ejercicio 3)

El tiempo de fabricación, en hs, de una pieza metálica es una variable aleatoria con promedio 3 y desvío 1.

Suponiendo que se fabrica una pieza atrás de otra, de a una pieza por vez, ¿cuál es la probabilidad de que en un período de 110 hs alcance para fabricar 35 piezas? Justifique todos los pasos.

### Ejercicio 9 (Final 09/03/2021, ejercicio 3)

El costo, en pesos, para reparar cierto tipo de máquina es una variable $C$ con distribución uniforme en el intervalo $[1200 ;\ 1800]$. Para el arreglo de 40 de tales máquinas se asigna un presupuesto de \$ 58.000. Determine la probabilidad de que el presupuesto asignado resulte insuficiente.

> *La cifra del presupuesto está borrosa en el escaneo del final: se lee «S58000». Tomamos \$ 58.000.*

### Ejercicio 10 (Final 28/11/2023, ejercicio 2)

Los usuarios de una página web deben subir un conjunto de 20 archivos al realizar un trámite. Son 8 archivos tipo pdf y 12 archivos tipo jpg. El peso en Mb de un archivo pdf que se sube es una variable aleatoria normalmente distribuida, con media 4 Mb y desviación estándar igual a 1 Mb. En cambio, el de un archivo jpg que se sube es una variable aleatoria con distribución uniforme en $[8 ;\ 16]$. Se elige un usuario al azar que subió los 20 archivos. ¿Cuál es la probabilidad de que el peso total de los mismos sea superior a 190 Mb?

(Ayuda: en la distribución uniforme, $V(X) = \dfrac{(b-a)^2}{12}$.)

<div style="page-break-before: always"></div>

## Pendientes de U3

### Ejercicio 11 (Final 18/05/2021, ejercicio 2)

El tiempo que lleva la reparación de un determinado tipo de máquina se puede describir adecuadamente con una ley normal con $\sigma = 0{,}5$ hs.

**a)** Se sabe que el 5 % de las reparaciones lleva más de 8 horas. Obtenga el valor de $\mu$.

**b)** Por otro lado, se conoce que la cantidad de roturas por mes de este tipo de máquinas tiene una distribución de Poisson con promedio 2.

- **b1)** Calcule la probabilidad de que no se rompa ninguna máquina en una semana (1/4 de mes).
- **b2)** Indique la distribución de la variable "tiempo entre una rotura de máquina y la siguiente" y vuelva a obtener la misma probabilidad que en b1) a partir de esta variable.

**c)** Si se eligen 10 semanas al azar, ¿cuál es la probabilidad de que en 3 de ellas no se rompa ninguna máquina?

### Ejercicio 12 (Final 24/02/2021, ejercicio 2)

El tiempo que lleva la reparación de un determinado tipo de máquina se puede describir adecuadamente con una ley normal con $\mu = 6$ hs.

**a)** Se sabe que el 5 % de las reparaciones lleva menos de 5 horas. Obtenga el valor de $\sigma$.

**b)** Calcule la probabilidad de que, de las próximas 10 reparaciones, 2 tarden más de 7 hs.

**c)** Por otro lado, se estudió el tiempo que pasa hasta que se rompe una máquina y se obtuvo que la variable tiene una distribución exponencial con media igual a 20 hs. Calcule la probabilidad de que pasen menos de 10 hs hasta que se rompa una máquina.

**d)** En un momento se cuenta con dos máquinas: una está rota y se debe reparar, y la otra está en condiciones de funcionamiento. La rota se comienza a reparar y la sana se pone a funcionar. Calcule la probabilidad de que ambas estén en condiciones de funcionar luego de 7 hs. (Considere que si la sana se rompe no se repara, y además que los tiempos de reparación y hasta que se rompe la máquina son independientes.)

## Teoría de U4 que tomaron en estos finales

1. **(15/12/2020)** Se define $Y = X_1 - X_2$. Indique la o las respuestas correctas: a) $E(Y) = E(X_1) - E(X_2)$; b) $V(Y) = V(X_1) - V(X_2)$; c) $\sigma_Y = \sigma_{X_1} + \sigma_{X_2}$; d) $Y$ tiene la misma distribución que $X_1$ y $X_2$, independientemente de cuál distribución sea; e) no se puede aplicar el teorema central del límite en este caso.
2. **(01/12/2020)** V/F, justifique: si $a > 0$ entonces $V(X + a) > V(X)$.
3. **(24/08/2021)** Enuncie el teorema central del límite. Justifique si lo aplicó en la resolución de algún ejercicio.
4. **(05/03/2024)** Enuncie el teorema central del límite y explique su importancia en la teoría de los errores aleatorios de medición.
