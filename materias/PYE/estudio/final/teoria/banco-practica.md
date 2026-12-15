# Probabilidad y Estadística: banco de práctica de teoría (final)

UTN FRRo · ISI · mesa del 15/12/2026. Generado desde `banco-practica.json` con `node scripts/pye/practica-teoria.js`; no editar a mano.

Se practica en el artifact (`practica-teoria.html`): V/F y opción múltiple se corrigen solas, las de desarrollo las corrige Claude con la grilla. Las marcadas *(inventada)* no salen literales de una fuente.

**Total:** 107 preguntas · 45 V/F · 38 opción múltiple · 24 desarrollo · 27 inventadas.

## Unidad 1: Tratamiento de datos

### Verdadero o falso

**1.** Analice si hay error: "Si la desviación estándar de un conjunto de datos es igual a cero, entonces todos los datos son iguales a cero."

- **Respuesta:** Falso. Falso. s = 0 significa que no hay ninguna dispersión: todos los datos son iguales entre sí y, por lo tanto, iguales a la media. Pero ese valor común puede ser cualquiera, no necesariamente cero. Por ejemplo, 5, 5, 5 tiene s = 0 y ningún dato vale cero.
- *Fuente: Banco 1.5 · Autoevaluación 20b*

**2.** Si la remuneración anual media de los ejecutivos senior de tres firmas es de $180.000, entonces ninguno de ellos puede cobrar $550.000.

- **Respuesta:** Verdadero. Verdadero. La suma de las tres remuneraciones es 3 · 180.000 = $540.000. Como ninguna remuneración puede ser negativa, ninguno puede cobrar más que el total, y $550.000 supera ese total.
- *Fuente: Banco 1.10 · Autoevaluación 35*

**3. ★** Sea x₁, x₂, …, xₙ una muestra e yᵢ = 2,5·xᵢ + 3. Si la varianza de los xᵢ es 2, entonces la varianza de los yᵢ es 2,5² + 3.

- **Respuesta:** Falso. Falso. Con yᵢ = a·xᵢ + b, la varianza se multiplica por a² y el + b no la afecta, porque sumar una constante corre todos los datos juntos sin separarlos: s²(y) = a²·s²(x). Entonces s²(y) = 2,5² · 2 = 12,5, y no 2,5² + 3 = 9,25.
- *Fuente: Banco 1.4 · Autoevaluación 33c*

**4. ★** Si la mediana de X es igual a 10, entonces la mediana de Y = 5X + 20 es igual a 70.

- **Respuesta:** Verdadero. Verdadero. Una transformación lineal creciente (a = 5 > 0) conserva el orden de los datos, así que el valor central sigue siendo el central: Me(Y) = 5 · Me(X) + 20 = 5 · 10 + 20 = 70. Las medidas de posición se transforman igual que los datos.
- *Fuente: Banco 1.4 · Autoevaluación 33i*

**5.** Si todos los valores que asume una variable son mayores que los valores que asume otra variable, entonces sus varianzas no pueden ser iguales.

- **Respuesta:** Falso. Falso. La varianza mide la dispersión alrededor de la media, no la posición. Si Y = X + 10, todos los valores de Y superan a los de X, pero sumar una constante corre los datos sin separarlos, así que V(Y) = V(X). Por ejemplo, 1, 2, 3 y 11, 12, 13 tienen la misma varianza (s² = 1).
- *Fuente: Fundamentos de exámenes 9b*

**6. ★★ *(inventada)*** En una empresa el sueldo medio es $400.000, con un desvío estándar de $80.000. Si a todos los empleados se les da un aumento fijo de $50.000, el coeficiente de variación de los sueldos no cambia.

- **Respuesta:** Falso. Falso. Sumar una constante (y = x + 50.000) sube la media pero no cambia el desvío, porque todos los sueldos se corren lo mismo. Antes, CV = 80.000/400.000 · 100 % = 20 %; después, CV = 80.000/450.000 · 100 % ≈ 17,8 %. El CV es invariante ante un cambio de escala (aumento porcentual, y = a·x), no ante una traslación: acá baja.
- *Fuente: Inventada (variante de Banco 1.3)*

**7. ★★ *(inventada)*** Los tiempos de respuesta de un servidor tienen media 320 ms y mediana 210 ms. Entonces la distribución de los tiempos es asimétrica a izquierda.

- **Respuesta:** Falso. Falso. La media usa todos los valores y se corre hacia la cola; la mediana sólo depende de la posición central y no se mueve. Media > mediana indica una cola larga hacia los valores altos: asimetría **a derecha** (unos pocos pedidos muy lentos arrastran la media). El lado de la asimetría lo marca la cola, no el pico.
- *Fuente: Inventada (variante de Banco 1.2)*

### Opción múltiple

**1. ★★★** Para controlar una máquina se miden 40 piezas producidas en un turno y se obtiene un diámetro promedio de 12,3 mm. ¿Qué es ese 12,3 mm?

   A) Un parámetro: la media μ del diámetro de todas las piezas que produce la máquina.
   B) Un estadístico: el valor de x̄ en esta muestra, que cambiaría con otras 40 piezas.
   C) Un parámetro, porque se calculó con todas las piezas que efectivamente se midieron.
   D) Una variable aleatoria: es X̄, que tiene su propia distribución muestral.

- **Respuesta:** B. 12,3 mm se calculó con las 40 piezas observadas, que son una muestra de todas las que produce la máquina: es un estadístico (x̄). Depende de qué piezas salieron, así que con otra muestra daría otro valor. El parámetro μ es el diámetro medio de todas las piezas, fijo pero desconocido, y x̄ = 12,3 mm es una estimación de μ.
- *Fuente: Banco 1.1*

**2.** La media de las 35 calificaciones del curso A es 6, la media del curso B es 7 y la media de los dos cursos juntos es 6,3. ¿Alcanzan los datos para saber cuántos alumnos tiene el curso B?

   A) No alcanzan: hace falta el desvío estándar de cada curso.
   B) Sí: el curso B tiene 35 alumnos.
   C) Sí: el curso B tiene unos 82 alumnos.
   D) Sí: el curso B tiene 15 alumnos.

- **Respuesta:** D. Sí alcanzan. La media conjunta es el promedio ponderado de las medias, con los tamaños como pesos: 6,3 = (35 · 6 + n · 7)/(35 + n). Despejando, 210 + 7n = 220,5 + 6,3n, o sea 0,7n = 10,5 y n = 15 alumnos. Control: la media conjunta quedó más cerca de la de A, que es el curso más grande.
- *Fuente: Banco 1.6 · Fundamentos de exámenes 12*

**3. ★ *(inventada)*** Un sensor registra temperaturas con media 20 °C, desvío estándar 5 °C y CV = 25 %. Se pasan todos los datos a Fahrenheit con F = 1,8·C + 32. ¿Qué valores quedan en °F?

   A) Media 68 °F, desvío 9 °F, CV = 25 %
   B) Media 68 °F, desvío 41 °F, CV ≈ 60,3 %
   C) Media 68 °F, desvío 9 °F, CV ≈ 13,2 %
   D) Media 36 °F, desvío 9 °F, CV = 25 %

- **Respuesta:** C. Con y = a·x + b, la media se transforma igual que los datos: 1,8 · 20 + 32 = 68 °F. El desvío ignora el + b y se multiplica por |a|: 1,8 · 5 = 9 °F. Como b ≠ 0, el CV cambia: 9/68 · 100 % ≈ 13,2 %. El CV sólo se mantiene ante un cambio de escala puro (b = 0).
- *Fuente: Inventada (variante de Banco 1.3 y 1.4)*

**4.** Complete: cualquiera sea la variable aleatoria X, el intervalo (E(X) − 2,5·σ(X); E(X) + 2,5·σ(X)) contiene por lo menos el … de la probabilidad.

   A) 60 %
   B) 84 %
   C) 95 %
   D) 98,8 %
   E) 16 %

- **Respuesta:** B. Sin conocer la distribución se usa la desigualdad de Chebyshev: para todo k > 1, P(|X − μ| < kσ) ≥ 1 − 1/k². Con k = 2,5 queda 1 − 1/6,25 = 0,84: el intervalo contiene por lo menos el 84 % de la probabilidad. Es una cota mínima, más conservadora que la regla empírica, pero vale para cualquier forma.
- *Fuente: Banco 1.8 · Autoevaluación 39a*

**5.** Se quiere estudiar la precisión de una balanza y si comete errores sistemáticos. Se tienen 7 mediciones de una pesa patrón de 10 kg. ¿Qué recurso gráfico conviene y cómo se lee?

   A) Box-plot con referencia en 10 kg: el ancho de la caja indica la precisión y el corrimiento de la mediana, el sesgo.
   B) Gráfico circular de las 7 mediciones: la porción mayor indica el valor típico y el resto, el sesgo.
   C) Box-plot con referencia en 10 kg: el ancho de la caja indica el sesgo y el corrimiento de la mediana, la precisión.
   D) Histograma de las 7 mediciones: si tiene forma de campana, la balanza no comete error sistemático.

- **Respuesta:** A. Conviene un diagrama de caja (o de puntos) con una línea de referencia en 10 kg. La precisión se ve en la dispersión: cuanto más angosta la caja (rango intercuartil) y más cortos los bigotes, más precisa la balanza. El error sistemático se ve en la posición: si la mediana queda claramente corrida respecto de 10 kg, la balanza mide de más o de menos de manera sistemática.
- *Fuente: Banco 1.9 · Autoevaluación 34*

### Desarrollo

**1. ★★** Pruebe que si todos los sueldos de los empleados de una fábrica aumentan un 20 %, el coeficiente de variación de los sueldos antes y después del aumento es el mismo. ¿Se mantendría si, en lugar del 20 %, a todos se les sumara un monto fijo de $10.000? Justifique.

- **Respuesta modelo:** El coeficiente de variación es el desvío estándar expresado como porcentaje de la media: CV = s/x̄ · 100 %. Es una medida de dispersión relativa, sin unidades.

**Aumento del 20 %.** Cada sueldo nuevo es yᵢ = 1,2·xᵢ, una transformación lineal con a = 1,2 y b = 0. Entonces:
• ȳ = 1,2·x̄, porque la media se transforma igual que los datos;
• s(y) = |1,2|·s(x) = 1,2·s(x), porque al multiplicar los datos por una constante el desvío queda multiplicado por su valor absoluto.

Por lo tanto CV(y) = s(y)/ȳ · 100 % = (1,2·s(x))/(1,2·x̄) · 100 % = CV(x). El factor 1,2 se cancela: el CV es invariante ante un cambio de escala.

**Monto fijo.** Ahora yᵢ = xᵢ + 10.000 (a = 1, b = 10.000). La media sube a x̄ + 10.000, pero el desvío no cambia, porque todos los sueldos se corren lo mismo y no se separan: s(y) = s(x). Entonces CV(y) = s(x)/(x̄ + 10.000) · 100 % < CV(x): el CV **baja**. No es invariante ante una traslación.
- **Grilla:**
  - (2 p.) Define el CV como s/x̄ · 100 % (dispersión relativa, sin unidades).
  - (2 p.) Plantea el aumento como yᵢ = 1,2·xᵢ (transformación lineal con b = 0).
  - (3 p.) Muestra ȳ = 1,2·x̄ y s(y) = 1,2·s(x), justificando que el desvío se multiplica por |a|, y concluye que el 1,2 se cancela en el cociente. Afirmar sólo que "el CV no tiene unidades", sin la cuenta, no suma estos puntos.
  - (3 p.) Monto fijo: la media sube y el desvío no cambia, así que el CV baja. Decir que el CV también se mantiene anula estos puntos.
- *Fuente: Banco 1.3 · Autoevaluación 28*

**2. *(inventada)*** Enuncie la desigualdad de Chebyshev y úsela para responder: de 1500 postulantes ingresan los 150 mejores. La media de las 1500 calificaciones fue 62 puntos y el desvío estándar, 9 puntos. Un postulante sacó 80 y sostiene que, con esos datos, ya puede asegurar que ingresa. ¿Es válida su afirmación?

- **Respuesta modelo:** **Desigualdad de Chebyshev.** Para cualquier variable (o conjunto de datos) con media μ y desvío σ, y para todo k > 1:
P(|X − μ| < kσ) ≥ 1 − 1/k², o, lo que es lo mismo, P(|X − μ| ≥ kσ) ≤ 1/k².
Vale sin conocer la forma de la distribución; por eso es una cota conservadora.

**Aplicación.**
1. El postulante está a k = (80 − 62)/9 = 2 desvíos de la media.
2. Por Chebyshev, la proporción de calificaciones con |x − 62| ≥ 18 es como mucho 1/2² = 0,25.
3. Eso es, a lo sumo, 0,25 · 1500 = 375 postulantes a 18 puntos o más de la media, por arriba o por abajo. En particular, como mucho 375 sacaron 80 o más.
4. Pero 375 > 150: con esta cota no se puede garantizar que esté entre los 150 mejores.

**Conclusión.** La afirmación no es válida: con la media, el desvío y Chebyshev no se puede asegurar que ingrese. Eso no quiere decir que quede afuera: Chebyshev da sólo una cota, y la proporción real por encima de 80 puede ser mucho menor. Para afirmar algo más haría falta conocer la forma de la distribución.
- **Grilla:**
  - (3 p.) Enuncia Chebyshev correctamente (P(|X − μ| < kσ) ≥ 1 − 1/k², o su complemento ≤ 1/k², con k > 1) y dice que vale para cualquier distribución.
  - (2 p.) Calcula k = (80 − 62)/9 = 2.
  - (2 p.) Obtiene la cota 1/k² = 0,25 y la traduce a cantidad: a lo sumo 375 postulantes con 80 o más.
  - (3 p.) Concluye que no se puede asegurar el ingreso porque 375 > 150, y aclara que eso no implica que quede afuera. Concluir "no ingresa" anula estos puntos; usar la regla empírica o la normal sin conocer la forma, también.
