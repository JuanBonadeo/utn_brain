# PyE — U5a: distribuciones muestrales e intervalos de confianza

**Lectura de la cátedra:** `archivo/Material de Cursado/5 - Distribuciones Muestrales e Inferencia Estadística/Material Teórico - 2024.pdf`, págs. 1–17 (§5.1 y §5.2). Pruebas de hipótesis (§5.3, págs. 18–25) queda para U5b.

## Hoja mínima

**Parámetro, estimador y estimación** (teórico p. 9)

| Parámetro (fijo, desconocido) | Estimador (variable, antes de la muestra) | Estimación puntual (número, con la muestra) |
|---|---|---|
| Media poblacional $\mu$ | $\hat\mu = \bar X$ | $\bar x$ |
| Variancia poblacional $\sigma^2$ | $\hat\sigma^2 = S^2$ | $s^2$ |
| Proporción poblacional $\pi$ | $\hat\pi = f_r$ | $f_o$ |

**Distribuciones muestrales** (págs. 5–8)

- **Media muestral:** $E(\bar X) = \mu$ y $V(\bar X) = \sigma^2/n$, así que $\bar X \sim N(\mu;\ \sigma/\sqrt n)$:
  - **exacta** si $X$ es normal (propiedad reproductiva), para cualquier $n$;
  - **aproximada** por el TCL si $n$ es suficientemente grande, con cualquier distribución.
- **Proporción muestral:** $Y$ (cantidad de éxitos en la muestra) $\sim Bi(n, \pi)$ y $f_r = Y/n$, con $E(f_r) = \pi$ y $D(f_r) = \sqrt{\pi(1-\pi)/n}$. En algunas situaciones se aproxima por la normal.
- **Variancia muestral:** si $X \sim N(\mu, \sigma)$, entonces $\dfrac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$.

**Intervalos de confianza** (págs. 10–18). $\varepsilon$ es la **cota del error de estimación** y es la semiamplitud del intervalo.

| Parámetro | Condición | Intervalo de confianza $(1-\alpha)$ |
|---|---|---|
| $\mu$ | $\sigma$ conocido | $\bar x \pm z_{1-\alpha/2}\,\dfrac{\sigma}{\sqrt n}$ |
| $\mu$ | $\sigma$ desconocido, población normal | $\bar x \pm t_{n-1;\,1-\alpha/2}\,\dfrac{s}{\sqrt n}$ |
| $\sigma^2$ | población normal | $\left(\dfrac{(n-1)s^2}{\chi^2_{n-1;\,1-\alpha/2}}\ ;\ \dfrac{(n-1)s^2}{\chi^2_{n-1;\,\alpha/2}}\right)$ |
| $\pi$ | aproximación normal | $f_o \pm z_{1-\alpha/2}\sqrt{\dfrac{f_o(1-f_o)}{n}}$ |

- Percentiles más usados: $z_{0,95} = 1{,}645$; $z_{0,975} = 1{,}96$; $z_{0,99} = 2{,}33$; $z_{0,995} = 2{,}575$.
- **Unilateral** (no está en el teórico, pero aparece en el final del 29/09/2026): si la pregunta es "¿es mayor/menor que…?", se usa un solo extremo, con todo $\alpha$ de un lado ($z_{1-\alpha}$ en lugar de $z_{1-\alpha/2}$).
- Para la proporción, la cátedra prefiere el intervalo **exacto con la binomial**, que da el software. La fórmula aproximada puede tener un nivel de confianza real menor que el planteado, sobre todo con $n$ chico.

**Nivel de confianza, error y tamaño de muestra** (p. 14)

- Con el nivel fijo, a mayor $n$ menor $\varepsilon$: más precisión.
- Con $n$ fijo, a menor nivel de confianza menor $\varepsilon$, pero baja la probabilidad de que el intervalo cubra al parámetro.
- De $\varepsilon = z\,\sigma/\sqrt n$ se despeja el tamaño de muestra: $n = \left(\dfrac{z\,\sigma}{\varepsilon}\right)^2$, **redondeado hacia arriba**.

