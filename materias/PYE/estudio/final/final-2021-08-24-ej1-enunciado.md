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