- *Fuente: Inventada (variante de Banco 1.8 · Autoevaluación 49)*

## Unidad 2: Probabilidad

### Verdadero o falso

**1. ★★★** Si A y B son sucesos excluyentes, ambos con probabilidad positiva, entonces A y B son independientes.

- **Respuesta:** Falso. Falso. Por ser excluyentes, A ∩ B = ∅ y P(A ∩ B) = 0. Pero P(A)·P(B) > 0, por ser producto de dos números positivos, así que P(A ∩ B) ≠ P(A)·P(B): no son independientes. Intuitivamente, si ocurrió B la probabilidad de A pasa a ser 0: P(A | B) = 0 ≠ P(A).
- *Fuente: Banco 2.1 · Fundamentos de exámenes 2*

**2.** Si P(A | B) = P(A), entonces P(A ∪ B) = P(A) + P(B) − P(A)·P(B).

- **Respuesta:** Verdadero. Verdadero. P(A | B) = P(A) es la definición de independencia, así que P(A ∩ B) = P(A)·P(B). Reemplazando en la regla de la suma, P(A ∪ B) = P(A) + P(B) − P(A ∩ B), se obtiene la expresión del enunciado.
- *Fuente: Banco 2.5 · Autoevaluación 33h*

**3.** Sean A: un alumno elegido al azar tiene aprobada Álgebra, y F: tiene aprobada Física. P(A) + P(F) nunca puede ser mayor que 1.

- **Respuesta:** Falso. Falso. Eso sólo vale si A y F son excluyentes, y nada impide aprobar las dos. Si el 80 % aprobó Álgebra y el 70 % Física, la suma da 1,5. Lo que no puede superar 1 es P(A ∪ F) = P(A) + P(F) − P(A ∩ F).
- *Fuente: Banco 2.4 · Autoevaluación 44b*

**4.** Si B ⊂ A y P(B) > 0, entonces P(A | B) = 1.

- **Respuesta:** Verdadero. Verdadero. Si B ⊂ A, entonces A ∩ B = B, así que P(A | B) = P(A ∩ B)/P(B) = P(B)/P(B) = 1. Si ocurrió B, seguro ocurrió A.
- *Fuente: Banco 2.13*

**5. ★** Una bolsa tiene 4 bolillas de distinto color, una de ellas roja. Para conocer la probabilidad de sacar la roja conviene extraer una bolilla con reposición 1500 veces y calcular la frecuencia relativa.

- **Respuesta:** Falso. Falso: no hace falta. Los 4 resultados son igualmente posibles, así que vale la definición clásica (Laplace): P(roja) = casos favorables/casos posibles = 1/4, asignada a priori, sin experimentar. El enfoque frecuencial se usa cuando no hay equiprobabilidad, y sólo da una aproximación.
- *Fuente: Banco 2.14*

**6. *(inventada)*** En una fábrica, el 4 % de las piezas producidas por la máquina A es defectuosa: P(D | A) = 0,04. Entonces P(D | Ā) = 0,96.

- **Respuesta:** Falso. Falso. Lo que está detrás de la barra define el universo, y el complemento se toma de lo que está delante: P(D̄ | A) = 1 − P(D | A) = 0,96 (el 96 % de las piezas de A son buenas). P(D | Ā) es la proporción de defectuosas entre las piezas de las otras máquinas, y con este dato no se puede calcular.
- *Fuente: Inventada (Errores frecuentes: condicionales)*

**7. ★ *(inventada)*** Un sistema tiene 3 componentes conectadas en serie que funcionan en forma independiente, cada una con confiabilidad 0,95. Entonces la confiabilidad del sistema es mayor que 0,95.

- **Respuesta:** Falso. Falso. En serie el sistema funciona sólo si funcionan todas: P(F₁ ∩ F₂ ∩ F₃) = 0,95³ ≈ 0,8574, usando la independencia para multiplicar. Agregar componentes en serie **baja** la confiabilidad; lo que la sube es agregarlas en paralelo.
- *Fuente: Inventada (variante de Banco 2.11 y 2.17)*

### Opción múltiple

**1.** Si A y B son sucesos excluyentes, ¿cuál de las siguientes afirmaciones es necesariamente correcta?

   A) P(A) + P(B) = 1
   B) P(A ∪ B) = 1
   C) P(A ∩ B) = P(A)·P(B)
   D) P(A ∩ B) = 0
   E) P(A | B) = P(A)

- **Respuesta:** D. Excluyentes significa que no pueden ocurrir a la vez: A ∩ B = ∅, y por lo tanto P(A ∩ B) = 0. Es una propiedad de los conjuntos. Que sumen 1 o que su unión sea S sólo pasa si además son complementarios.
- *Fuente: Banco 2.3 · Autoevaluación 5*

**2. ★** Se sabe que P(A | B) = 0,20, P(B) = 0,60 y P(A) = 0,20. ¿Cuál de las afirmaciones es correcta?

   A) A y B son excluyentes, porque P(A | B) = P(A).
   B) A y B son independientes, y entonces P(B | A) = P(A | B) = 0,20.
   C) A y B son independientes, y P(A ∩ B̄) = 0,08.
   D) A y B son independientes, y entonces P(Ā) + P(B̄) = 1.

- **Respuesta:** C. P(A | B) = 0,20 = P(A), así que A y B son independientes y P(A ∩ B) = P(A)·P(B) = 0,12; no son excluyentes, porque la intersección no es vacía. Luego P(A ∩ B̄) = P(A) − P(A ∩ B) = 0,20 − 0,12 = 0,08. Por independencia, además, P(B | A) = P(B) = 0,60.
- *Fuente: Banco 2.12a*

**3. ★** Se sabe que P(A) = 0,30, P(A ∪ B) = 0,60 y P(A ∩ B) = 0,10. ¿Qué se puede afirmar?

   A) P(B) = 0,30, porque P(A ∪ B) = P(A) + P(B).
   B) P(B) = 0,40, y A y B̄ no son independientes (0,20 ≠ 0,18).
   C) P(B) = 0,40, y A y B̄ son independientes (A ∩ B̄ ≠ ∅).
   D) P(B) = 0,20, y A y B̄ no son independientes (0,20 ≠ 0,24).

- **Respuesta:** B. Por la regla de la suma, 0,60 = 0,30 + P(B) − 0,10, así que P(B) = 0,40 y P(B̄) = 0,60. Luego P(A ∩ B̄) = P(A) − P(A ∩ B) = 0,20, mientras que P(A)·P(B̄) = 0,30 · 0,60 = 0,18. Son distintos: A y B̄ no son independientes, y por lo tanto A y B tampoco (P(A | B) = 0,25 ≠ 0,30).
- *Fuente: Banco 2.12b*

**4. ★ *(inventada)*** Sean A y B sucesos con P(A) = 0,40, P(B) = 0,50 y P(A ∪ B) = 0,70. ¿Qué se puede afirmar?

   A) No son independientes: P(A ∩ B)/P(A) = 0,50 ≠ P(A).
   B) Son excluyentes, porque P(A ∪ B) no llega a P(A) + P(B) = 0,90.
   C) No se puede decidir nada sin conocer P(A ∩ B).
   D) Son excluyentes e independientes a la vez.
   E) Son independientes y no excluyentes (P(A ∩ B) = 0,20).

- **Respuesta:** E. De la regla de la suma, P(A ∩ B) = P(A) + P(B) − P(A ∪ B) = 0,40 + 0,50 − 0,70 = 0,20. Como P(A)·P(B) = 0,20, se cumple P(A ∩ B) = P(A)·P(B): son independientes. No son excluyentes, porque P(A ∩ B) ≠ 0. Equivalente: P(A | B) = 0,20/0,50 = 0,40 = P(A).
- *Fuente: Inventada (variante de Banco 2.12)*

**5. ★★** Se hace girar dos veces una ruleta. Sean R₁: "sale rojo en la 1ª tirada" y R₂: "sale rojo en la 2ª tirada". ¿Cómo son R₁ y R₂?

   A) No excluyentes e independientes.
   B) Excluyentes e independientes.
   C) Excluyentes y no independientes.
   D) No excluyentes y no independientes.

- **Respuesta:** A. Son dos preguntas distintas. ¿Pueden ocurrir a la vez? Sí, puede salir rojo en las dos tiradas, así que no son excluyentes (R₁ ∩ R₂ ≠ ∅). ¿Saber que salió rojo en la 1ª cambia la probabilidad de rojo en la 2ª? No: una tirada no influye en la otra, así que P(R₂ | R₁) = P(R₂) y son independientes.
- *Fuente: Banco 2.15*

**6. ★ *(inventada)*** La máquina M₁ produce el 30 % de las piezas y la M₂ el 70 %. El 2 % de las piezas de M₁ y el 5 % de las de M₂ son defectuosas. Se elige una pieza al azar y resulta defectuosa. ¿Cuál es la probabilidad de que venga de M₁?

   A) 0,2857
   B) 0,0060
   C) 0,3000
   D) 0,1463
   E) 0,0410

- **Respuesta:** D. M₁ y M₂ forman una partición (son excluyentes y suman 1). Por probabilidad total, P(D) = 0,30 · 0,02 + 0,70 · 0,05 = 0,006 + 0,035 = 0,041. Por Bayes, P(M₁ | D) = 0,006/0,041 ≈ 0,1463. Es la probabilidad a posteriori: saber que salió defectuosa baja la probabilidad de M₁ de 0,30 a 0,1463, porque M₁ produce proporcionalmente menos defectuosas.
- *Fuente: Inventada (variante de Banco 2.6, 2.9 y 2.16)*

### Selección múltiple

**1.** Sean A: un alumno elegido al azar tiene aprobada Álgebra, y F: tiene aprobada Física. Marcá **todas** las afirmaciones correctas.

   A) P(A) ≥ P(A ∩ F)
   B) Es más probable tener aprobadas las dos materias que tener aprobada al menos una.
   C) A y Ā son excluyentes y, además, P(A) + P(Ā) = 1.
   D) Si A y F fueran excluyentes, entonces serían complementarios.
   E) P(A), calculada sin condicionar, se llama probabilidad marginal o incondicional.

- **Respuesta:** A, C, E. P(A) ≥ P(A ∩ F) porque A ∩ F ⊆ A, y la probabilidad de un subconjunto no supera a la del conjunto. Un suceso y su complemento no pueden ocurrir a la vez y entre los dos cubren S, así que son excluyentes y complementarios. En una tabla de doble entrada, P(A) sale del total marginal. Las falsas: aprobar ambas es un subconjunto de aprobar al menos una, y ser excluyentes no implica ser complementarios.
- *Fuente: Banco 2.4 y 2.13 · Autoevaluación 44*

### Desarrollo

**1. ★★★** Defina probabilidad condicional entre dos sucesos, cada uno con probabilidad positiva, y diga cuándo dos sucesos son independientes. Explique la diferencia entre sucesos excluyentes e independientes y pruebe que dos sucesos excluyentes, con probabilidades positivas, no son independientes.

- **Respuesta modelo:** **Probabilidad condicional.** Sean A y B sucesos de un espacio muestral S, con P(B) > 0. La probabilidad de A dado que ocurrió B es
P(A | B) = P(A ∩ B)/P(B).
Es la probabilidad de A cuando el espacio muestral se reduce a B.

**Independencia.** A y B son independientes si la ocurrencia de uno no modifica la probabilidad del otro. Lo define cualquiera de estas condiciones, todas equivalentes: P(A | B) = P(A); P(B | A) = P(B); P(A ∩ B) = P(A)·P(B).

**Excluyentes vs. independientes.** A y B son excluyentes si no pueden ocurrir a la vez: A ∩ B = ∅, y entonces P(A ∩ B) = 0. Es una propiedad de los conjuntos: se ve en el espacio muestral sin necesidad de probabilidades. La independencia, en cambio, es una propiedad de la medida de probabilidad: se verifica comparando P(A ∩ B) con P(A)·P(B).

**Prueba.** Sean A y B excluyentes, con P(A) > 0 y P(B) > 0.
1. Por ser excluyentes, P(A ∩ B) = 0.
2. P(A)·P(B) > 0, por ser producto de dos números positivos.
3. Entonces P(A ∩ B) ≠ P(A)·P(B): A y B no son independientes.

Intuitivamente, si se sabe que ocurrió B, la probabilidad de A pasa a ser P(A | B) = 0 ≠ P(A): saber que ocurrió B da muchísima información sobre A.
- **Grilla:**
  - (2 p.) Define P(A | B) = P(A ∩ B)/P(B) con la condición P(B) > 0 y la interpreta (espacio muestral reducido a B).
  - (2 p.) Define independencia con alguna de las formas equivalentes: P(A | B) = P(A) o P(A ∩ B) = P(A)·P(B).
  - (2 p.) Distingue: excluyentes es A ∩ B = ∅ (no pueden ocurrir a la vez, propiedad de conjuntos); independientes es que uno no cambia la probabilidad del otro. Confundir los conceptos o decir que excluyentes implica independientes anula estos puntos.
  - (4 p.) Prueba general: P(A ∩ B) = 0 por ser excluyentes, P(A)·P(B) > 0 por ser positivas, luego no se cumple la condición de independencia. Si sólo da un ejemplo numérico en lugar de la prueba, suma como máximo 1 punto.
