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

```
              ┌── C   P(C|T)  = ...
     ┌── T ───┤
     │ (...)  └── C̄   P(C̄|T)  = ...
 ────┤
     │        ┌── C   P(C|T̄)  = ...
     └── T̄ ───┤
       (...)  └── C̄   P(C̄|T̄)  = ...
```