**Interpretación** (págs. 11–14). Antes de la muestra, el intervalo aleatorio cubre a $\mu$ con probabilidad $1-\alpha$. Después de la muestra, el intervalo es numérico: cubre o no cubre, y ya no se habla de probabilidad sino de **confianza**.

**En el examen**, en cada ejercicio:

1. Definí **población**, **variable** y **parámetro** con palabras.
2. Elegí el estimador y escribí su **distribución** y los **supuestos** (normalidad, $\sigma$ conocido o no, $n$ grande).
3. Armá el intervalo mostrando el percentil, con sus grados de libertad si corresponde.
4. **Concluí en el contexto**: ¿el valor de referencia queda dentro o fuera del intervalo?

<div style="page-break-before: always"></div>

## Ejercicios de final

### Ejercicio 1 (Final 18/05/2021, ejercicio 4)

Una panadería produce cierto tipo de pan que comercializa en una importante cadena de supermercados. Una característica muy importante de estos panes es su peso (de cada unidad), ya que la cadena exige que el peso promedio no sea inferior a los 130 gramos.

En la panadería se hicieron modificaciones en el proceso de producción de los panes porque no se estaba cumpliendo con el peso promedio mínimo que requería la cadena de supermercados. Por otro lado, piensan que la variable de interés sigue una distribución normal con un desvío de 30 g (no cambió con las modificaciones en la producción). Se tomó una muestra de 100 panes para analizar si ahora sí se cumple el requerimiento y se obtuvo el siguiente intervalo de confianza para la media poblacional: $(128{,}12 ;\ 140{,}88)$.

**a)** Determine el valor de la estimación puntual y el nivel de confianza.

**b)** ¿Qué significa que el intervalo tenga ese nivel de confianza?

**c)** ¿Considera que se está cumpliendo con las exigencias de la cadena de supermercados? Justifique su respuesta.

**d)** Para el mismo nivel de confianza, ¿cuántas observaciones más deberán tomarse para que el error de estimación sea 3?

### Ejercicio 2 (Final 24/08/2021, ejercicio 4)

Las ventas mensuales de una pyme se distribuyen según una ley normal, con desviación estándar 108 (miles de pesos). En un estudio estadístico de las ventas realizadas en los últimos nueve meses, se ha encontrado el siguiente intervalo de confianza para la media mensual de las ventas: $(560 ;\ 720)$ miles de pesos.

El gerente de la pyme afirma que en promedio las ventas mensuales son superiores a \$ 660.000.

**a)** Determine el valor de la estimación puntual y el nivel de confianza.

**b)** ¿Son los datos muestrales suficientes para afirmar que las ventas son superiores a \$ 660.000? Justifique.

**c)** Si se quisiera disminuir el error de estimación en un 20 %, manteniendo el nivel de confianza, ¿cuál debería ser el tamaño de la muestra?

### Ejercicio 3 (Final 29/09/2026, ejercicio 4, ítems a, b, c y g)

En una planta de fabricación de piezas para sistemas hidráulicos se controla la presión máxima soportada por una válvula, medida en MPa. Estudios previos indican que esta variable puede modelarse mediante una distribución Normal. Se seleccionó una muestra aleatoria de 36 válvulas y se obtuvo un intervalo de confianza del 98 % para la presión media poblacional: $IC_{\mu;\,98\%} = (72{,}4 ;\ 75{,}6)$ MPa.

La especificación técnica establece que la presión media de las válvulas debe ser superior a 70 MPa.

**a)** Defina la población, la variable y el parámetro de interés.

**b)** Indique el estadístico utilizado para estimar el parámetro de interés y su distribución. Indique los supuestos necesarios.

**c)** A partir del intervalo de confianza dado, obtenga el promedio muestral y el desvío estándar muestral.