- *Fuente: Banco 2.1 y 2.2 · Fundamentos de exámenes 2 · Autoevaluación 13 y 14*

**2. ★** Explique la diferencia entre una probabilidad determinada a priori y una determinada a posteriori, con un ejemplo de cada caso. Enuncie y demuestre el teorema que permite pasar de una a la otra.

- **Respuesta modelo:** **A priori y a posteriori.** Una probabilidad a priori se asigna antes de observar el resultado de la experiencia, con la información previa. Ejemplo: "el 30 % de las piezas viene de la máquina 1", P(M₁) = 0,30. Una probabilidad a posteriori es la probabilidad de esa misma causa actualizada después de observar un resultado. Ejemplo: "sabiendo que la pieza salió defectuosa, ¿cuál es la probabilidad de que venga de la máquina 1?", P(M₁ | D).

**Teorema de Bayes.** Sea A₁, …, Aₙ una partición de S (excluyentes de a pares, con unión igual a S y P(Aᵢ) > 0) y sea B un suceso con P(B) > 0. Entonces, para cada k:
P(Aₖ | B) = P(Aₖ)·P(B | Aₖ) / Σᵢ P(Aᵢ)·P(B | Aᵢ).

**Demostración.**
1. Por definición de probabilidad condicional, P(Aₖ | B) = P(Aₖ ∩ B)/P(B).
2. Numerador: por la regla del producto, P(Aₖ ∩ B) = P(Aₖ)·P(B | Aₖ).
3. Denominador: B = (B ∩ A₁) ∪ … ∪ (B ∩ Aₙ), y los B ∩ Aᵢ son excluyentes de a pares porque los Aᵢ lo son. Entonces P(B) = Σ P(B ∩ Aᵢ) = Σ P(Aᵢ)·P(B | Aᵢ): es el teorema de la probabilidad total.
4. Reemplazando numerador y denominador queda la fórmula.

**Interpretación.** Bayes "da vuelta" la condicional: a partir de las P(B | Aᵢ), que describen cómo se comporta cada causa, obtiene P(Aₖ | B), qué tan probable es cada causa sabiendo que se observó B. Actualiza la probabilidad a priori P(Aₖ) y da la a posteriori P(Aₖ | B).
- **Grilla:**
  - (2 p.) Define a priori (antes de observar, con información previa) y a posteriori (actualizada después de observar un resultado), con un ejemplo de cada una.
  - (2 p.) Enuncia Bayes con la hipótesis de partición (excluyentes de a pares, unión igual a S) y P(B) > 0. Sin la partición, suma la mitad.
  - (4 p.) Demuestra: definición de condicional, regla del producto en el numerador y probabilidad total en el denominador, justificando que los B ∩ Aᵢ son excluyentes.
  - (2 p.) Interpreta: Bayes actualiza la a priori P(Aₖ) y da la a posteriori P(Aₖ | B). Confundir P(Aₖ | B) con P(B | Aₖ) anula estos puntos.
- *Fuente: Banco 2.6 y 2.9 · Autoevaluación 37*

**3. ★ *(inventada)*** Un sistema tiene una componente A conectada en serie con un bloque formado por dos componentes B y C en paralelo. Las probabilidades de que cada componente funcione son 0,90 (A), 0,80 (B) y 0,80 (C). a) Calcule la probabilidad de que el sistema funcione. b) ¿Realizó algún supuesto? c) Compare la confiabilidad del bloque en paralelo con la de cada una de sus componentes, y la del sistema con la de A. Justifique.

- **Respuesta modelo:** **Sucesos.** A, B, C: la componente correspondiente funciona. P(A) = 0,90; P(B) = P(C) = 0,80.

**b) Supuesto.** Las componentes funcionan en forma independiente: la falla de una no influye en las otras. Sin este supuesto no se pueden multiplicar las probabilidades; habría que usar la regla del producto general, P(A ∩ B) = P(A)·P(B | A), y conocer las condicionales.

**a) Bloque en paralelo.** Funciona si funciona al menos una: P(B ∪ C) = 1 − P(B̄ ∩ C̄) = 1 − P(B̄)·P(C̄) = 1 − 0,20 · 0,20 = 0,96. Se usa De Morgan y que, si B y C son independientes, también lo son sus complementos.

**Sistema.** A está en serie con el bloque, así que el sistema funciona si funcionan A y el bloque: P(sistema) = P(A)·P(B ∪ C) = 0,90 · 0,96 = 0,864.
La probabilidad de que el sistema funcione es 0,864.

**c)** El bloque en paralelo tiene confiabilidad 0,96, mayor que la de cada componente (0,80), porque para que falle tienen que fallar las dos. En serie pasa lo contrario: el sistema (0,864) es menos confiable que A sola (0,90), porque basta que falle una parte para que falle todo.
- **Grilla:**
  - (3 p.) Paralelo con unión y complemento: P(B ∪ C) = 1 − 0,20 · 0,20 = 0,96. Usar la intersección para el paralelo (0,80 · 0,80) anula estos puntos.
  - (2 p.) Serie con producto: 0,90 · 0,96 = 0,864, con la conclusión en palabras ("la probabilidad de que el sistema funcione es 0,864").
  - (3 p.) Nombra el supuesto de independencia entre componentes y explica que sin él no se puede multiplicar (habría que conocer las condicionales).
  - (2 p.) Compara: el paralelo sube la confiabilidad (0,96 > 0,80) y la serie la baja (0,864 < 0,90), con la razón (en paralelo tienen que fallar todas; en serie basta una).
- *Fuente: Inventada (variante de Banco 2.11 y 2.17)*

**4. ★** Compare la definición clásica (Laplace) y la frecuencial de probabilidad: en qué se basa cada una y cuándo se puede usar. Luego responda: a) en un enunciado se lee "el 5 % de las piezas que produce la máquina es defectuosa": ¿cómo cree que se determinó ese porcentaje? b) ¿Es cierto que, con el enfoque frecuencial, la estimación se hace más precisa a medida que aumentan las observaciones?

- **Respuesta modelo:** **Clásica (Laplace).** Si el espacio muestral es finito y sus resultados son **igualmente posibles**, P(A) = casos favorables / casos posibles. Se asigna a priori, sin hacer la experiencia. Es restrictiva: no sirve si los resultados no son equiprobables.

**Frecuencial.** P(A) es el valor al que tiende la frecuencia relativa n(A)/n cuando la experiencia se repite un número muy grande de veces en las mismas condiciones. Sirve aunque los resultados no sean equiprobables, pero exige repetir la experiencia y lo que se obtiene es una estimación.

Las propiedades de la frecuencia relativa pasan a la probabilidad: 0 ≤ P(A) ≤ 1, P(S) = 1 y, si A y B son excluyentes, P(A ∪ B) = P(A) + P(B).

**a)** Por el enfoque frecuencial: se observó un número grande de piezas y el 5 % resultó defectuosa. Esa frecuencia relativa se usa como estimación de la probabilidad de que una pieza sea defectuosa. No puede ser clásica, porque "defectuosa" y "buena" no son igualmente posibles.

**b)** Verdadero. La probabilidad es el valor al que tiende la frecuencia relativa: a medida que n crece, n(A)/n se estabiliza alrededor de P(A), así que la estimación es cada vez más precisa.
- **Grilla:**
  - (3 p.) Clásica: casos favorables/casos posibles, con resultados finitos e igualmente posibles; se asigna a priori. Omitir la condición de equiprobabilidad resta 2 puntos.
  - (3 p.) Frecuencial: valor al que tiende la frecuencia relativa n(A)/n al repetir muchas veces la experiencia; sirve sin equiprobabilidad, pero da una estimación.
  - (2 p.) a) Identifica el enfoque frecuencial (proporción observada en muchas piezas) y justifica por qué no puede ser clásica.
  - (2 p.) b) Verdadero, justificando que la frecuencia relativa se estabiliza alrededor de P(A) cuando n crece. Sin justificación no suma.
- *Fuente: Banco 2.7 y 2.14*

## Unidad 3: Variables aleatorias y modelos

### Verdadero o falso

**1. ★★** V o F (justifique): Si el número de buques que llegan a una refinería sigue una ley de Poisson a razón de 2 buques por día, el tiempo entre dos llegadas consecutivas es exponencial con media 2 días.

- **Respuesta:** Falso. Falsa. Si la cantidad de llegadas en t días es Po(λt) con λ = 2 buques por día, el tiempo entre llegadas es Exp(λ) con el **mismo** λ = 2 por día. Su media es 1/λ = 1/2 día, o sea 12 horas, no 2 días. El error es confundir la tasa λ (eventos por unidad de tiempo) con el tiempo medio entre eventos (1/λ).
- *Fuente: Banco 3.6 · Autoevaluación 20a*

**2.** V o F (justifique): Si E(X) = 3, el valor de X con mayor probabilidad de ocurrir es el 3.

- **Respuesta:** Falso. Falsa: confunde la **esperanza** con la **moda**. E(X) es un promedio ponderado de los valores y no tiene por qué ser el más probable, ni siquiera un valor posible. Ejemplo: si X vale 0 o 6 con probabilidad 1/2 cada uno, E(X) = 3 pero P(X = 3) = 0. El valor más probable es la moda, que coincide con la media sólo en distribuciones simétricas y unimodales.
- *Fuente: Banco 3.3 · Autoevaluación 38*

**3. ★★** El tiempo T (en minutos) que una persona tarda en ir de su casa al trabajo es U[60; 80].  
V o F (justifique): Lo más probable es que tarde 70 minutos.

- **Respuesta:** Falso. Falsa. En la uniforme la densidad es constante, f(t) = 1/20 en [60; 80], así que ningún valor es más probable que otro: intervalos de igual amplitud tienen igual probabilidad. Además, por ser continua, P(T = 70) = 0. Lo que sí vale es que 70 es la media y la mediana: P(T < 70) = 10/20 = 0,5.
- *Fuente: Banco 3.8 · Autoevaluación 36b*

**4. ★** V o F (justifique): Si X ~ N(μ; σ), entonces −X ~ N(−μ; σ).

- **Respuesta:** Verdadero. Verdadera. Una transformación lineal aX + b de una normal sigue siendo normal. Con a = −1: E(−X) = −μ y V(−X) = (−1)²·V(X) = σ², así que el desvío sigue siendo σ (no −σ: un desvío nunca es negativo). Por eso −X ~ N(−μ; σ).
- *Fuente: Banco 3.9 · Autoevaluación 33f*

**5.** Sea F_X la función de distribución acumulada de la variable aleatoria **continua** X.  
V o F (justifique): Si F_X(a) = 0,75, entonces P(X > a) = 0,25.

- **Respuesta:** Verdadero. Verdadera. Por definición F_X(a) = P(X ≤ a). El suceso X > a es el complemento de X ≤ a, así que P(X > a) = 1 − F_X(a) = 1 − 0,75 = 0,25. Al ser continua, P(X = a) = 0 y da lo mismo usar ≤ o <.
- *Fuente: Banco 3.11 · Autoevaluación 33a*

**6. ★** V o F (justifique): Si se suman variables aleatorias independientes con distribución exponencial, se obtiene otra exponencial.

- **Respuesta:** Falso. Falsa. La exponencial **no** tiene propiedad reproductiva: la suma de n exponenciales independientes con el mismo λ tiene otra distribución (Gamma o Erlang), que ya no es máxima en 0 ni decreciente. Sí son reproductivas la normal y la Poisson. Con n grande, la suma se puede aproximar por una normal gracias al TCL.
- *Fuente: Banco 3.10 · Fundamentos de exámenes 14a*

**7. ★ *(inventada)*** La duración (en horas) de una lámpara LED es exponencial con media 1000 h.  
V o F (justifique): Una lámpara que ya lleva 800 h encendida tiene menor probabilidad de durar 300 h más que una lámpara nueva.

- **Respuesta:** Falso. Falsa. La exponencial no tiene memoria: P(T > 800 + 300 | T > 800) = e^(−λ·1100)/e^(−λ·800) = e^(−λ·300) = P(T > 300). Con λ = 1/1000 por hora, las dos probabilidades valen e^(−0,3) ≈ 0,7408. Lo que la lámpara ya funcionó no cambia la probabilidad de lo que le falta: “no envejece”.
- *Fuente: Inventada (Banco 3.10)*

**8. ★ *(inventada)*** A una central llegan llamadas según un proceso de Poisson con un promedio de 6 por hora.  
V o F (justifique): La cantidad de llamadas en 20 minutos es Po(2), y la probabilidad de que en 20 minutos no llegue ninguna es aproximadamente 0,135.

- **Respuesta:** Verdadero. Verdadera. En un proceso de Poisson el parámetro es proporcional a la longitud del intervalo: X_t ~ Po(λt) con λ = 6 por hora y t = 1/3 h, así que λt = 2. Entonces P(X = 0) = e^(−2) ≈ 0,1353. El error típico es usar λ = 6 sin escalarlo al intervalo pedido.
- *Fuente: Inventada (Banco 3.7)*

**9. ★ *(inventada)*** De una caja de 20 piezas, de las cuales 4 son defectuosas, se extraen 5 al azar **sin reposición**.  
V o F (justifique): La cantidad X de piezas defectuosas en la muestra es Bi(5; 0,2).

