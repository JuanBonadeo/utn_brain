# PyE — Práctica U2: probabilidad con dos sucesos (Final 28/09/2021, ejercicio 1)

## Enunciado

De todos los individuos que presentaron su solicitud para ocupar puestos de analista de sistemas en una gran empresa en el último año, el 40 % contaba con experiencia laboral previa, el 30 % tenía título profesional y el 20 % tenía tanto experiencia laboral como título. Si se selecciona un individuo al azar, calcule:

**a)** la probabilidad de que, teniendo título, tenga experiencia laboral;

**b)** la probabilidad de que tenga experiencia laboral o título;

**c)** la probabilidad de que, teniendo título, no tenga experiencia laboral;

**d)** la probabilidad de que no tenga experiencia laboral ni título.

> En el original dice "si se selecciona un alumno al azar": es un error del enunciado, se refiere a uno de los individuos.

## Ítems extra

No están en el final original. Son la pregunta de teoría que más se repite en U2.

**e)** ¿Los sucesos "tiene experiencia" y "tiene título" son independientes? Justifique.

**f)** ¿Son excluyentes? Justifique.

## Para no trabarse

- Primero definí los sucesos con una letra cada uno (por ejemplo $E$ y $T$) y escribí qué dato es cada porcentaje: $P(E)$, $P(T)$ y $P(E \cap T)$.
- Antes de calcular, traducí cada ítem a notación. "Teniendo título" es la condición: va **después** de la barra.
- Para el d), pensá a qué suceso es igual "ni $E$ ni $T$". Las leyes de De Morgan ayudan.
- Control: completá una tabla de doble entrada ($E$ / no $E$ × $T$ / no $T$) con las cuatro intersecciones. Las cuatro tienen que sumar 1.

| | $T$ | $\bar T$ | Total |
|---|---|---|---|
| $E$ | | | |
| $\bar E$ | | | |
| **Total** | | | **1** |

La carpeta `fuentes/finales/2021/PyE - Final y Solucion - 2021-09-28/` trae una "solución", pero es el examen resuelto de una alumna, no de la cátedra. Sirve sólo como referencia.
