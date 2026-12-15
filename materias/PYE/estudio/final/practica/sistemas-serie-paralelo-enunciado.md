# PyE — Práctica U2: sistemas en serie y en paralelo (Finales 10/03/2016 y 16/08/2016)

Dos ejercicios cortos de final: uno en serie y uno en paralelo, en el que hay que despejar la confiabilidad de un componente. La teoría está en el *Material Teórico 2023* de U2, p. 12 ("Confiabilidad de sistemas").

## Ejercicio 1 — En serie (Final 10/03/2016, ejercicio 1)

En un circuito eléctrico se conectan en serie tres elementos que trabajan en forma independiente. Las probabilidades de falla de cada elemento en un período de tiempo de amplitud $t$ son 0,10; 0,15 y 0,20, respectivamente. Halle la probabilidad de que no haya corriente en el circuito. (No habrá corriente en el circuito cuando al menos un elemento falle en dicho período de tiempo.)

![Tres elementos en serie](../../../figs/final-2016-03-10-serie.png)

**Ítem extra.** Si los mismos tres elementos se conectaran **en paralelo**, ¿cuál sería la probabilidad de que no haya corriente? Compare con el resultado anterior.

## Ejercicio 2 — En paralelo (Final 16/08/2016, ejercicio 2)

Para cortar el flujo de agua cuando éste alcanza cierto nivel de profundidad en un estanque, se usa un interruptor cuya confiabilidad es 0,90 (probabilidad de que funcione en $[0, t)$). Se conecta en paralelo otro interruptor cuya confiabilidad es desconocida. Determine cuál debería ser la mínima confiabilidad del segundo interruptor si se desea que la confiabilidad del sistema sea de por lo menos 0,98. Suponga que los interruptores funcionan independientemente.

![Dos interruptores en paralelo](../../../figs/final-2016-08-16-paralelo.png)

## Para no trabarse

- Definí un suceso por componente: $F_i$: "el elemento $i$ **funciona** en el período". Los datos del ejercicio 1 son probabilidades de **falla**, así que primero pasalos a $P(F_i)$ con el complemento.
- **Serie**: el sistema funciona si funcionan **todos** → intersección. **Paralelo**: el sistema funciona si funciona **al menos uno** → unión.
- La intersección se calcula como producto **sólo porque** los componentes son independientes. En el examen, escribí que usás ese supuesto: el enunciado lo da.
- En paralelo, la unión de muchos sucesos se calcula más fácil por el complemento: "ninguno funciona" es la intersección de los $\bar F_i$ (De Morgan).
- En el ejercicio 2 la incógnita es $P(F_2) = r$. Planteá la confiabilidad del sistema en función de $r$, pedí que sea $\ge 0{,}98$ y despejá.