- **Respuesta:** Falso. Falsa. Al extraer sin reposición de una población finita, cada extracción cambia la composición de lo que queda: la probabilidad de defectuosa no es constante y los ensayos no son independientes. X es **hipergeométrica** con N = 20, D = 4, n = 5: E(X) = n·D/N = 1 y V(X) = n·π(1−π)·(N−n)/(N−1) = 5·0,2·0,8·15/19 ≈ 0,632 (la binomial daría 0,8). La binomial sólo aproxima bien si n/N < 0,05, y acá n/N = 0,25.
- *Fuente: Inventada (Banco 3.5)*

### Opción múltiple

**1. ★★ *(inventada)*** ¿En cuál de estas situaciones la variable **no** tiene distribución binomial?

   A) Cantidad de veces que sale 6 al tirar 12 veces un dado equilibrado.
   B) Cantidad de defectuosas al sacar 6 piezas sin reposición de una caja de 15 que tiene 3 defectuosas.
   C) Cantidad de interruptores, de 10 independientes, que encienden debajo de 59,5 °C si cada uno lo hace con probabilidad 0,25.
   D) Cantidad de personas, de 50 elegidas al azar en una ciudad grande, que prefieren una marca que elige el 20 % de la población.

- **Respuesta:** B. Al sacar 6 de 15 sin reposición, la probabilidad de defectuosa cambia en cada extracción (3/15 en la primera, después 2/14 o 3/14) y los resultados dependen entre sí: fallan “π constante” e “independencia”. Es hipergeométrica (N = 15, D = 3, n = 6), y con n/N = 0,4 la binomial no la aproxima. Las hipótesis binomiales son: n ensayos fijos, dos resultados posibles, π constante e independencia.
- *Fuente: Inventada (Banco 3.4 y 3.5)*

**2. ★★ *(inventada)*** Las fallas de un servidor ocurren según un proceso de Poisson con un promedio de 4 fallas por día. ¿Qué distribución tiene el tiempo T entre dos fallas consecutivas?

   A) T ~ Exp(λ = 4 por día), con media 4 días.
   B) T ~ Po(4), porque sale del mismo proceso.
   C) T ~ Exp(λ = 4 por día), con media 6 horas.
   D) T ~ Exp(λ = 1/4 por día), con media 4 días.

- **Respuesta:** C. Si la cantidad de fallas en t días es Po(λt) con λ = 4 por día, el tiempo entre fallas es exponencial con el **mismo** λ, porque P(T > t) = P(ninguna falla en (0; t)) = e^(−4t). Su media es 1/λ = 0,25 día = 6 horas.
- *Fuente: Inventada (Banco 3.6)*

**3. ★** X e Y se distribuyen normalmente con media 0 y se sabe que P(X ≥ 2) = P(Y ≥ 3). Sin hacer cuentas, ¿qué se puede afirmar?

   A) X tiene mayor varianza, porque su cola empieza antes.
   B) Tienen igual varianza, porque las dos tienen media 0.
   C) Y tiene mayor varianza: σ_Y = 1,5·σ_X.
   D) Y tiene mayor varianza: V(Y) = 1,5·V(X).
   E) No se puede decidir sin conocer σ_X o σ_Y.

- **Respuesta:** C. Si las colas tienen igual probabilidad, los valores estandarizados son iguales: 2/σ_X = 3/σ_Y, entonces σ_Y = 1,5·σ_X y V(Y) = 2,25·V(X). Y necesita llegar a 3 para dejar a su derecha la misma probabilidad que X deja a partir de 2: está más dispersa.
- *Fuente: Banco 3.9 · Autoevaluación 7 · Fundamentos de exámenes 4*

**4. ★** El número de fallas por hora de un instrumento es Poisson con media 0,02. Sin hacer cuentas, ¿cuál es el valor de la variable con mayor probabilidad?

   A) 0, porque con λ < 1 las probabilidades decrecen desde 0.
   B) 1, porque es el primer valor con alguna falla.
   C) 0,02, porque es la media de la distribución.
   D) Ninguno: en una Poisson todos son equiprobables.

- **Respuesta:** A. En la Poisson, P(X = k+1)/P(X = k) = λ/(k+1). Con λ = 0,02 ese cociente es menor que 1 para todo k, así que las probabilidades decrecen desde k = 0 y la moda es 0. De hecho, P(X = 0) = e^(−0,02) ≈ 0,980.
- *Fuente: Banco 3.7 · Autoevaluación 46*

**5. ★★** ¿Qué significa que una variable aleatoria X se distribuya uniformemente en el intervalo [40; 60]?

   A) Cada valor entre 40 y 60 tiene probabilidad 1/20 de ocurrir.
   B) Los valores cercanos a 50 son los más probables, por ser el centro.
   C) X toma sólo los enteros 40, 41, …, 60, todos igual de probables.
   D) La densidad vale 1/20 en [40; 60]: igual amplitud, igual probabilidad.

- **Respuesta:** D. X sólo toma valores en [40; 60] y su densidad es constante, f(x) = 1/(60 − 40) = 1/20. La probabilidad de un intervalo dentro del recorrido es su amplitud sobre 20, sin importar dónde esté: P(40 < X < 45) = P(52 < X < 57) = 0,25. E(X) = 50 coincide con la mediana y V(X) = 20²/12 ≈ 33,3.
- *Fuente: Banco 3.8 · Autoevaluación 16*

**6.** X: cantidad de piezas defectuosas en una muestra de 10 extraída de un lote grande que tiene 1 % de defectuosas. Sin hacer cálculos, ¿cuál afirmación es verdadera?

   A) P(0 ≤ X ≤ 1) ≤ 0,10
   B) P(0 ≤ X ≤ 1) ≈ 0,50, porque X es simétrica
   C) No se puede decidir sin calcular la binomial
   D) P(0 ≤ X ≤ 1) ≥ 0,90

- **Respuesta:** D. X ~ Bi(10; 0,01), ya que el lote es grande (π ≈ 0,01 constante e independencia). E(X) = 0,1: con 1 % de defectuosas en 10 piezas lo esperable es que no aparezca ninguna o, a lo sumo, una. Por eso P(0 ≤ X ≤ 1) es casi 1 (vale 0,9957).
- *Fuente: Banco 3.12 · Autoevaluación 43*

**7. ★ *(inventada)*** ¿Cuál de estas funciones es una función de densidad válida? (Fuera del intervalo indicado vale 0.)

   A) f(x) = 0,5 para 0 < x < 1
   B) f(x) = x para 0 < x < 1
   C) f(x) = 1 − x para 0 < x < 2
   D) f(x) = 2 para 0 < x < 0,5

- **Respuesta:** D. Una densidad tiene que cumplir f(x) ≥ 0 y área total 1. f(x) = 2 en (0; 0,5) es no negativa y su área es 2·0,5 = 1. Que valga 2 no es problema: f(x) no es una probabilidad (las probabilidades son áreas bajo la curva), así que puede superar 1.
- *Fuente: Inventada (Banco 3.2)*

**8. ★** T ~ Exp(λ). ¿Cuánto vale P(T < E(T))?

   A) 0,5, porque en la exponencial media y mediana coinciden.
   B) 1 − e^(−1) ≈ 0,632, para cualquier valor de λ.
   C) e^(−1) ≈ 0,368, para cualquier valor de λ.
   D) Depende de λ: no se puede dar un número.

- **Respuesta:** B. E(T) = 1/λ y P(T < t) = 1 − e^(−λt). Reemplazando, P(T < 1/λ) = 1 − e^(−1) ≈ 0,632 sin importar λ. Que más de la mitad de los valores quede por debajo de la media es coherente con la asimetría a derecha de la exponencial (media > mediana).
- *Fuente: Banco 3.10*

### Selección múltiple

**1. ★** X ~ N(100; 10). Sin hacer cálculos ni usar tablas, marcá **todas** las afirmaciones verdaderas.

   A) P(90 < X < 110) = P(100 < X < 120)
   B) P(90 < X < 110) = P(X < 110) − P(X < 90)
   C) P(90 < X < 100) > P(140 < X < 200)
   D) P(X > 120) = P(X < 80)
   E) P(X ≤ 110) > P(X < 110), porque incluye al 110

- **Respuesta:** B, C, D. b) Es la definición: P(90 < X < 110) = F(110) − F(90), y por ser continua da igual < o ≤. c) El primer intervalo va de −1σ a la media (≈ 0,34); el segundo empieza a 4 desvíos de la media (≈ 0,00003). d) Por simetría respecto de μ = 100, las colas a 2σ de cada lado son iguales. a) es falsa: en la normal la probabilidad de un intervalo depende de dónde está respecto de μ, no sólo de su amplitud.
- *Fuente: Banco 3.9 · Autoevaluación 41 (d y e agregadas)*

### Desarrollo

**1. ★★** a) Enuncie las hipótesis que permiten obtener la función de probabilidad puntual del modelo binomial.  
b) Sea X ~ Bi(n = 100; π = 0,30). Calcule E(X) y V(X) e interprete los valores obtenidos.  
c) Explique por qué se puede usar la distribución normal para calcular P(X ≤ 40).

- **Respuesta modelo:** a) X = cantidad de éxitos en n ensayos es Bi(n; π) si:
1. se realizan n ensayos, con n fijo;
2. cada ensayo tiene dos resultados posibles: éxito (A) o fracaso (Ā);
3. la probabilidad de éxito π = P(A) es constante en todos los ensayos;
4. los ensayos son independientes entre sí.
Entonces R_X = {0, 1, …, n} y P(X = k) = C(n; k)·π^k·(1 − π)^(n−k).

b) E(X) = nπ = 100·0,30 = 30: en promedio, de cada 100 ensayos hay 30 éxitos. V(X) = nπ(1 − π) = 100·0,30·0,70 = 21, así que σ = √21 ≈ 4,58: la cantidad de éxitos fluctúa típicamente unos 4 o 5 alrededor de 30.

c) X es la suma de 100 variables de Bernoulli independientes e idénticamente distribuidas (Xᵢ = 1 si el ensayo i es éxito y 0 si no), cada una con E(Xᵢ) = π y V(Xᵢ) = π(1 − π). Por el Teorema Central del Límite, con n grande esa suma es aproximadamente normal: X ≈ N(30; 4,58). El criterio práctico nπ ≥ 5 y n(1 − π) ≥ 5 se cumple (30 y 70).
- **Grilla:**
  - (4 p.) Las cuatro hipótesis: n fijo, dos resultados, π constante, independencia (1 punto cada una). Poner “población normal” o “n ≥ 30” como hipótesis binomial resta 1 punto.
  - (1 p.) Recorrido {0, …, n} y fórmula de P(X = k).
  - (2 p.) E(X) = 30 y V(X) = 21 bien calculados, con interpretación en palabras (no sólo el número).
  - (3 p.) Justifica la normal porque X es suma de n Bernoulli independientes y aplica el TCL, con N(30; 4,58) usando el desvío. Escribir N(30; 21) resta 1 punto.
- *Fuente: Banco 3.4 · Autoevaluación 6*

**2. ★★** Presente una situación que vincule la distribución exponencial con la distribución de Poisson y explique en qué consiste esa vinculación. ¿Qué tienen en común sus parámetros?

- **Respuesta modelo:** Situación: los clientes llegan a una caja al azar, según un proceso de Poisson, con un promedio de λ = 3 clientes por hora.
• X_t: cantidad de clientes que llegan en un intervalo de t horas. X_t ~ Po(λt) = Po(3t).
• T: tiempo (en horas) hasta la próxima llegada, contado desde un instante cualquiera o desde una llegada. T ~ Exp(λ = 3 por hora).

Vinculación: que el tiempo hasta la próxima llegada supere t es lo mismo que en el intervalo (0; t) no llegue ningún cliente:
P(T > t) = P(X_t = 0) = e^(−λt)·(λt)⁰/0! = e^(−λt).
Entonces F_T(t) = P(T ≤ t) = 1 − e^(−λt), que es la acumulada de la exponencial.

Parámetros: es el **mismo λ** en las dos, medido en la misma unidad de tiempo. En la Poisson, λ es la cantidad media de eventos por unidad de tiempo; en la exponencial, 1/λ es el tiempo medio entre eventos. En el ejemplo, E(T) = 1/3 h = 20 minutos.
- **Grilla:**
  - (2 p.) Plantea una situación concreta, con λ y su unidad (eventos por unidad de tiempo).
  - (2 p.) Define con palabras las dos variables: X_t, cantidad de eventos en t, ~ Po(λt); T, tiempo hasta o entre eventos, ~ Exp(λ).
  - (4 p.) Muestra la vinculación P(T > t) = P(X_t = 0) = e^(−λt) y deduce la acumulada de T. Sin esta igualdad no suma.
  - (2 p.) Dice que el λ es el mismo (en la misma unidad de tiempo) y que E(T) = 1/λ. Afirmar que la media de T es λ anula estos puntos.
- *Fuente: Banco 3.6 · Autoevaluación 18 · Fundamentos de exámenes 1*

**3. ★★** a) Explique qué significa que la variable T: temperatura (en °C) de encendido de un interruptor con control termostático se distribuya uniformemente en el intervalo [59; 61].  
b) Se usan en forma independiente 10 de esos interruptores. ¿Cuál es la distribución, la esperanza y la varianza de X: cantidad de interruptores, de los 10, que encienden a una temperatura inferior a 59,5 °C? Justifique.

