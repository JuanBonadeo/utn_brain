# PyE — Práctica U2: probabilidad total y Bayes (Final 05/03/2024, ejercicio 1)

## Enunciado

El Dpto. de compras de una empresa determinó que el 78 % de sus pedidos se reciben a tiempo. Entre los pedidos que se reciben a tiempo, el 80 % cumple totalmente las especificaciones, y entre los pedidos que llegan con retraso, el 60 % cumple con las especificaciones.

**A)** Calcule la probabilidad de que un pedido llegue a tiempo y cumpla con las especificaciones.

**B)** Calcule la probabilidad de que un pedido cumpla con las especificaciones.

**C)** Calcule la probabilidad de que llegue a tiempo sabiendo que no cumple con las especificaciones.

## Ítems extra

No están en el final original.

**D)** ¿Los sucesos "llega a tiempo" y "cumple las especificaciones" son independientes? Justifique.

**E)** ¿Qué es más probable: que un pedido que no cumple haya llegado a tiempo o con retraso? Interprete el resultado.

## Para no trabarse

- Definí los sucesos con letras (por ejemplo $T$: llega a tiempo, $C$: cumple las especificaciones) y escribí cada dato en notación. Ojo: no todos los porcentajes son probabilidades simples. Fijate cuáles empiezan con **"entre los que…"**.
- Armá el **diagrama de árbol**: la primera rama es $T$ / $\bar T$, la segunda es $C$ / $\bar C$. Sobre cada rama va su probabilidad y las ramas que salen de un mismo nodo suman 1.
- A) es un camino del árbol (se multiplica a lo largo de la rama). B) es la suma de todos los caminos que terminan en $C$: es el **teorema de la probabilidad total**. C) es una condicional "al revés" de los datos: es **Bayes**.
- Para justificar en el examen: nombrá el teorema que usás y verificá que $\{T, \bar T\}$ es una partición de $S$.

## Árbol para completar

![Árbol para completar](../../../figs/final-2024-03-05-arbol-blanco.png)


<div style="page-break-before: always"></div>

## Resolución modelo

Así se escribiría la resolución en el examen. El texto en cursiva entre corchetes es explicación para estudiar, no hace falta copiarlo.

### Definición de sucesos y datos

Se elige un pedido al azar. Se definen los sucesos:

- $T$: "el pedido llega a tiempo". Entonces $\bar T$: "el pedido llega con retraso".
- $C$: "el pedido cumple con las especificaciones". Entonces $\bar C$: "el pedido no cumple con las especificaciones".

Datos:

$$P(T) = 0{,}78 \qquad P(C \mid T) = 0{,}80 \qquad P(C \mid \bar T) = 0{,}60$$

*[El 80 % y el 60 % son condicionales porque se calculan "entre los pedidos que llegan a tiempo" y "entre los que llegan con retraso": la población de referencia ya no es el total de pedidos, sino sólo los de $T$ o los de $\bar T$. Un error típico es escribir $P(C) = 0{,}80$.]*

Por la propiedad del complemento, también incluida la de la probabilidad condicional:

$$P(\bar T) = 1 - P(T) = 0{,}22 \qquad P(\bar C \mid T) = 1 - P(C \mid T) = 0{,}20 \qquad P(\bar C \mid \bar T) = 1 - P(C \mid \bar T) = 0{,}40$$

Los sucesos $T$ y $\bar T$ forman una **partición** del espacio muestral $S$: $T \cup \bar T = S$, $T \cap \bar T = \varnothing$, $P(T) > 0$ y $P(\bar T) > 0$. Esto permite aplicar el teorema de la probabilidad total y el de Bayes.

### Diagrama de árbol

![Árbol resuelto](../../../figs/final-2024-03-05-arbol-resuelto.png)

*[Control: las ramas que salen de un mismo nodo suman 1, y las cuatro intersecciones del final también.]*

### A) Llega a tiempo y cumple

Se pide $P(T \cap C)$. Por la regla del producto, que sale de despejar la definición de probabilidad condicional:

$$P(T \cap C) = P(T) \cdot P(C \mid T) = 0{,}78 \cdot 0{,}80 = 0{,}624$$

**El 62,4 % de los pedidos llega a tiempo y cumple con las especificaciones.**