**g)** Explique qué ocurriría con la amplitud del intervalo si, manteniendo todo lo demás constante, se aumentara el tamaño muestral.

*(Los ítems d, e y f son de pruebas de hipótesis: quedan para U5b.)*

### Ejercicio 4 (Final 11/03/2025, ejercicio 2, ítems a y b)

Muchas personas debían escribir un resumen de su trabajo en aproximadamente 200 palabras. Podía ser más o menos que esa cantidad. Se tomaron las primeras 35 personas que presentaron el resumen como una muestra aleatoria simple y de la misma se obtuvo: $\bar x = 192$, $s = 21$.

**a)** Defina la población y variable.

**b)** Mediante un intervalo de confianza estime el valor del promedio de palabras de los resúmenes.

*(Los ítems c y d son de pruebas de hipótesis: quedan para U5b.)*

### Ejercicio 5 (Final 01/12/2020, ejercicio 4)

El Departamento de Quejas de una compañía reporta que el costo medio de procesar una queja es \$ 600. Una comparación en la industria reveló que esta cantidad es más alta que la de la mayor parte de las compañías, de modo que instituyeron medidas para reducir los costos. A fin de evaluar el efecto de estas medidas, el supervisor del departamento seleccionó una muestra aleatoria de 30 quejas procesadas el mes pasado. A continuación, se presenta la información de la muestra:

| | | | | |
|---|---|---|---|---|
| 450 | 490 | 620 | 400 | 430 |
| 780 | 640 | 480 | 540 | 510 |
| 580 | 590 | 560 | 570 | 380 |
| 610 | 480 | 530 | 670 | 630 |
| 560 | 630 | 690 | 580 | 510 |
| 760 | 610 | 630 | 650 | 710 |

**a)** Con un nivel de confianza del 99 %, ¿sería razonable llegar a la conclusión de que el costo medio de procesar una queja ahora es menor de \$ 600? Dé respuesta a la pregunta y justifíquela.

**b)** ¿Cuántas quejas deberían procesarse para reducir el error de estimación un 10 %? Justifique.

> *Con calculadora: $\bar x$ y $s$ salen del modo estadístico (SD). No hace falta sumar a mano los 30 valores.*

<div style="page-break-before: always"></div>

### Ejercicio 6 (Final 24/02/2021, ejercicios 1 y 3)

La siguiente tabla muestra la cantidad de energía eléctrica (en kWh) consumida durante un mes en 149 empresas de la provincia. Estas fueron elegidas al azar del total de empresas de la provincia.

| Intervalo de clase | Frecuencia absoluta |
|---|---|
| [100 ; 160) | 9 |
| [160 ; 220) | 11 |
| [220 ; 280) | 14 |
| [280 ; 340) | 17 |
| [340 ; 400) | 21 |
| [400 ; 460) | 30 |
| [460 ; 520) | 33 |
| [520 ; 580) | 14 |

*(Ejercicio 3.)* Con respecto al problema 1, se necesita realizar una estimación del promedio de consumo eléctrico de las empresas de la provincia.

**a)** Realice la estimación.

**b)** Una persona dice que la variancia del consumo es menor a 18000. ¿Se puede afirmar esto con un 95 % de confianza?

> *Para $\bar x$ y $s$ usá el punto medio de cada intervalo (es lo que pedía el ejercicio 1c de ese final).*

### Ejercicio 7 (Final 28/11/2023, ejercicio 3)

Una empresa va a implementar un nuevo servidor y quiere analizar el espacio que los usuarios ocupan en la nube. De información histórica de otros servidores se obtuvo que esta variable mencionada tiene una distribución aproximadamente normal con media 10 Gb y desvío 2 Gb. Se sospecha que en este nuevo servidor el espacio que ocupan los usuarios tendría una distribución con parámetros diferentes a lo que indica la información histórica y concretamente que el promedio sería menor. Para esto se prueba a escala piloto con 80 nuevos usuarios y se registra el espacio que ocupan.