- **Respuesta modelo:** a) T sólo toma valores entre 59 y 61 °C y su densidad es constante en ese intervalo: f(t) = 1/(61 − 59) = 1/2. Por eso intervalos de igual amplitud dentro de [59; 61] tienen la misma probabilidad, sin importar dónde estén: ninguna temperatura es más probable que otra, y P(T = t) = 0 para cada valor puntual. E(T) = (59 + 61)/2 = 60 °C, que coincide con la mediana, y V(T) = (61 − 59)²/12 = 1/3 °C².

b) Para cada interruptor, el éxito es “enciende por debajo de 59,5 °C”, con π = P(T < 59,5) = (59,5 − 59)/2 = 0,25.
X ~ Bi(n = 10; π = 0,25), ya que: hay 10 ensayos (n fijo); cada interruptor enciende o no por debajo de 59,5 °C (dos resultados); π = 0,25 es la misma para todos, porque todos tienen la misma distribución de T; y funcionan en forma independiente.
E(X) = nπ = 10·0,25 = 2,5 interruptores. V(X) = nπ(1 − π) = 10·0,25·0,75 = 1,875.
- **Grilla:**
  - (3 p.) a) Densidad constante 1/2 en [59; 61] e interpretación: igual amplitud ⇒ igual probabilidad, ningún valor más probable. Decir que cada temperatura tiene probabilidad 1/2 resta 2 puntos.
  - (2 p.) Calcula π = P(T < 59,5) = 0,5/2 = 0,25 como área bajo la densidad.
  - (3 p.) X ~ Bi(10; 0,25) con las cuatro hipótesis justificadas en el contexto (n = 10 fijo, dos resultados, π constante, independencia).
  - (2 p.) E(X) = 2,5 y V(X) = 1,875.
- *Fuente: Banco 3.8 · Fundamentos de exámenes 7*

**4. ★** Sea X una variable aleatoria continua. Explique qué significa que f(x) sea su función de densidad de probabilidad. Defina e interprete E(X) y V(X), y explique por qué la varianza puede expresarse como una esperanza.

- **Respuesta modelo:** f(x) es la función de densidad de X si:
1. f(x) ≥ 0 para todo x;
2. el área total bajo f es 1: ∫ f(x) dx sobre toda la recta = 1;
3. P(a < X < b) = ∫ₐᵇ f(x) dx: las probabilidades son áreas bajo la curva.
Consecuencias: P(X = a) = 0 para cualquier valor puntual (da igual < o ≤), y f(x) no es una probabilidad: puede valer más que 1.

E(X) = ∫ x·f(x) dx es el promedio poblacional de X, el “centro de gravedad” de la distribución.
V(X) = ∫ (x − μ)²·f(x) dx mide la dispersión de los valores alrededor de μ. Su unidad es la de X al cuadrado; por eso se interpreta su raíz, el desvío σ. Para calcularla conviene V(X) = E(X²) − μ².

La varianza es una esperanza porque V(X) = E[(X − μ)²]: es el promedio poblacional de los desvíos cuadráticos respecto de la media. E(X) y V(X) son parámetros: describen a la población, no a una muestra.
- **Grilla:**
  - (3 p.) Las tres condiciones de la densidad: no negativa, área total 1, probabilidad = área.
  - (1 p.) P(X = a) = 0 y f(x) puede ser mayor que 1. Decir que f(x) es la probabilidad de que X valga x anula este punto.
  - (2 p.) Definición integral de E(X) e interpretación como media o centro de la distribución.
  - (2 p.) Definición de V(X) e interpretación como dispersión alrededor de μ.
  - (2 p.) V(X) = E[(X − μ)²]: promedio de los desvíos al cuadrado respecto de la media.
- *Fuente: Banco 3.1 y 3.2 · Autoevaluación 26 · Fundamentos de exámenes 13*

## Unidad 4: Conjuntas, sumas y TCL

### Verdadero o falso

**1. ★★★** V o F (justifique): V(−X) = −V(X).

- **Respuesta:** Falso. Falsa. V(aX) = a²·V(X); con a = −1, V(−X) = (−1)²·V(X) = V(X). Además una varianza nunca es negativa, así que −V(X) sólo podría valer si V(X) = 0. Cambiar el signo refleja los valores, pero no cambia su dispersión.
- *Fuente: Banco 4.1 · Autoevaluación 33g*

**2. ★★★** V o F (justifique): Si a > 0, entonces V(X + a) > V(X).

- **Respuesta:** Falso. Falsa. V(X + a) = V(X) para cualquier constante a. Sumar una constante traslada todos los valores y la media (E(X + a) = E(X) + a), pero no cambia cuánto se alejan de la media, así que la dispersión es la misma.
- *Fuente: Final 01/12/2020 · Banco 4.1*

**3.** V o F (justifique): Si el coeficiente de correlación entre dos variables aleatorias es igual a 1, entonces existe entre ellas una relación lineal con pendiente igual a 1.

- **Respuesta:** Falso. Falsa. ρ = 1 indica una relación lineal exacta y creciente, Y = aX + b con a > 0, pero la pendiente a puede ser cualquier número positivo. Por ejemplo, Y = 5X también tiene ρ = 1. ρ mide la intensidad de la relación lineal, no su pendiente.
- *Fuente: Banco 4.3 · Autoevaluación 20c*

**4. ★★★ *(inventada)*** X e Y son independientes, con V(X) = 16 y V(Y) = 9.  
V o F (justifique): X + Y y X − Y tienen el mismo desvío estándar, igual a 5.

- **Respuesta:** Verdadero. Verdadera. Por independencia, V(X + Y) = 16 + 9 = 25 y V(X − Y) = 1²·16 + (−1)²·9 = 25, así que las dos tienen σ = 5. Las varianzas se suman también en la resta, porque el coeficiente −1 aparece al cuadrado. Los desvíos no se suman ni se restan (4 + 3 o 4 − 3): siempre se pasa por las varianzas y después se saca la raíz.
- *Fuente: Inventada (Banco 4.1)*

**5.** V o F (justifique): Si X e Y son variables aleatorias independientes, entonces Cov(X, Y) = 0.

- **Respuesta:** Verdadero. Verdadera. Si X e Y son independientes, E(XY) = E(X)·E(Y), y entonces Cov(X, Y) = E(XY) − E(X)·E(Y) = 0 (y también ρ = 0). Ojo: la recíproca no vale, porque una covarianza nula sólo descarta una relación lineal.
- *Fuente: Banco 4.3*

**6. ★★★ *(inventada)*** X₁ ~ N(12; 1,5) y X₂ ~ N(8; 2) son independientes.  
V o F (justifique): No se puede asegurar que X₁ + X₂ sea normal, porque el TCL exige sumar por lo menos 30 variables.

- **Respuesta:** Falso. Falsa. Acá no hace falta el TCL: por la **propiedad reproductiva** de la normal, la suma de normales independientes es normal exacta para cualquier cantidad de sumandos, aunque sean 2. X₁ + X₂ ~ N(12 + 8; √(1,5² + 2²)) = N(20; 2,5). El TCL se usa cuando los sumandos tienen otra distribución, o una desconocida, y da una normal aproximada.
- *Fuente: Inventada (Banco 4.4)*

### Opción múltiple

**1. ★★★** X₁ y X₂ son variables aleatorias independientes y se define Y = X₁ − X₂. ¿Cuál de las siguientes afirmaciones es correcta?

   A) V(Y) = V(X₁) − V(X₂)
   B) σ_Y = σ_X₁ + σ_X₂
   C) E(Y) = E(X₁) − E(X₂)
   D) Y tiene la misma distribución que X₁ y X₂, sea cual sea esa distribución

- **Respuesta:** C. La esperanza es lineal y vale siempre, haya o no independencia: E(X₁ − X₂) = E(X₁) − E(X₂). Para la varianza, con independencia, V(Y) = V(X₁) + V(X₂), y recién después σ_Y = √V(Y).
- *Fuente: Final 15/12/2020 · Banco 4.1*

**2. ★** Sea Y = 2X + 10, con E(X) = 4 y V(X) = 1. ¿Qué se puede obtener con estos datos?

   A) E(Y) = 18, V(Y) = 2 y ρ_XY = 1
   B) E(Y) = 18, V(Y) = 4 y ρ_XY = 1
   C) E(Y) = 18 y V(Y) = 4; ρ_XY no sale sin Cov(X, Y)
   D) E(Y) = 18, V(Y) = 4 y ρ_XY = 2 (la pendiente)

- **Respuesta:** B. Los datos alcanzan. E(Y) = 2·4 + 10 = 18 y V(Y) = 2²·1 = 4 (la constante 10 no dispersa). Como Y = 2X + 10 es una relación lineal exacta y creciente, ρ_XY = 1 sin más cálculos; si la pendiente fuera negativa, sería −1.
- *Fuente: Banco 4.2 · Autoevaluación 9 · Fundamentos de exámenes 6*

**3.** X toma los valores −1, 0 y 1, cada uno con probabilidad 1/3, e Y = X². ¿Qué se puede afirmar?

   A) Cov(X, Y) = 0, pero X e Y no son independientes.
   B) Cov(X, Y) = 0, así que X e Y son independientes.
   C) Cov(X, Y) > 0, porque Y crece cuando crece X.
   D) ρ_XY = 1, porque Y es una función de X.

- **Respuesta:** A. E(X) = 0 y E(XY) = E(X³) = (−1 + 0 + 1)/3 = 0, así que Cov(X, Y) = E(XY) − E(X)·E(Y) = 0. Pero no son independientes: P(Y = 0 | X = 0) = 1, mientras que P(Y = 0) = 1/3. Independencia ⇒ Cov = 0, pero la recíproca es falsa.
- *Fuente: Banco 4.3*

**4. ★★★ *(inventada)*** El tiempo para atender a un cliente tiene media 6 min y desvío 2 min, con distribución desconocida, y los tiempos de distintos clientes son independientes. Para el tiempo total S de atención de 36 clientes, ¿cuál es el planteo correcto?

   A) S ≈ N(216; 72) por el TCL, y P(S > 230) ≈ 0,42
   B) S ≈ N(216; 12) por el TCL, y P(S > 230) ≈ 0,12
   C) S ≈ N(216; 24) por el TCL, y P(S > 230) ≈ 0,28
   D) No se puede calcular, porque no se conoce la distribución

- **Respuesta:** B. E(S) = 36·6 = 216 min y, por independencia, V(S) = 36·2² = 144 min², así que σ_S = 12 min. Como n = 36 es grande y los tiempos son independientes, por el TCL S ≈ N(216; 12) aunque no se conozca la distribución de cada tiempo. P(S > 230) ≈ P(Z > 14/12 = 1,17) ≈ 0,12.
- *Fuente: Inventada (Banco 4.4)*

**5. ★** Por la puerta A de una tienda entran personas según un proceso de Poisson a razón de 3 por minuto, y por la puerta B a razón de 2 cada 30 segundos, en forma independiente. ¿Qué distribución tiene la cantidad total de personas que entran en 1 minuto?

   A) Po(5), sumando los dos promedios
   B) N(7; √7) exacta, por el TCL
   C) No es Poisson, porque los promedios son distintos
   D) Po(7), por la propiedad reproductiva de la Poisson

- **Respuesta:** D. Primero se lleva todo a 1 minuto: X_A ~ Po(3) y X_B ~ Po(4), porque el parámetro es proporcional a la longitud del intervalo (2 cada 30 s = 4 por minuto). Como son independientes, por la propiedad reproductiva de la Poisson, X_A + X_B ~ Po(3 + 4) = Po(7).
- *Fuente: Final 09/03/2021 (ej. 2a) · Banco 3.7*

### Selección múltiple

**1. ★★★** Sean X e Y variables aleatorias y a, b constantes. Marcá **todas** las propiedades que valen siempre, sin necesidad de suponer independencia.

   A) E(aX + b) = a·E(X) + b
   B) V(X + Y) = V(X) + V(Y)
   C) V(aX + b) = a²·V(X)
   D) σ(X + Y) = σ(X) + σ(Y)
   E) E(X + Y) = E(X) + E(Y)

- **Respuesta:** A, C, E. La esperanza es lineal: E(aX + b) = a·E(X) + b y E(X + Y) = E(X) + E(Y) valen siempre. V(aX + b) = a²·V(X) también vale siempre (la constante b no dispersa). Para sumas de variables, la varianza necesita independencia o covarianza nula: V(X ± Y) = V(X) + V(Y) ± 2·Cov(X, Y).
- *Fuente: Banco 4.1 · Autoevaluación 19 · Fundamentos de exámenes 3*

### Desarrollo

**1. ★★★** Enuncie el Teorema Central del Límite y muestre una aplicación del mismo. ¿En qué se diferencia de la propiedad reproductiva de la normal?

- **Respuesta modelo:** Enunciado: sean X₁, …, X_n variables aleatorias independientes, con medias μᵢ y varianzas σᵢ², con cualquier distribución (aun desconocida). Si n es suficientemente grande, la suma S = ΣXᵢ tiene distribución aproximadamente normal: S ≈ N(Σμᵢ; √(Σσᵢ²)). Si además son idénticamente distribuidas, S ≈ N(nμ; σ√n) y X̄ ≈ N(μ; σ/√n). Cuán grande debe ser n depende de la asimetría de los sumandos: con uniformes alcanza con unos 6; en la práctica se pide n ≥ 30.

