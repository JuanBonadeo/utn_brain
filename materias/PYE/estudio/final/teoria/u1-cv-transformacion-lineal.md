# U1 — CV y transformación lineal (preguntas 1.3 y 1.4 del banco)

## Qué significa cada signo

| Signo | Se lee | Qué es |
|---|---|---|
| $x_i$ | "x sub i" | cada dato original |
| $y_i = a\,x_i + b$ | | cada dato nuevo: el viejo multiplicado por $a$ y sumado $b$ |
| $\bar x$ | "x barra" | media de los datos originales |
| $\bar y$ | "y barra" | media de los datos nuevos |
| $\tilde x$, $\tilde y$ | "x tilde" | mediana de los originales y de los nuevos |
| $\hat x$, $\hat y$ | "x sombrero" | moda de los originales y de los nuevos |
| $s_x$, $s_y$ | | desvío estándar de los originales y de los nuevos |
| $s_x^2$, $s_y^2$ | | varianza (el desvío al cuadrado) |
| $\lvert a \rvert$ | "valor absoluto de a" | $a$ sin signo: $\lvert -2 \rvert = 2$ |

**Medidas de posición** (dónde están los datos): media $\bar x$, mediana $\tilde x$, moda $\hat x$, cuartiles $q_1$, $q_3$.
**Medidas de dispersión** (cuán separados están): desvío $s$, varianza $s^2$, rango, RIQ.

## 1.4 — Transformación lineal $y_i = a\,x_i + b$

$$\bar y = a\,\bar x + b \qquad \tilde y = a\,\tilde x + b \qquad \hat y = a\,\hat x + b \qquad s_y = \lvert a \rvert\, s_x \qquad s_y^2 = a^2\, s_x^2$$

- **Posición:** se transforma igual que los datos (por $a$ y $+b$).
- **Dispersión:** sólo la afecta el $a$. El $+b$ corre todos los datos juntos y no los separa.

**Ejemplo.** Datos $1, 2, 3, 4, 5$: $\bar x = 3$, $s_x = 1{,}58$. Con $y = 2x + 10$ quedan $12, 14, 16, 18, 20$:
$$\bar y = 2\cdot 3 + 10 = 16 \qquad s_y = 2\cdot 1{,}58 = 3{,}16$$

## 1.3 — Por qué el CV no cambia con la escala

$$CV = \frac{s}{\bar x}\cdot 100\%$$

Cambiar la escala es multiplicar todos los datos por $a > 0$ ($b = 0$). Media y desvío se multiplican por $a$, y $a$ se cancela:
$$CV_y = \frac{s_y}{\bar y} = \frac{a\, s_x}{a\,\bar x} = \frac{s_x}{\bar x} = CV_x$$

**Ejemplo.** $\bar x = 200$, $s_x = 100$ → $CV = 50\%$. Dividiendo todo por 1000: $\bar y = 0{,}2$, $s_y = 0{,}1$ → $CV = 50\%$.

> **Ojo:** si se **suma** una constante ($b \ne 0$), $s$ no cambia pero $\bar x$ sí → el CV **cambia**.
