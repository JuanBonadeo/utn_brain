# PyE — Práctica U2: Bayes con tres causas (Final 24/08/2021, ejercicio 1)

## Enunciado

Un comercio vende 3 modelos de lector de DVD: $V_1$, $V_2$ y $V_3$. Las probabilidades de venta de cada uno de ellos son 0,30; 0,20 y 0,50, respectivamente. Las probabilidades de avería durante el período de garantía para cada uno de ellos son 0,10; 0,15 y 0,04, respectivamente.

Si un cliente devuelve un aparato averiado en el período de garantía, ¿de qué modelo ($V_1$, $V_2$ o $V_3$) hay menos probabilidad de que sea dicho aparato? Justifique.

## Ítems extra

No están en el final original. Arman el camino hasta la pregunta y agregan dos variantes que aparecen en otros finales.

**a)** ¿Qué proporción de los aparatos vendidos se avería durante la garantía?

**b)** Calcule la probabilidad de que un aparato devuelto por avería sea de cada modelo. Verifique que las tres suman 1. Responda la pregunta del enunciado.

**c)** ¿Los sucesos "el aparato es del modelo $V_1$" y "el aparato se avería" son independientes? Justifique.

**d)** Si un aparato **no** se averió durante la garantía, ¿cuál es la probabilidad de que sea del modelo $V_3$?

## Para no trabarse

- Definí los sucesos: $V_1, V_2, V_3$ (modelo) y $A$: "el aparato se avería durante la garantía". Decidí cuáles datos son probabilidades simples y cuáles condicionales.
- Ahora la partición tiene **tres** elementos. Verificá que $\{V_1, V_2, V_3\}$ es partición: son excluyentes dos a dos, la unión es $S$ y cada uno tiene probabilidad positiva.
- El árbol tiene tres ramas en el primer nivel y dos en el segundo ($A$ / $\bar A$).
- Antes de calcular, pensá: ¿el modelo que menos falla ($V_3$) es necesariamente el menos probable entre los averiados? Comparalo con el E) del ejercicio de los pedidos.

La carpeta `fuentes/finales/2021/PyE - Final y Solucion - 2021-08-24/` trae una "solución", pero es el examen resuelto de una alumna, no de la cátedra. Sirve sólo como referencia.

<div style="page-break-before: always"></div>

## Resolución modelo

Así se escribiría la resolución en el examen. El texto en cursiva entre corchetes es explicación para estudiar, no hace falta copiarlo.

### Definición de sucesos y datos

Se elige al azar un aparato vendido. Se definen los sucesos:

- $V_i$: "el aparato es del modelo $V_i$", con $i = 1, 2, 3$.
- $A$: "el aparato se avería durante el período de garantía". Entonces $\bar A$: "el aparato no se avería durante la garantía".

Datos:

$$P(V_1) = 0{,}30 \qquad P(V_2) = 0{,}20 \qquad P(V_3) = 0{,}50$$

$$P(A \mid V_1) = 0{,}10 \qquad P(A \mid V_2) = 0{,}15 \qquad P(A \mid V_3) = 0{,}04$$

*[Las probabilidades de avería son condicionales: son "la probabilidad de avería **para cada uno de ellos**", o sea, sabiendo de qué modelo es el aparato.]*

Los sucesos $V_1, V_2, V_3$ forman una **partición** de $S$: son excluyentes dos a dos (un aparato es de un solo modelo), $V_1 \cup V_2 \cup V_3 = S$ (los tres modelos son todos los que se venden: $0{,}30 + 0{,}20 + 0{,}50 = 1$) y cada uno tiene probabilidad positiva. Esto permite aplicar los teoremas de la probabilidad total y de Bayes.

### Diagrama de árbol

![Árbol resuelto](../../../figs/final-2021-08-24-arbol-resuelto.png)

*[Control: las ramas de cada nodo suman 1, y las seis intersecciones del final también: $0{,}030 + 0{,}270 + 0{,}030 + 0{,}170 + 0{,}020 + 0{,}480 = 1$.]*

### a) Proporción de aparatos que se averían

Como $\{V_1, V_2, V_3\}$ es una partición de $S$, por el **teorema de la probabilidad total**:

$$P(A) = \sum_{i=1}^{3} P(V_i) \cdot P(A \mid V_i) = 0{,}30 \cdot 0{,}10 + 0{,}20 \cdot 0{,}15 + 0{,}50 \cdot 0{,}04$$

$$P(A) = 0{,}030 + 0{,}030 + 0{,}020 = 0{,}08$$