Aplicación: el tiempo de atención de un cliente tiene media 4 min y desvío 3 min, con distribución desconocida, y los tiempos son independientes. El tiempo total para 40 clientes es S = X₁ + … + X₄₀, con E(S) = 40·4 = 160 min y V(S) = 40·9 = 360 min², así que σ_S ≈ 18,97 min. Por el TCL, S ≈ N(160; 18,97), y P(S > 180) ≈ P(Z > 1,05) ≈ 0,147: la probabilidad de que atender a los 40 clientes lleve más de 180 minutos es aproximadamente 0,147.

Diferencia: si los sumandos ya son normales e independientes, la suma es normal **exacta** para cualquier n, aunque sea 2 (propiedad reproductiva). El TCL vale para cualquier distribución, pero da una normal **aproximada** y exige n grande.
- **Grilla:**
  - (4 p.) Enunciado completo: variables independientes, cualquier distribución, n grande, suma (o media) aproximadamente normal, con sus parámetros Σμᵢ y √(Σσᵢ²) (o nμ y σ√n). Omitir la independencia o el “n grande” resta 1 punto cada uno.
  - (3 p.) Aplicación con la variable de una unidad y la suma definidas, E(S) y V(S) bien propagados (V(S) = n·σ², no n²·σ² ni n·σ como desvío) y la normal escrita con el desvío.
  - (1 p.) Aclara que el resultado del TCL es aproximado.
  - (2 p.) Distingue la propiedad reproductiva (sumandos normales ⇒ suma normal exacta, cualquier n) del TCL. Justificar con TCL una suma de normales, o aplicar el TCL con n chico, anula estos puntos.
- *Fuente: Banco 4.4 · Autoevaluación 23 · Final 24/08/2021*

**2.** Para un tipo de troqueladora, el tiempo hasta la falla X tiene E(X) = 56 h y V(X) = 16 h². El tiempo de reparación Y tiene E(Y) = 5 h y V(Y) = 4 h². X e Y son independientes y **no se conoce la distribución de X**. Explique por qué es “poco probable” que X + Y (tiempo total de un ciclo de trabajo y reparación) supere 80 horas.

- **Respuesta modelo:** 1) E(X + Y) = E(X) + E(Y) = 56 + 5 = 61 h.
2) Por independencia, V(X + Y) = V(X) + V(Y) = 16 + 4 = 20 h², así que σ = √20 ≈ 4,47 h.
3) 80 h está a 80 − 61 = 19 h de la media, es decir, a k = 19/4,47 ≈ 4,25 desvíos.
4) Como no se conoce la distribución (y con sólo dos sumandos tampoco se puede usar el TCL), no se puede usar la normal. Sí se puede usar la desigualdad de Chebyshev, que vale para cualquier distribución: P(|X + Y − 61| ≥ kσ) ≤ 1/k².
P(X + Y > 80) ≤ P(|X + Y − 61| ≥ 19) ≤ 1/4,25² = 20/361 ≈ 0,055.

Conclusión: la probabilidad de que un ciclo de trabajo y reparación dure más de 80 horas es, como mucho, del 5,5 %, sin suponer nada sobre la forma de la distribución. Por eso es poco probable.
- **Grilla:**
  - (2 p.) E(X + Y) = 61 h.
  - (2 p.) V(X + Y) = 20 h² por independencia, y σ = √20 ≈ 4,47 h. Sumar desvíos (4 + 2 = 6) anula estos puntos.
  - (4 p.) Usa Chebyshev (no la normal ni el TCL, porque la distribución es desconocida y son sólo dos sumandos) con k ≈ 4,25 y cota 1/k² ≈ 0,055. Usar la normal sin justificarla anula estos puntos.
  - (2 p.) Conclusión en palabras y en contexto: el ciclo supera las 80 h con probabilidad a lo sumo 0,055.
- *Fuente: Banco 4.6 · Autoevaluación 48*

**3.** Defina la covarianza y el coeficiente de correlación entre dos variables aleatorias. Explique qué significa que el coeficiente de correlación sea igual a 1. ¿Qué relación hay entre que X e Y sean independientes y que su covarianza sea nula? ¿Vale en los dos sentidos? Justifique.

- **Respuesta modelo:** Covarianza: Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)] = E(XY) − μ_X·μ_Y. Su signo indica el sentido de la relación lineal (positiva: tienden a crecer juntas; negativa: cuando una crece, la otra tiende a bajar), pero su valor depende de las unidades.

Coeficiente de correlación: ρ = Cov(X, Y)/(σ_X·σ_Y). Es adimensional, cumple −1 ≤ ρ ≤ 1 y mide la intensidad de la relación **lineal**; ρ = 0 indica que no hay relación lineal.

ρ = 1 significa que Y = aX + b exactamente, con a > 0: todos los pares (x; y) caen sobre una recta creciente. La pendiente no tiene por qué ser 1 (Y = 5X también da ρ = 1). ρ = −1 es lo mismo con a < 0.

Independencia y covarianza: si X e Y son independientes, E(XY) = E(X)·E(Y) y por lo tanto Cov(X, Y) = 0. La recíproca no vale, porque Cov = 0 sólo descarta una relación lineal. Ejemplo: X toma −1, 0 y 1 con probabilidad 1/3 cada uno e Y = X². E(X) = 0 y E(XY) = E(X³) = 0, así que Cov = 0; pero Y depende totalmente de X: P(Y = 0 | X = 0) = 1 ≠ P(Y = 0) = 1/3.
- **Grilla:**
  - (2 p.) Definición de covarianza (cualquiera de las dos formas) y significado de su signo.
  - (2 p.) Definición de ρ dividiendo por σ_X·σ_Y, rango [−1; 1] y que mide relación lineal.
  - (2 p.) ρ = 1 ⇔ Y = aX + b exacta con a > 0. Decir que la pendiente es 1 anula estos puntos.
  - (2 p.) Independencia ⇒ Cov = 0, justificado con E(XY) = E(X)·E(Y).
  - (2 p.) La recíproca es falsa, con un contraejemplo o con el argumento de que Cov = 0 sólo descarta relación lineal. Afirmar que Cov = 0 implica independencia anula estos puntos.
- *Fuente: Banco 4.3 · Autoevaluación 24*

## Unidad 5: Muestreo e inferencia

### Verdadero o falso

**1. ★★★** La media muestral X̄ es un parámetro de la población, porque se usa para estimar μ.

- **Respuesta:** Falso. Falso. X̄ es un **estadístico**: se calcula con la muestra y cambia de una muestra a otra. Antes de tomar la muestra es una variable aleatoria con su propia distribución (la distribución muestral). El parámetro es μ, que es fijo aunque desconocido. Que X̄ sirva para estimar μ no la convierte en parámetro.
- *Fuente: Banco 5.1*

**2. ★★★** Si la población es normal, X̄ tiene distribución normal exacta para cualquier tamaño de muestra n.

- **Respuesta:** Verdadero. Verdadero. X̄ es una combinación lineal de n variables normales independientes y, por la **propiedad reproductiva** de la normal, X̄ ~ N(μ; σ/√n) exactamente, sin importar n. El TCL (n ≥ 30) sólo hace falta cuando la población no es normal o no se conoce su distribución.
- *Fuente: Banco 5.2 · Autoevaluación 11*

**3. ★★** El histograma construido a partir de una muestra de más de 100 observaciones tiende a una distribución normal.

- **Respuesta:** Falso. Falso. Al crecer la muestra, el histograma se parece cada vez más a la **distribución de la población** de la que salen los datos, sea cual sea: si la población es exponencial, el histograma sigue siendo asimétrico. Lo que se vuelve aproximadamente normal con n grande, por el TCL, es la distribución de la **media muestral**, no la de los datos individuales.
- *Fuente: Banco 5.17 · Fundamentos de exámenes 9a*

**4. ★★** La frecuencia relativa X/n es un estimador insesgado y convergente (consistente) de la probabilidad p = P(A).

- **Respuesta:** Verdadero. Verdadero. **Insesgado:** E(X/n) = E(X)/n = np/n = p. **Convergente:** V(X/n) = p(1 − p)/n, que tiende a 0 cuando n crece, así que la estimación se concentra alrededor de p. Además, para n grande, por el TCL X/n tiene distribución aproximadamente N(p; √(p(1 − p)/n)).
- *Fuente: Banco 5.3 · Fundamentos de exámenes 14d*

**5. ★★★** Se obtuvo el intervalo de confianza del 95 % (30; 36) para μ. Entonces la probabilidad de que μ esté entre 30 y 36 es 0,95.

- **Respuesta:** Falso. Falso. Una vez tomada la muestra, los extremos 30 y 36 son números y μ es una constante: ya no hay nada aleatorio, así que no se puede hablar de probabilidad. μ está o no está en (30; 36) y no lo sabemos. La probabilidad 0,95 corresponde al intervalo **aleatorio**, antes de tomar la muestra. Del intervalo numérico se dice que contiene a μ con una **confianza** del 95 %.
- *Fuente: Banco 5.4 · Teórico U5 p. 11*

**6. ★★★** Mientras mayor sea la amplitud de un intervalo de confianza, más precisión va a tener la estimación.

- **Respuesta:** Falso. Falso. Es al revés: la amplitud mide la **imprecisión**. Un intervalo más ancho deja más valores posibles para el parámetro, o sea más incertidumbre. Un intervalo más angosto es más preciso.
- *Fuente: Banco 5.5 · Fundamentos de exámenes 15a*

**7. ★★★** Al estimar la media de una población normal con desvío conocido y tamaño de muestra fijo, a mayor nivel de confianza le corresponde un menor error de estimación.

- **Respuesta:** Falso. Falso. La cota del error es e = z₁₋α/₂ · σ/√n. Si sube el nivel de confianza, sube el percentil z (por ejemplo de 1,645 a 1,96 a 2,576) y, con σ y n fijos, el error **aumenta**. Más confianza se paga con un intervalo más ancho.
- *Fuente: Banco 5.5 · Autoevaluación 33d · final 2020-12-01*

**8. ★★** Para un nivel de confianza fijo, el error de estimación de la media disminuye a medida que aumenta el tamaño de la muestra.

- **Respuesta:** Verdadero. Verdadero. En e = z · σ/√n, n está en el denominador dentro de una raíz: al aumentar n, el error baja. Como baja con √n, para reducir el error a la mitad hay que cuadruplicar n.
- *Fuente: Banco 5.5 · Fundamentos de exámenes 14c*

**9. ★** Si X ~ N(μ; σ), entonces (X̄ − 1,96 σ/√n; X̄ + 1,96 σ/√n) es un intervalo de confianza del 95 % para la media muestral.

- **Respuesta:** Falso. Falso. Un intervalo de confianza se construye para estimar un **parámetro desconocido**, en este caso la media poblacional μ. La media muestral es el centro del intervalo y se conoce al tomar la muestra: no tiene sentido estimarla. Lo correcto es: es un intervalo del 95 % **para μ**.
- *Fuente: Banco 5.8 · Autoevaluación 25*

**10. ★★** El consumo diario de un colectivo es X ~ N(100; 10) litros. Con una muestra se construye un intervalo de confianza del 98 % para la media. Entonces ese intervalo contiene al valor 100.

- **Respuesta:** Falso. Falso. El 98 % de los intervalos que se pueden construir así contiene a 100, pero uno en particular puede no contenerlo: el intervalo está centrado en el x̄ observado, que varía de muestra en muestra. La confianza es una propiedad del procedimiento, no una garantía sobre cada intervalo.
- *Fuente: Banco 5.7 · Fundamentos de exámenes 10c*

**11. ★★★** Si en una prueba de hipótesis no se rechaza H₀, entonces queda probado que H₀ es verdadera.

- **Respuesta:** Falso. Falso. No rechazar H₀ sólo significa que **no hay evidencia suficiente** en contra de H₀. Para afirmar H₀ habría que controlar la probabilidad de error de tipo II (β), y la prueba no la fija: sólo fija α. Por eso se dice “no se rechaza H₀” y nunca “se acepta H₀”. La conclusión no afirma ni Ha ni H₀.
- *Fuente: Banco 5.11*

**12. ★** Si el resultado de una prueba es significativo al 5 %, el p-valor es mayor que 0,05.

- **Respuesta:** Falso. Falso. El p-valor es la probabilidad, suponiendo cierta H₀, de obtener un resultado tan extremo o más que el observado. “Significativo al 5 %” quiere decir que se rechazó H₀ con α = 0,05, y eso pasa cuando el **p-valor ≤ 0,05**.
- *Fuente: Banco 5.14*

**13. ★★** Para inferir sobre σ² con el estadístico (n − 1)S²/σ² ~ χ²ₙ₋₁ alcanza con que la muestra sea grande (n ≥ 30), aunque la población no sea normal.

- **Respuesta:** Falso. Falso. (n − 1)S²/σ² ~ χ²ₙ₋₁ vale **sólo si la población es normal** (teórico U5). El TCL habla de sumas y promedios, no de S², así que una muestra grande no reemplaza el supuesto de normalidad. En el examen hay que escribir “suponiendo X normal”.
- *Fuente: Banco 5.16 · Teórico U5 p. 8*

**14. ★ *(inventada)*** Si una prueba bilateral rechaza H₀ con α = 0,01, entonces con los mismos datos también rechaza H₀ con α = 0,05.

- **Respuesta:** Verdadero. Verdadero. Con α = 0,05 la región de rechazo es más grande: los valores críticos quedan más cerca del centro (por ejemplo ±1,96 en lugar de ±2,576). Si el estadístico observado ya caía en la región chica, cae también en la grande. Al revés no vale: rechazar al 5 % no garantiza rechazar al 1 %.
- *Fuente: Inventada*

