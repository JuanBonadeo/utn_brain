# PyE — Práctica U2: comparar condicionales con Bayes (Final 22/02/2012, ejercicio 1)

## Enunciado

El departamento de personal de una empresa alimenticia sabe que sólo el 60 % de los candidatos entrevistados están realmente calificados para asumir un cargo en la compañía. Una revisión de los registros de la firma muestra que, entre quienes estaban calificados, el 67 % tenía experiencia previa en el rubro alimenticio, mientras que el 20 % de los que no estaban calificados tenía experiencia previa en el rubro.

El director de personal quisiera saber si es mucho más probable que una persona esté calificada para el cargo si tiene experiencia previa que si no la tiene, para evitar demoras y costos innecesarios en las entrevistas.

¿Cuál sería su respuesta al director? Justifique.

## Ítems guía

No están en el original. El final trae sólo la pregunta abierta: estos ítems son el camino para responderla.

**a)** ¿Qué proporción de los candidatos tiene experiencia previa en el rubro?

**b)** Si un candidato tiene experiencia previa, ¿cuál es la probabilidad de que esté calificado?

**c)** Si un candidato **no** tiene experiencia previa, ¿cuál es la probabilidad de que esté calificado?

**d)** Con b) y c), responda al director.

**e)** ¿Los sucesos "está calificado" y "tiene experiencia previa" son independientes? Justifique.

## Para no trabarse

- Definí los sucesos con palabras y escribí cada dato en notación. Hay un solo dato que no es condicional.
- Antes de calcular, traducí la pregunta del director a notación: hay que comparar **dos** probabilidades condicionales. ¿Qué va después de la barra en cada una?
- El c) es el caso del error del d) del ejercicio de los DVD: $P(C \mid \bar E) \neq 1 - P(C \mid E)$. Cuando cambia la condición, cambia el universo. Se resuelve con Bayes, dividiendo por $P(\bar E)$.
- Control: si calculaste $P(\bar C \mid E)$, tiene que sumar 1 con $P(C \mid E)$, porque los dos tienen la misma condición.
