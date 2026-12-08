# PyE — U3 discretas en 40 minutos: Binomial y Poisson

**Plan:** 5 min de fórmulas (esta hoja) → ejercicio 1 (Poisson, ~15 min) → ejercicio 2 (Poisson + Binomial, ~20 min).
Para leer después, de la cátedra: `archivo/Material de Cursado/3 - Variables aleatorias y sus distribuciones/Material teórico V.A.D 2023.pdf`, pp. 5–9 (esperanza, varianza, Binomial) y 12–13 (Poisson).

## Fórmulas mínimas

**v.a. discreta dada por tabla.** $E(X) = \sum x_i\, p(x_i)$ $\quad V(X) = E(X^2) - E(X)^2$, con $E(X^2) = \sum x_i^2\, p(x_i)$.

**Binomial** $X \sim B(n, p)$, con $X$: "cantidad de éxitos en $n$ ensayos".

- **Supuestos** (los preguntan en teoría): $n$ ensayos **independientes**; cada uno tiene dos resultados (éxito / fracaso); la probabilidad de éxito $p$ es **la misma** en cada ensayo.
- $P(X = k) = \binom{n}{k}\, p^k (1-p)^{n-k}$, $\quad k = 0, 1, \dots, n$
- $E(X) = np \qquad V(X) = np(1-p)$

**Poisson** $X \sim P(\lambda)$, con $X$: "cantidad de eventos en un intervalo (de tiempo, longitud…)".

- $P(X = k) = \dfrac{e^{-\lambda} \lambda^k}{k!}$, $\quad k = 0, 1, 2, \dots$
- $E(X) = V(X) = \lambda$
- **Cambio de escala:** $\lambda$ es proporcional a la amplitud del intervalo. Si hay 18 por hora, en 10 minutos $\lambda = 18 \cdot \tfrac{10}{60} = 3$.
- **Suma:** si $X_1 \sim P(\lambda_1)$ y $X_2 \sim P(\lambda_2)$ son independientes, $X_1 + X_2 \sim P(\lambda_1 + \lambda_2)$.

**Traducción de frases** (se repite en todas):

| Frase | Se escribe | Se calcula como |
|---|---|---|
| menos de 7 | $P(X < 7) = P(X \le 6)$ | acumulada hasta 6 |
| más de 4 | $P(X > 4)$ | $1 - P(X \le 4)$ |
| al menos 3 | $P(X \ge 3)$ | $1 - P(X \le 2)$ |
| a lo sumo 2 | $P(X \le 2)$ | $P(0) + P(1) + P(2)$ |
| ninguno | $P(X = 0)$ | Poisson: $e^{-\lambda}$; Binomial: $(1-p)^n$ |

En el examen, **siempre**: definí la variable con palabras (qué cuenta y en qué intervalo o en cuántos ensayos), escribí su distribución con los parámetros y justificá por qué es esa.

<div style="page-break-before: always"></div>

## Ejercicio 1 — Poisson con cambio de escala (Final 05/03/2024, ejercicio 2)

En una empresa, el número de accidentes de trabajo por semana es una variable aleatoria con distribución de Poisson a razón (en promedio) de tres accidentes por semana. Calcule:

**A)** la probabilidad de que haya menos de 7 accidentes en dos semanas;

**B)** la empresa decide implementar un plan de seguridad cuando la probabilidad de que se produzcan más de 4 accidentes en una semana sea superior a 0,10. A la luz de los datos del problema, analice si la empresa decidirá implementar un plan de seguridad.

> Pista: en A) la variable ya no es la de una semana. Definí una nueva, $Y$: "cantidad de accidentes en dos semanas", y calculá su $\lambda$.

## Ejercicio 2 — Poisson que se convierte en Binomial (Final 28/09/2021, ejercicio 2)

Las llamadas telefónicas que se reciben en un conmutador se comportan como un proceso de Poisson con un promedio de 18 llamadas por hora. La telefonista que atiende el conmutador goza diariamente de un período de descanso de 10 minutos.

**a)** ¿Cuál es la probabilidad de que, en un día determinado, ninguna llamada llegue al conmutador durante el período de descanso de la telefonista?

**b)** Calcule la probabilidad de que, en 15 días sucesivos, en al menos tres de ellos no lleguen llamadas al conmutador durante el período de descanso de la telefonista.

> Pista: en b) cambia la pregunta. Ya no se cuentan llamadas, se cuentan **días**. Cada día es un ensayo con dos resultados ("no llegan llamadas en el descanso" o sí): ¿qué distribución es y cuál es su $p$? Revisá los tres supuestos.