**15. ★ *(inventada)*** Con σ conocido, todas las muestras del mismo tamaño n dan intervalos de confianza del 95 % de la misma amplitud.

- **Respuesta:** Verdadero. Verdadero. La semiamplitud z₀,₉₇₅ · σ/√n no depende de la muestra: sólo de σ, n y el nivel. Lo que cambia de una muestra a otra es el **centro** x̄. Con σ desconocido, en cambio, la semiamplitud t · s/√n cambia con s.
- *Fuente: Inventada · Teórico U5 p. 11*

**16. ★ *(inventada)*** El error de tipo I consiste en no rechazar H₀ cuando H₀ es falsa.

- **Respuesta:** Falso. Falso. Eso es el error de **tipo II** (probabilidad β). El error de **tipo I** es rechazar H₀ cuando es verdadera, y su probabilidad máxima es α, el nivel de significación que se fija de antemano.
- *Fuente: Inventada · Banco 5.11*

### Opción múltiple

**1. ★★** Con una misma muestra de una población normal se construyeron tres intervalos de confianza para μ: I₁ = (30; 36), I₂ = (28; 38), I₃ = (31; 35). ¿Cuál se calculó con el **mayor** nivel de confianza?

   A) I₁, porque es el intervalo del medio
   B) I₂, porque es el más ancho
   C) I₃, porque es el más angosto y por lo tanto el más preciso
   D) No se puede saber sin conocer n y σ

- **Respuesta:** B. Los tres salen de la misma muestra: mismo centro (x̄ = 33), mismo n y mismo σ o s. Lo único que cambia es el percentil del nivel de confianza. A mayor confianza, mayor percentil y mayor amplitud: I₂ (amplitud 10) tiene el mayor nivel e I₃ (amplitud 4) el menor.
- *Fuente: Banco 5.6 · Autoevaluación 8*

**2. ★★** Al estimar μ de una población normal con σ conocido, ¿cómo se puede **disminuir la amplitud** del intervalo **manteniendo** el nivel de confianza?

   A) Aumentando el tamaño de la muestra
   B) Bajando el nivel de confianza
   C) Usando la t de Student en lugar de la normal
   D) Tomando otra muestra del mismo tamaño hasta que salga más angosto
   E) No se puede: la amplitud sólo depende del nivel de confianza

- **Respuesta:** A. La semiamplitud es e = z · σ/√n. Con el nivel fijo (z fijo) y σ dado por la población, lo único que se controla es n: al aumentarlo el error baja. Para reducirlo a la mitad hay que cuadruplicar n.
- *Fuente: Banco 5.5 · Autoevaluación 12*

**3. ★ *(inventada)*** Con σ conocido y una muestra de n = 16 se obtuvo una cota del error e. Si se quiere **reducir el error un 20 %** con el mismo nivel de confianza, ¿cuántas observaciones hacen falta?

   A) 20
   B) 25
   C) 32
   D) 13
   E) 64

- **Respuesta:** B. El nuevo error es 0,8 e. Como e = z σ/√n, se pide z σ/√n′ = 0,8 · z σ/√16, o sea √n′ = √16 / 0,8 = 5, y n′ = 25. En general n′ = n / 0,8² = n / 0,64.
- *Fuente: Inventada · tipo final 2021-08-24 c y 2021-11-16 b*

**4. ★ *(inventada)*** Una población normal tiene σ = 5. Con una muestra de n = 25 se obtuvo el intervalo (48,04; 51,96) para μ. ¿Cuál es la estimación puntual y el nivel de confianza?

   A) x̄ = 50 y 95 %
   B) x̄ = 50 y 90 %
   C) x̄ = 48,04 y 95 %
   D) x̄ = 50 y 99 %

- **Respuesta:** A. El centro es la estimación puntual: x̄ = (48,04 + 51,96)/2 = 50. La semiamplitud es e = 1,96 = z · 5/√25 = z · 1, así que z = 1,96 = z₀,₉₇₅. Entonces 1 − α/2 = 0,975, α = 0,05 y el nivel es 95 %.
- *Fuente: Inventada · tipo final 2021-05-18*

**5. ★** En los últimos nueve meses se obtuvo el intervalo de confianza (560; 720) miles de pesos para la media mensual de ventas. El gerente afirma que en promedio las ventas superan los $660.000. ¿Qué se puede decir?

   A) Los datos permiten afirmarlo, porque el centro del intervalo (640) es mayor que 600
   B) Los datos permiten afirmarlo, porque 660 está dentro del intervalo
   C) Los datos no permiten afirmarlo: el intervalo incluye valores menores que 660, que también son compatibles con la muestra
   D) Los datos prueban que el gerente se equivoca, porque el centro es 640 < 660

- **Respuesta:** C. El intervalo da los valores de μ compatibles con la muestra: de 560 a 720. Como incluye valores por debajo y por encima de 660, la muestra no da evidencia suficiente para afirmar que μ > 660. Tampoco prueba lo contrario.
- *Fuente: Final 2021-08-24 ej. b*

**6. ★★** Se quiere estimar la media de una población **normal** con σ **desconocido** usando una muestra de n = 10. ¿Qué estadístico y qué distribución corresponden?

   A) Z = (X̄ − μ)/(σ/√n) ~ N(0; 1)
   B) T = (X̄ − μ)/(S/√n) ~ t₉
   C) T = (X̄ − μ)/(S/√n) ~ t₁₀
   D) Z = (X̄ − μ)/(S/√n) ~ N(0; 1) por el TCL
   E) χ² = 9S²/σ² ~ χ²₉

- **Respuesta:** B. Si σ es desconocido se reemplaza por S, y si la población es normal T = (X̄ − μ)/(S/√n) tiene distribución t de Student con **n − 1 = 9** grados de libertad. Con n chico no vale el TCL: la normalidad tiene que estar en el enunciado o escribirse como supuesto.
- *Fuente: Banco 5.9 · errores frecuentes (gl = n − 1)*

**7. ★★ *(inventada)*** Se sospecha que el tiempo medio de una tarea **disminuyó** respecto de 12 minutos. Población normal, σ desconocido, n = 16, α = 0,05. ¿Cuál es la región de rechazo?

   A) Rechazar H₀ si t_obs < −1,7531
   B) Rechazar H₀ si t_obs > 1,7531
   C) Rechazar H₀ si |t_obs| > 2,1314
   D) Rechazar H₀ si t_obs < −1,7459
   E) Rechazar H₀ si t_obs < −1,645

- **Respuesta:** A. H₀: μ = 12; Ha: μ < 12 (la sospecha va en Ha). Bajo H₀, T = (X̄ − 12)/(S/√16) ~ t₁₅. Es unilateral a izquierda: se rechaza si t_obs < t₁₅;₀,₀₅ = −1,7531.
- *Fuente: Inventada*

**8. ★★** En una prueba de hipótesis, ¿qué es el nivel de significación α?

   A) La probabilidad de que H₀ sea verdadera
   B) La probabilidad máxima de rechazar H₀ cuando H₀ es verdadera
   C) La probabilidad de no rechazar H₀ cuando es falsa
   D) La probabilidad de que el intervalo de confianza contenga al parámetro
   E) 1 − β

- **Respuesta:** B. α es la probabilidad (máxima) de cometer **error de tipo I**: rechazar H₀ siendo verdadera. Se fija de antemano según el contexto, por ejemplo 0,05. β, la de error de tipo II, no queda fijada por la prueba.
- *Fuente: Banco 5.11*

**9. ★** Un fabricante afirma que al menos el 20 % del público prefiere su producto. Con una muestra de 100 personas y α = 0,05, ¿desde qué proporción observada se refuta la afirmación? (aproximación normal)

   A) p̂ < 0,134
   B) p̂ < 0,1216
   C) p̂ > 0,266
   D) p̂ < 0,16

- **Respuesta:** A. H₀: p = 0,20; Ha: p < 0,20. Bajo H₀, p̂ ~ N(0,20; √(0,2 · 0,8/100) = 0,04) aproximadamente (TCL). Unilateral a izquierda: se rechaza si p̂ < 0,20 − 1,645 · 0,04 = 0,134, es decir, a lo sumo 13 de 100. (En la práctica la cátedra también resuelve proporciones con la binomial exacta e informa el α real.)
- *Fuente: Banco 5.15 · Autoevaluación 31*

**10. ★ *(inventada)*** Población normal. El intervalo del 95 % para σ² es (17,50; 64,53). Se quiere probar H₀: σ² = 25 frente a Ha: σ² ≠ 25 con α = 0,05. ¿Qué se concluye?

   A) Se rechaza H₀, porque 25 está más cerca del extremo inferior
   B) No se rechaza H₀, porque 25 está dentro del intervalo
   C) Se rechaza H₀, porque el intervalo no es simétrico alrededor de 25
   D) No se puede decidir con un intervalo: hay que calcular χ²_obs

- **Respuesta:** B. Una prueba **bilateral** de nivel α se puede resolver con el intervalo de confianza 1 − α: si el valor de H₀ está dentro, no se rechaza; si está afuera, se rechaza. 25 ∈ (17,50; 64,53), así que no se rechaza H₀: no hay evidencia suficiente, al 5 %, de que la varianza sea distinta de 25.
- *Fuente: Inventada · Banco 5.13*

**11. ★ *(inventada)*** X tiene media 80 y desvío 10, con distribución desconocida. Se toman muestras de n = 64. ¿Qué se puede decir de X̄?

   A) X̄ ~ N(80; 10) exactamente
   B) X̄ tiene aproximadamente distribución N(80; 1,25) por el TCL
   C) X̄ tiene aproximadamente distribución N(80; 1,5625) por el TCL
   D) No se puede decir nada porque no se conoce la distribución de X
   E) X̄ ~ N(80; 1,25) exactamente, por la propiedad reproductiva

- **Respuesta:** B. Con n = 64 ≥ 30, por el **TCL** X̄ tiene distribución aproximadamente normal con E(X̄) = 80 y D(X̄) = σ/√n = 10/8 = 1,25. Es aproximada porque la población no es normal (o no se sabe).
- *Fuente: Inventada · Banco 5.2*

### Desarrollo

**1. ★★★** Explique la diferencia entre un parámetro y un estadístico. ¿Qué es la distribución muestral de un estadístico? Use μ y X̄ como ejemplo.

- **Respuesta modelo:** El parámetro μ describe a la población: una vez definida la población tiene un único valor, constante, aunque lo desconozcamos. El estadístico X̄ se calcula con los datos de la muestra y cambia de una muestra a otra. Antes de tomar la muestra, X̄ es una variable aleatoria; su distribución de probabilidades, considerando todas las muestras posibles del mismo tamaño n, es la distribución muestral. Después de tomar la muestra se obtiene un valor observado x̄, que es un número y sirve como estimación de μ. La diferencia entre x̄ y μ es el error de estimación, y conocer la distribución muestral permite acotarlo con una probabilidad dada.
- **Grilla:**
  - (2 p.) El parámetro es constante (fijo) y describe a la población, aunque sea desconocido.
  - (2 p.) El estadístico se calcula con la muestra y varía de una muestra a otra.
  - (2 p.) Antes de tomar la muestra el estadístico es una variable aleatoria; después, un valor observado (x̄) que sirve como estimación.
  - (3 p.) Distribución muestral: distribución de probabilidades del estadístico sobre todas las muestras posibles de tamaño n.
  - (1 p.) Menciona para qué sirve: acotar el error de estimación. Restar si dice que μ es aleatorio o que x̄ es un parámetro.
- *Fuente: Banco 5.1*

**2. ★★** a) ¿Cómo se distribuyen las medias aritméticas de muestras extraídas al azar de una población normal? b) ¿Y si las muestras provienen de una población con distribución desconocida? Justifique en ambos casos.

- **Respuesta modelo:** a) Si X ~ N(μ; σ) y la muestra es aleatoria simple, X̄ es una combinación lineal de n variables normales independientes; por la propiedad reproductiva de la normal, X̄ ~ N(μ; σ/√n) exactamente, cualquiera sea n. b) Si la distribución de la población es desconocida pero tiene media μ y desvío σ, y n es grande (en la práctica n ≥ 30), por el Teorema Central del Límite X̄ tiene distribución aproximadamente N(μ; σ/√n). En los dos casos E(X̄) = μ y D(X̄) = σ/√n, que disminuye al aumentar n.
- **Grilla:**
  - (2 p.) a) X̄ ~ N(μ; σ/√n) con el desvío σ/√n bien escrito (restar si pone σ o σ²/n como segundo parámetro).
  - (2 p.) a) Justifica con la propiedad reproductiva (combinación lineal de normales independientes) y aclara que es exacta para cualquier n.
  - (2 p.) b) X̄ aproximadamente N(μ; σ/√n).
  - (3 p.) b) Justifica con el TCL, pide n grande (n ≥ 30) y aclara que es aproximada.
  - (1 p.) Menciona E(X̄) = μ y que el desvío de X̄ baja al crecer n.
- *Fuente: Banco 5.2 · Autoevaluación 11*

**3. ★★** Sea A un suceso asociado a un experimento aleatorio y p = P(A). Defina un estimador de p y explique qué propiedades permiten considerarlo un “buen estimador”. ¿Qué distribución tiene cuando n es grande?