**a)** Defina la población y variable y parámetros de interés.

**b)** Suponiendo que los 80 usuarios corresponden a una muestra aleatoria simple, ¿qué distribución tiene la variable media muestral?

**c)** En los 80 usuarios nuevos el espacio ocupado promedio es de 8,1 Gb y el desvío estándar es de 1,8 Gb. Realice inferencia respecto a lo que se sospecha sobre el promedio.

**d)** Se construyó un intervalo de confianza para la variancia del espacio ocupado en el nuevo servidor y se obtuvo $IC_{\sigma^2;\,95\%} = (2{,}4336 ;\ 4{,}5369)$. ¿Se puede concluir que la variancia en el nuevo servidor es menor a la anterior?

### Ejercicio 8 (Final 18/05/2021, ejercicio 1d)

En un estudio de tránsito se mide la velocidad a la que pasan los vehículos por cierto punto de una autopista. Interesa estimar la proporción de vehículos que superan el kilometraje permitido, el que se fijó en 110 km/h. Para un conjunto de 100 observaciones realizadas se obtuvo la siguiente distribución de frecuencias:

| km/h | Cantidad de vehículos |
|---|---|
| $92 < x \le 98$ | 12 |
| $98 < x \le 104$ | 18 |
| $104 < x \le 110$ | 42 |
| $110 < x \le 116$ | 15 |
| $116 < x \le 122$ | 13 |

**d)** Dé una estimación puntual y una por intervalo de la proporción de vehículos que superan los 110 km/h.

### Ejercicio 9 (Final 20/05/2025, ejercicio 3, ítems a y c)

Una empresa realiza el servicio de asistencia ante fallas en transformadores de media tensión en una ciudad. En ocasiones ocurren fallas que provocan interrupciones del servicio eléctrico en la zona que corresponde al transformador. Se quiere analizar la proporción de días en los que se interrumpe el servicio de algún transformador de la ciudad. Se piensa que esto ocurre en un porcentaje menor al 15 %. En una muestra de 80 días, se encontró que en 10 se interrumpió el servicio en algún transformador.

**a)** Defina población y parámetro de interés. ¿Qué característica se observa en cada unidad elemental, es decir, cuál es la variable que se define en la población?

**c)** Realice la estimación necesaria para analizar lo que se piensa (lo que se menciona en el enunciado).

## Teoría de U5a que tomaron en estos finales

1. **(18/05/2021)** Cuando se quiere estimar una variancia poblacional, ¿cuál es el estimador?, ¿qué distribución se utiliza?
2. **(01/12/2020)** V/F, justifique: cuando se estima la media de una población con distribución normal y desvío estándar conocido, a mayor nivel de confianza, para un tamaño de muestra fijo, el error de estimación es menor.
3. **(28/09/2021)** V/F, justifique. En la estimación de la media de una población normal con variancia conocida:
   - a) la amplitud del intervalo caracteriza la precisión de la estimación;
   - b) para un nivel de confianza fijado, a mayor tamaño de muestra mayor precisión de la estimación;
   - c) a mayor nivel de confianza, para un tamaño de muestra dado, mayor precisión de la estimación.
4. **(15/12/2020)** ¿Qué se podría hacer si se quiere realizar la estimación con un error de estimación menor y manteniendo el nivel de confianza? Justifique.
5. **(28/11/2023)**
   - a) Al estimar un promedio, si se pretende que la estimación no tenga un error mayor a una magnitud E, ¿de qué manera puede determinar el tamaño de muestra necesario?
   - b) En una población muy grande donde los elementos se dividen en buenos o defectuosos se toma una muestra de n elementos. ¿Qué distribución tiene el estadístico cantidad de elementos defectuosos en la muestra? ¿Y si la población fuese finita de N elementos?
   - c) ¿Por qué se dice que los parámetros son fijos y los estadísticos son variables?