*[Error típico: calcular $P(T) \cdot P(C)$. Eso sólo vale si $T$ y $C$ son independientes, y no lo son (ver D).]*

### B) Cumple con las especificaciones

Se pide $P(C)$. Como $\{T, \bar T\}$ es una partición de $S$, por el **teorema de la probabilidad total**:

$$P(C) = P(T) \cdot P(C \mid T) + P(\bar T) \cdot P(C \mid \bar T)$$

$$P(C) = 0{,}78 \cdot 0{,}80 + 0{,}22 \cdot 0{,}60 = 0{,}624 + 0{,}132 = 0{,}756$$

**El 75,6 % de los pedidos cumple con las especificaciones.**

*[Idea: $C = (C \cap T) \cup (C \cap \bar T)$, unión de sucesos excluyentes. Por eso se suman los dos caminos del árbol que terminan en $C$.]*

### C) Llega a tiempo sabiendo que no cumple

Se pide $P(T \mid \bar C)$. Es la condicional "al revés" de los datos (se conoce $P(\bar C \mid T)$), así que se usa el **teorema de Bayes**:

$$P(T \mid \bar C) = \frac{P(T \cap \bar C)}{P(\bar C)} = \frac{P(T) \cdot P(\bar C \mid T)}{P(T) \cdot P(\bar C \mid T) + P(\bar T) \cdot P(\bar C \mid \bar T)}$$

Numerador: $P(T \cap \bar C) = 0{,}78 \cdot 0{,}20 = 0{,}156$.

Denominador, por probabilidad total o por complemento de B): $P(\bar C) = 0{,}156 + 0{,}088 = 0{,}244 = 1 - 0{,}756$.

$$P(T \mid \bar C) = \frac{0{,}156}{0{,}244} \approx 0{,}6393$$

**Entre los pedidos que no cumplen con las especificaciones, aproximadamente el 63,9 % llegó a tiempo.**

*[Error típico: confundir $P(T \mid \bar C)$ con $P(\bar C \mid T) = 0{,}20$. La condición, lo que ya se sabe, va después de la barra: acá se sabe que no cumple.]*

### D) ¿Son independientes $T$ y $C$?

$T$ y $C$ son independientes si y sólo si $P(C \mid T) = P(C)$, o lo que es equivalente, $P(T \cap C) = P(T) \cdot P(C)$.

$$P(C \mid T) = 0{,}80 \neq 0{,}756 = P(C)$$

o bien

$$P(T) \cdot P(C) = 0{,}78 \cdot 0{,}756 \approx 0{,}590 \neq 0{,}624 = P(T \cap C)$$

**Los sucesos no son independientes.** Saber que un pedido llegó a tiempo aumenta la probabilidad de que cumpla, de 0,756 a 0,80.

*[Se podía anticipar: si fueran independientes, $P(C \mid T)$ y $P(C \mid \bar T)$ serían iguales, y son 0,80 y 0,60.]*

### E) Si no cumple, ¿qué es más probable: a tiempo o con retraso?

$$P(\bar T \mid \bar C) = \frac{P(\bar T \cap \bar C)}{P(\bar C)} = \frac{0{,}088}{0{,}244} \approx 0{,}3607 \qquad \left(= 1 - P(T \mid \bar C)\right)$$

Como $P(T \mid \bar C) \approx 0{,}639 > P(\bar T \mid \bar C) \approx 0{,}361$, **es más probable que un pedido que no cumple haya llegado a tiempo.**

**Interpretación.** Los pedidos con retraso fallan más (el 40 % no cumple, contra el 20 % de los que llegan a tiempo). Pero los pedidos a tiempo son muchos más (78 % contra 22 %), así que en números absolutos aportan más pedidos que no cumplen: 0,156 contra 0,088. Bayes pondera la tasa de falla de cada grupo por el tamaño del grupo.

### Resumen de lo que se usó

| Ítem | Se pide | Herramienta |
|---|---|---|
| A | $P(T \cap C)$ | Regla del producto: $P(T)\,P(C \mid T)$ |
| B | $P(C)$ | Teorema de la probabilidad total |
| C | $P(T \mid \bar C)$ | Teorema de Bayes |
| D | ¿independientes? | Comparar $P(C \mid T)$ con $P(C)$ |
| E | $P(\bar T \mid \bar C)$ | Bayes, o el complemento de C |