- **Respuesta modelo:** Si se repite el experimento n veces de manera independiente y X es la cantidad de veces que ocurre A, X ~ Bi(n, p) y el estimador natural de p es la frecuencia relativa p̂ = X/n. Es insesgado: E(p̂) = E(X)/n = np/n = p, o sea que en promedio sobre todas las muestras posibles acierta el parámetro. Es convergente (consistente): V(p̂) = p(1 − p)/n tiende a 0 cuando n crece, así que la estimación se concentra alrededor de p. Además, como X es una suma de n variables de Bernoulli independientes, para n grande el TCL da p̂ ≈ N(p; √(p(1 − p)/n)).
- **Grilla:**
  - (2 p.) Define p̂ = X/n con X = cantidad de veces que ocurre A en n repeticiones independientes (X ~ Bi(n, p)).
  - (3 p.) Insesgado, con la cuenta E(X/n) = p o explicado.
  - (3 p.) Convergente o consistente: V(p̂) = p(1 − p)/n → 0 cuando n → ∞.
  - (2 p.) Distribución aproximada N(p; √(p(1 − p)/n)) justificada por el TCL (suma de Bernoulli). Restar si pone la varianza como segundo parámetro.
- *Fuente: Banco 5.3 · Fundamentos de exámenes 8 y 11 · Autoevaluación 27b*

**4. ★★★** Explique qué significa que un intervalo de confianza para un parámetro tenga una confianza del 95 %.

- **Respuesta modelo:** Antes de tomar la muestra, el intervalo X̄ ± z · σ/√n tiene extremos aleatorios, porque dependen de X̄. La probabilidad de que ese intervalo aleatorio cubra al parámetro μ, que es fijo, es 0,95. Dicho de otro modo: si con cada muestra posible de tamaño n se construyera un intervalo así, el 95 % de ellos contendría a μ y el 5 % no. Después de tomar la muestra se obtiene un intervalo numérico, por ejemplo (30; 36): ya no hay nada aleatorio, μ está o no está adentro y no lo sabemos, así que no se puede hablar de probabilidad. Como antes de tomar la muestra la probabilidad de cubrir a μ era 0,95, se dice que ese intervalo contiene a μ con una confianza del 95 %.
- **Grilla:**
  - (3 p.) Antes de la muestra: intervalo con extremos aleatorios (dependen de X̄) y probabilidad 0,95 de cubrir al parámetro, que es fijo.
  - (3 p.) Después de la muestra: intervalo numérico, ya no hay nada aleatorio, no se puede hablar de probabilidad; el parámetro está o no está y no se sabe.
  - (2 p.) Conecta la confianza con la probabilidad previa (“como antes la probabilidad era 0,95, se dice confianza del 95 %”) o da la lectura frecuencial (el 95 % de los intervalos posibles cubre al parámetro). Cualquiera de las dos suma estos puntos.
  - (2 p.) No comete el error de decir “la probabilidad de que μ esté en (a; b) es 0,95” ni trata al parámetro como aleatorio. Si lo comete, 0 en este criterio.
- *Fuente: Banco 5.4 · Autoevaluación 17 · Teórico U5 p. 11*

**5. ★★★** Al estimar la media de una población normal con σ conocido, establezca la relación entre el tamaño de la muestra, el nivel de confianza y el error de estimación. ¿Cómo se puede disminuir el error conservando el nivel de confianza?

- **Respuesta modelo:** La cota del error de estimación (semiamplitud del intervalo) es e = z₁₋α/₂ · σ/√n. Si aumenta el nivel de confianza, aumenta el percentil z y, con n fijo, aumenta el error: más confianza implica un intervalo más ancho y menos preciso. Si aumenta n, disminuye el error, porque n está en el denominador; como depende de √n, para reducir el error a la mitad hay que cuadruplicar n. También influye σ: más variabilidad, más error. Para disminuir el error conservando el nivel hay que aumentar el tamaño de la muestra; el n necesario para no superar un error e es n = (z σ / e)², redondeado hacia arriba. El nivel de confianza es la probabilidad, antes de tomar la muestra, de que el intervalo cubra a μ.
- **Grilla:**
  - (2 p.) Escribe e = z₁₋α/₂ · σ/√n (o equivalente).
  - (2 p.) Más nivel de confianza ⇒ más z ⇒ más error (con n fijo).
  - (2 p.) Más n ⇒ menos error; menciona que baja con √n (cuadruplicar n para la mitad) o lo justifica con la fórmula.
  - (3 p.) Para bajar el error con el mismo nivel: aumentar n; idealmente da n = (z σ/e)².
  - (1 p.) Interpreta el nivel de confianza correctamente (probabilidad previa de cubrir a μ o lectura frecuencial).
- *Fuente: Banco 5.5 · Autoevaluación 12 y 21*

**6. ★** Cuando se estima la media de una población normal con desvío estándar desconocido, el error de estimación puede variar de una muestra a otra, aun con el mismo nivel de confianza y el mismo tamaño de muestra. Explique por qué.

- **Respuesta modelo:** Con σ desconocido se reemplaza σ por S y, si la población es normal, T = (X̄ − μ)/(S/√n) ~ tₙ₋₁. El intervalo es x̄ ± tₙ₋₁;₁₋α/₂ · s/√n, así que la cota del error es t · s/√n. Con n y nivel fijos, t es el mismo, pero s es un estadístico: se calcula con cada muestra y cambia de una a otra. Por eso distintas muestras dan errores distintos. Con σ conocido, en cambio, el error z · σ/√n es el mismo para todas las muestras de tamaño n.
- **Grilla:**
  - (3 p.) Con σ desconocido se usa S y la t de Student con n − 1 grados de libertad (población normal).
  - (2 p.) Escribe la cota del error t · s/√n.
  - (4 p.) Explica que s es un estadístico que cambia de muestra en muestra, y por eso cambia el error aunque t y n sean fijos.
  - (1 p.) Contrasta con σ conocido, donde el error es igual para todas las muestras.
- *Fuente: Banco 5.9 · Autoevaluación 50*

**7. ★★** Un gerente de producción desea saber si la duración media de cierto tipo de pilas es **superior a 25 horas**. Explique el procedimiento a seguir para informar al gerente.

- **Respuesta modelo:** Se plantea una prueba de hipótesis en cinco pasos. 1) Hipótesis: H₀: μ = 25 frente a Ha: μ > 25; lo que se quiere demostrar va en Ha. 2) Estadístico bajo H₀: si σ es conocido, Z = (X̄ − 25)/(σ/√n) ~ N(0; 1); si σ es desconocido y la duración es normal, T = (X̄ − 25)/(S/√n) ~ tₙ₋₁. 3) Se fija el nivel de significación α, por ejemplo 0,05, que es la probabilidad máxima de rechazar H₀ siendo verdadera. 4) Regla de decisión: como Ha es unilateral a derecha, se rechaza H₀ si z_obs > z₁₋α (o t_obs > tₙ₋₁;₁₋α); conviene graficar la distribución con la región de rechazo a la derecha. 5) Se toma la muestra, se calcula el valor observado del estadístico, se decide y se concluye en el contexto: si se rechaza, hay evidencia al 5 % de que la duración media supera las 25 horas; si no, no hay evidencia suficiente para afirmarlo.
- **Grilla:**
  - (2 p.) Hipótesis correctas: H₀: μ = 25 (o ≤ 25) y Ha: μ > 25.
  - (2 p.) Estadístico con su distribución bajo H₀, distinguiendo σ conocido (Z) y desconocido con población normal (T con n − 1 gl).
  - (1 p.) Fija α y dice qué representa.
  - (2 p.) Región de rechazo unilateral a derecha con el percentil correcto (1 − α).
  - (3 p.) Paso final: calcular el valor observado, decidir y concluir en el contexto, sin decir “se acepta H₀”.
- *Fuente: Banco 5.12 · Autoevaluación 4*

**8. ★★★** Defina error de tipo I y error de tipo II. ¿Por qué, cuando no se rechaza H₀, no se dice que “se acepta H₀”?

- **Respuesta modelo:** Error de tipo I: rechazar H₀ cuando es verdadera; su probabilidad máxima es α, el nivel de significación, que se fija de antemano. Error de tipo II: no rechazar H₀ cuando es falsa; su probabilidad es β. No pueden ocurrir los dos a la vez. Si el estadístico no cae en la región de rechazo, sólo se concluye que no hay evidencia suficiente en contra de H₀: no se prueba que H₀ sea cierta. Para afirmar H₀ habría que controlar β, y la prueba no lo fija. En cambio, cuando se rechaza, el riesgo de equivocarse está acotado por α. Por eso la conclusión correcta es “no se rechaza H₀” y no afirma ni H₀ ni Ha.
- **Grilla:**
  - (2 p.) Tipo I: rechazar H₀ siendo verdadera, probabilidad α.
  - (2 p.) Tipo II: no rechazar H₀ siendo falsa, probabilidad β.
  - (4 p.) Explica que no rechazar sólo indica falta de evidencia y que β no está controlado por la prueba.
  - (2 p.) Contrasta con el rechazo, cuyo riesgo está acotado por α. Restar si confunde α con 1 − β o intercambia los tipos.
- *Fuente: Banco 5.11*

**9. ★** Cuando se quiere estimar una varianza poblacional, ¿cuál es el estimador? ¿Qué distribución se utiliza y bajo qué supuesto?

- **Respuesta modelo:** El estimador de σ² es la varianza muestral S² = Σ(Xᵢ − X̄)²/(n − 1); se divide por n − 1 para que sea insesgado, E(S²) = σ². Si la población es normal, el estadístico (n − 1)S²/σ² tiene distribución chi cuadrado con n − 1 grados de libertad, que sólo toma valores positivos y es asimétrica a derecha. Con eso se construye el intervalo ((n − 1)s²/χ²₁₋α/₂; (n − 1)s²/χ²α/₂) y la prueba con χ²_obs = (n − 1)s²/σ₀². El supuesto clave es la normalidad de la población: sin ella el método no vale aunque n sea grande.
- **Grilla:**
  - (2 p.) Estimador S² con divisor n − 1.
  - (1 p.) Menciona que es insesgado (por eso n − 1).
  - (3 p.) (n − 1)S²/σ² ~ χ² con n − 1 grados de libertad.
  - (3 p.) Supuesto: población normal, y que n grande no lo reemplaza.
  - (1 p.) Alguna característica de la χ² (positiva, asimétrica, parámetro gl) o la fórmula del intervalo o de la prueba.
- *Fuente: Final 2021-05-18 · Banco 5.16*

**10. ★★** Con una muestra de tamaño 5 de una población normal con varianza desconocida se obtuvo el intervalo de confianza del 95 % para la media (229,764; 233,504). ¿Alcanzan los datos para obtener un intervalo del 99 % para la media y otro para la varianza? Si alcanzan, calcúlelos. Datos: t₄;₀,₉₇₅ = 2,776; t₄;₀,₉₉₅ = 4,604; χ²₄ (percentiles 0,005 y 0,995) = 0,207 y 14,860.

- **Respuesta modelo:** Sí, porque del intervalo se recuperan x̄ y s. Centro: x̄ = (229,764 + 233,504)/2 = 231,634. Semiamplitud: e = 1,87 = t₄;₀,₉₇₅ · s/√5, de donde s = 1,87 · √5 / 2,776 ≈ 1,506 y s² ≈ 2,269. IC 99 % para μ: 231,634 ± 4,604 · 1,506/√5 = 231,634 ± 3,10, o sea (228,53; 234,74), más ancho por tener más confianza. IC 99 % para σ²: usando que 4S²/σ² ~ χ²₄ (población normal), (4 · 2,269/14,860; 4 · 2,269/0,207) = (0,61; 43,8). No es simétrico alrededor de s² porque la χ² es asimétrica.
- **Grilla:**
  - (1 p.) Responde que sí alcanza, porque del intervalo se recuperan x̄ y s.
  - (2 p.) x̄ = 231,634 y despeja s ≈ 1,506 (s² ≈ 2,269) usando t₄;₀,₉₇₅.
  - (3 p.) IC 99 % para μ ≈ (228,53; 234,74) con t₄;₀,₉₉₅.
  - (3 p.) IC 99 % para σ² ≈ (0,61; 43,8) con χ²₄, con el percentil alto en el denominador del extremo inferior.
  - (1 p.) Menciona el supuesto de normalidad o la asimetría del intervalo para σ².
- *Fuente: Banco 5.10 · Autoevaluación 32*

**11. ★ *(inventada)*** Una prueba de hipótesis para el contenido medio de envases (H₀: μ = 500 g, Ha: μ < 500 g) se realizó con α = 0,05. Interprete en el contexto del problema qué significa ese 5 %.

- **Respuesta modelo:** α = 0,05 es la probabilidad máxima de cometer error de tipo I: concluir que el contenido medio de los envases es menor que 500 g cuando en realidad es 500 g. Dicho de otro modo, si el contenido medio fuera realmente 500 g y se repitiera la prueba con muchas muestras, en a lo sumo el 5 % de ellas se rechazaría H₀ por error. Ese riesgo lo fija quien hace la prueba antes de tomar la muestra.
- **Grilla:**
  - (4 p.) Identifica α como probabilidad de error de tipo I (rechazar H₀ siendo verdadera).
  - (4 p.) Lo dice en el contexto: concluir que el contenido medio es menor que 500 g cuando en realidad es 500 g.
  - (2 p.) Agrega que se fija de antemano o da la lectura frecuencial. Restar todo si lo interpreta como “probabilidad de que H₀ sea verdadera”.
- *Fuente: Inventada · tipo U5b ej. 2b*