**El 8 % de los aparatos vendidos se avería durante la garantía.**

### b) Pregunta del enunciado: modelo menos probable entre los averiados

Se piden $P(V_i \mid A)$ para $i = 1, 2, 3$: se sabe que el aparato se averió y se pregunta por el modelo. Por el **teorema de Bayes**:

$$P(V_i \mid A) = \frac{P(V_i \cap A)}{P(A)} = \frac{P(V_i) \cdot P(A \mid V_i)}{\sum_{j=1}^{3} P(V_j) \cdot P(A \mid V_j)}$$

$$P(V_1 \mid A) = \frac{0{,}030}{0{,}08} = 0{,}375 \qquad P(V_2 \mid A) = \frac{0{,}030}{0{,}08} = 0{,}375 \qquad P(V_3 \mid A) = \frac{0{,}020}{0{,}08} = 0{,}25$$

Control: $0{,}375 + 0{,}375 + 0{,}25 = 1$. *[Tiene que dar 1 porque, condicionando a $A$, los $V_i$ siguen siendo una partición.]*

**Respuesta.** Como $P(V_3 \mid A) = 0{,}25 < P(V_1 \mid A) = P(V_2 \mid A) = 0{,}375$, **el modelo con menor probabilidad de ser el aparato devuelto es el $V_3$.**

**Interpretación.** El $V_3$ es el más vendido (la mitad de las ventas), pero como su probabilidad de avería es muy baja (0,04), sólo aporta la cuarta parte de los aparatos averiados. $V_1$ y $V_2$ empatan: $V_2$ se vende menos que $V_1$, pero falla más, y los dos productos dan lo mismo ($0{,}30 \cdot 0{,}10 = 0{,}20 \cdot 0{,}15 = 0{,}03$).

*[¿El que menos falla es siempre el menos probable entre los averiados? **No.** Lo que se compara es el producto $P(V_i) \cdot P(A \mid V_i)$, no sólo la tasa de falla. Si el $V_3$ fuera el 90 % de las ventas, aportaría $0{,}90 \cdot 0{,}04 = 0{,}036$ y ya no sería el menos probable. Error típico: responder "$V_3$, porque tiene la menor probabilidad de avería" sin calcular las condicionales. Esa justificación está mal aunque la respuesta coincida.]*

### c) ¿Son independientes $V_1$ y $A$?

$V_1$ y $A$ son independientes si y sólo si $P(A \mid V_1) = P(A)$, o lo que es equivalente, $P(V_1 \cap A) = P(V_1) \cdot P(A)$.

$$P(A \mid V_1) = 0{,}10 \neq 0{,}08 = P(A)$$

o bien

$$P(V_1) \cdot P(A) = 0{,}30 \cdot 0{,}08 = 0{,}024 \neq 0{,}030 = P(V_1 \cap A)$$

**No son independientes.** Saber que el aparato es un $V_1$ aumenta la probabilidad de que se averíe, de 0,08 a 0,10.

### d) Modelo $V_3$ sabiendo que no se averió

Se pide $P(V_3 \mid \bar A)$. Por el complemento: $P(\bar A) = 1 - P(A) = 0{,}92$. Por el **teorema de Bayes**:

$$P(V_3 \mid \bar A) = \frac{P(V_3) \cdot P(\bar A \mid V_3)}{P(\bar A)} = \frac{0{,}50 \cdot 0{,}96}{0{,}92} = \frac{0{,}48}{0{,}92} \approx 0{,}5217$$

**Entre los aparatos que no se averiaron, aproximadamente el 52,2 % es del modelo $V_3$.** Es un poco más que su participación en las ventas (50 %), porque es el modelo que menos falla.

*[Error típico: usar $P(A \mid V_3) = 0{,}04$ en lugar de $P(\bar A \mid V_3) = 1 - 0{,}04 = 0{,}96$, o dividir por $P(A)$ en lugar de $P(\bar A)$. El denominador es siempre la probabilidad de lo que se sabe, o sea, de lo que va después de la barra.]*

### Resumen de lo que se usó

| Ítem | Se pide | Herramienta |
|---|---|---|
| a | $P(A)$ | Teorema de la probabilidad total (partición de 3) |
| b | $P(V_i \mid A)$, $i = 1, 2, 3$ | Teorema de Bayes, y control: suman 1 |
| c | ¿$V_1$ y $A$ independientes? | Comparar $P(A \mid V_1)$ con $P(A)$ |
| d | $P(V_3 \mid \bar A)$ | Complemento + Bayes |
