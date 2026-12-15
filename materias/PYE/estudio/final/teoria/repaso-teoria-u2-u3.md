# PyE — Repaso de teoría U2 y U3 (sólo preguntas)

Contestá **en papel, como en el final**, sin mirar nada. Después compará con la respuesta modelo del [banco de preguntas](banco-preguntas-teoria.md), con el mismo número. En los V/F **siempre justificá**: sin justificación no suma.

Orden: de lo que más toman a lo que menos. Si el tiempo no da, cortá después de la ronda 2.

## Ronda 1 — Las que más entran (★★★ / ★★)

**2.1** Defina sucesos excluyentes y sucesos independientes. Demuestre que dos sucesos excluyentes con probabilidades positivas no pueden ser independientes.

**3.4** Enuncie las hipótesis del modelo binomial. Dé $E(X)$ y $V(X)$ e interprételas en un ejemplo. ¿Por qué, con $n$ grande, se puede aproximar la binomial por una normal?

**3.6** Explique la relación entre la distribución de Poisson y la exponencial. ¿Qué tienen en común sus parámetros? Justifique con la probabilidad de que no ocurra ningún evento en $(0,t)$.

> V/F: "Si llegan 2 buques por día según un proceso de Poisson, el tiempo entre llegadas es exponencial con media 2 días."

**3.8** ¿Qué significa que el tiempo de espera $T$ de un colectivo sea uniforme en $(0;10)$ minutos? Dé $E(T)$ y $V(T)$.

> Con $T\sim U[60;80]$ (tiempo de viaje en minutos), V/F justificando:
> a) El 50 % de las veces tarda menos de 70.
> b) Lo más probable es que tarde 70 minutos.
> c) $P(60<T<65) = P(T>75)$.

## Ronda 2 — Aparecen a veces (★)

**2.15** Indique si los sucesos son excluyentes y/o independientes y justifique: a) "sale rojo en la 1ª tirada de ruleta" y "sale rojo en la 2ª"; b) "A obtiene el contrato" y "E obtiene el subcontrato" (A puede subcontratar a E).

**2.16** Para un ejercicio de árbol (probabilidad total + Bayes), indique en detalle sus bases conceptuales.

**2.2** Defina probabilidad condicional. Dé tres formas equivalentes de expresar que $A$ y $B$ son independientes.

**3.2** ¿Qué condiciones cumple una función de densidad? ¿Qué significan $E(X)$ y $V(X)$ para una variable continua? ¿Puede $f(x)$ valer más que 1?

**3.5** ¿En qué se diferencian la binomial y la hipergeométrica? ¿Cuándo se puede usar la binomial en lugar de la hipergeométrica?

**3.7** En un proceso de Poisson, ¿qué pasa con el parámetro si cambia la longitud del intervalo? ¿Qué distribución tiene la suma de Poisson independientes? Si la media es 0,02 fallas por hora, ¿cuál es el valor más probable?

**3.9** Sin hacer cuentas, con $X\sim N(100;10)$, V/F justificando:
> a) $P(90<X<110) = P(100<X<120)$
> b) $P(90<X<110) = P(X<110) - P(X<90)$
> c) $P(90<X<100) > P(140<X<200)$

> Además: $X$ e $Y$ son normales con media 0 y $P(X\ge 2) = P(Y\ge 3)$. ¿Cuál tiene mayor varianza?

**3.10** ¿Qué forma tiene la densidad exponencial? ¿Es simétrica? ¿Es cierto que la suma de exponenciales independientes es exponencial?

> *La falta de memoria no figura en el teórico de la cátedra: leela, pero no es prioridad.*

## Ronda 3 — Poco frecuentes

**2.3** Si $A$ y $B$ son excluyentes, ¿es cierto que a) $P(A)+P(B)=1$; b) $P(A\cap B)=0$; c) $P(A\cup B)=1$?

**2.4** $A$: un alumno tiene aprobada Álgebra; $F$: tiene aprobada Física. V/F: a) $P(A)\ge P(A\cap F)$; b) $P(A)+P(F)$ nunca puede ser mayor que 1; c) es más probable tener aprobadas ambas que al menos una.

**2.5** V/F: "Si $P(A\mid B)=P(A)$, entonces $P(A\cup B)=P(A)+P(B)-P(A)P(B)$."

**2.6** ¿Qué es una probabilidad a priori y una a posteriori? ¿Qué teorema conecta una con la otra?

> 2.7 a 2.11 salen del teórico; no están en las listas de finales pero sí en parciales.

**2.12** a) $P(A\mid B)=0{,}20$, $P(B)=0{,}60$, $P(A)=0{,}20$: ¿independientes? ¿excluyentes? ¿$P(A\cap\bar B)$? ¿$P(B\mid A)=P(A\mid B)$? b) $P(A)=0{,}30$, $P(A\cup B)=0{,}60$, $P(A\cap B)=0{,}10$: ¿A y $\bar B$ son independientes?

**2.13** V/F: a) si $B\subset A$ entonces $P(A\mid B)=1$; b) la probabilidad del suceso imposible es 0; c) un suceso y su complementario son excluyentes.

**2.14** ¿Conviene sacar 1500 veces una bolilla de una bolsa con 4 de distinto color para estimar $P(\text{roja})$? ¿Cómo se habrán obtenido los porcentajes de un enunciado ("el 5 % es defectuosa")?

**2.17** En un ejercicio de confiabilidad o de "dos pedidos seguidos", ¿qué supuesto se hace al multiplicar probabilidades?

**2.7** Compare la definición clásica (Laplace) y la frecuencial de probabilidad. ¿Qué propiedades cumple la probabilidad? Demuestre $P(A\cup B) = P(A)+P(B)-P(A\cap B)$.

**2.8** Defina partición del espacio muestral. Enuncie y demuestre el teorema de la probabilidad total.

**2.9** Enuncie y demuestre el teorema de Bayes. ¿Qué permite calcular?

**2.10** Demuestre que si $A$ y $B$ son independientes, también lo son $A$ y $\bar B$.

**2.11** ¿Cómo se calcula la confiabilidad de un sistema de dos componentes en serie y en paralelo? ¿Qué supuesto hace falta?

**3.1** Defina la varianza de una variable aleatoria. ¿Por qué se dice que es una media? Ejemplifique.

**3.3** ¿Cuál es el error en: "Si $E(X)=3$, el valor con mayor probabilidad de ocurrir es el 3"?

**3.11** V/F: "Si $F_X(a)=0{,}75$, entonces $P(X>a)=0{,}25$." Con la tabla de la acumulada de una discreta, ¿se pueden obtener las probabilidades puntuales, la esperanza y la mediana?

**3.12** Sin hacer cuentas: a) en una muestra de 10 piezas de un lote con 1 % de defectuosas, ¿$P(X\le 1)\ge 0{,}90$ o $P(X\le 1)\le 0{,}10$? b) Si 20 componentes fallan cada una con probabilidad 0,05, ¿es igual de probable que fallen menos de 10 que más de 10?

**3.13** $X$ toma valores en $\{1,\dots,5\}$ e $Y$ en $\{11,\dots,15\}$, sin conocer sus distribuciones. V/F: a) no se puede decidir cómo se comparan $E(X)$ y $E(Y)$; b) $V(X)=V(Y)$; c) la mediana de $X$ es 3.
