# Probabilidad y Estadística — Banco de preguntas de teoría (final)

UTN FRRo · ISI · 3° año · Mesa del 15/12/2026.

**Qué hay acá.** Las preguntas de teoría que toman en el final, ordenadas por unidad, cada una con una **respuesta modelo** del largo de un examen escrito.

**Cómo usarlo.** Tapá la respuesta, contestá en voz alta o en papel y recién después compará. En el final el V/F **siempre pide justificar**: sin justificación no suma.

**Estrellas:** ★★★ lo que más toman · ★★ aparece seguido · ★ aparece a veces · sin estrella: aparece poco, pero conviene saberlo.

---

## Índice
- [Unidad 1 — Tratamiento de datos](#unidad-1--tratamiento-de-datos)
- [Unidad 2 — Probabilidad](#unidad-2--probabilidad)
- [Unidad 3 — Variables aleatorias y sus distribuciones](#unidad-3--variables-aleatorias-y-sus-distribuciones)
- [Unidad 4 — Variables bidimensionales, combinaciones lineales y TCL](#unidad-4--variables-bidimensionales-combinaciones-lineales-y-tcl)
- [Unidad 5 — Distribuciones muestrales e inferencia](#unidad-5--distribuciones-muestrales-e-inferencia)
- [Repaso exprés: las 12 que no pueden fallar](#repaso-exprés-las-12-que-no-pueden-fallar)

---

## Unidad 1 — Tratamiento de datos

### 1.1 ★★★ Población, muestra, variable, parámetro y estadístico

**Respuesta.**
- La **población** es el conjunto de **todas** las unidades sobre las que se quiere sacar una conclusión. Por ejemplo, todas las piezas que produce la máquina en las condiciones actuales.
- La **muestra** es un subconjunto de esas unidades que efectivamente se observa.
- La **variable** es la característica que se mide sobre cada unidad. Por ejemplo, X = diámetro de una pieza (mm), que es cuantitativa continua.
- Un **parámetro** es una medida que resume a la **población**: μ, σ, π.
  - Una vez definida la población, el parámetro es un número **fijo**, aunque en general **desconocido**.
  - Se simboliza con letras griegas.
- Un **estadístico** es una medida que resume a la **muestra**: $\bar x$, $s$, $\hat p$.
  - Depende de qué unidades hayan salido sorteadas, así que **varía de una muestra a otra**.
  - Antes de tomar la muestra es una **variable aleatoria** y tiene su propia distribución, la *distribución muestral*.
  - Cuando se usa para estimar un parámetro se lo llama **estimador**.

**Cómo contestarlo en el examen.** Nombrá la población concreta del enunciado, definí la variable con su unidad y su tipo, y escribí el parámetro con su símbolo. Ejemplo: "μ: diámetro medio de **todas** las piezas producidas".

> **Trampa.** Si el valor se calculó con los datos observados, es un estadístico aunque el enunciado diga "el promedio es 12,3". Si viene de la población entera (censo) o de un modelo supuesto, es un parámetro.

### 1.2 ★★ Media vs. mediana: ¿cuál es sensible a valores extremos?

**Respuesta.**
- La **media aritmética** usa el valor de **todos** los datos, así que un valor extremo la arrastra hacia su lado. Es **sensible a los atípicos**.
- La **mediana** sólo depende de la **posición** central de los datos ordenados. Cambiar un extremo, por grande que sea, no la mueve. Es **resistente**, o robusta.
- **Relación con la forma de la distribución:**
  - simétrica: media ≈ mediana;
  - asimétrica a derecha (cola larga hacia valores altos): media > mediana;
  - asimétrica a izquierda: media < mediana.
- **Con atípicos o asimetría marcada, la mediana describe mejor el centro.**

### 1.3 ★★ Coeficiente de variación: qué es y por qué no cambia con la escala

**Respuesta.** El coeficiente de variación es el desvío estándar expresado como proporción de la media:
$$CV = \frac{s}{\bar x}\cdot 100\%.$$
Es una medida de **dispersión relativa** sin unidades, así que permite comparar la variabilidad de conjuntos con distinta unidad o con medias muy distintas. El de menor CV es el **más homogéneo**.

**Prueba.** Si todos los sueldos aumentan un 20 %, cada sueldo pasa a ser $y_i = 1{,}2\,x_i$, entonces
- $\bar y = 1{,}2\,\bar x$
- $s_y = |1{,}2|\,s_x$, porque al multiplicar por una constante el desvío queda multiplicado por su valor absoluto.

Por eso
$$CV_y = \frac{1{,}2\,s_x}{1{,}2\,\bar x} = CV_x.$$
El CV es **invariante ante cambios de escala** ($y = a\,x$, con $a>0$).

> **Ojo:** no es invariante ante una traslación. Si a todos se les **suma** \$10.000, el desvío no cambia pero la media sube, y el CV **baja**.

### 1.4 ★ Transformación lineal de los datos: $y_i = a\,x_i + b$

**Respuesta.**
- Las medidas de **posición** se transforman igual que los datos:
  - $\bar y = a\bar x + b$
  - $Me_y = a\,Me_x + b$, con $a>0$
  - lo mismo vale para la moda y los cuartiles.
- Las de **dispersión** ignoran el $+b$ y se multiplican por $|a|$:
  - $s_y = |a|\,s_x$
  - $s_y^2 = a^2 s_x^2$

**Aplicación.**
- **V/F:** "si $s_x^2 = 2$ e $y_i = 2{,}5x_i+3$, entonces $s_y^2 = 2{,}5^2+3$". Es **falsa**: $s_y^2 = 2{,}5^2\cdot 2 = 12{,}5$. La constante 3 no afecta la dispersión.
- **V/F:** "si $Me_X = 10$, la mediana de $Y = 5X+20$ es 70". Es **verdadera**: $5\cdot 10+20 = 70$, porque una transformación creciente conserva el orden.

### 1.5 ¿Hay error? "Si el desvío estándar es cero, todos los datos son cero"

> Analice si hay error en la siguiente afirmación: "Si la desviación estándar de un conjunto de datos es igual a cero, entonces todos los datos son iguales a cero".

**Respuesta.** **Hay error: la afirmación es falsa.** $s = 0$ significa que no hay ninguna dispersión, es decir, que **todos los datos son iguales entre sí** y por lo tanto iguales a la media. Pero ese valor común puede ser cualquiera, no necesariamente cero. Ejemplo: 5, 5, 5 tiene $s=0$.

### 1.6 ¿Alcanzan los datos para la media combinada?

**Respuesta.** La media de la unión de dos grupos es el **promedio ponderado** de las medias de los grupos, con sus tamaños como pesos:
$$\bar x = \frac{n_1\bar x_1 + n_2\bar x_2}{n_1+n_2}.$$
Si de esa ecuación se conocen todos los datos salvo uno, el que falta se puede despejar.

**Casos resueltos.**
- 20 hombres y 30 mujeres, media general 42, media de los hombres 45. Sí alcanza: $\bar x_M = \frac{50\cdot 42 - 20\cdot 45}{30} = 40$ años.
- Curso A con 35 alumnos y media 6; curso B con media 7; media conjunta 6,3. Sí alcanza:
  - $35\cdot 6 + 7n_B = 6{,}3\,(35+n_B)$
  - $0{,}7\,n_B = 10{,}5$
  - $n_B = 15$ alumnos.
- Tarde: 30 alumnos con media 6,50; total: 50 alumnos con media 6,40. "No se puede calcular la media de la noche" es **falso**:
  - $50\cdot 6{,}40 - 30\cdot 6{,}50 = 125$
  - la noche tiene 20 alumnos, así que su media es $125/20 = 6{,}25$.
- Tres fábricas con 40, 26 y 34 obreros que ganan en promedio \$280, \$350 y \$300. Sí alcanza: $\bar x = \frac{40\cdot 280+26\cdot 350+34\cdot 300}{100} = \$305$.

### 1.7 ¿Qué representa el área de un histograma sobre un intervalo?

**Respuesta.** En un histograma bien construido el área de cada barra es proporcional a la frecuencia de la clase. Con frecuencias relativas, la altura es la frecuencia relativa dividida por la amplitud y el área total es 1. Por eso, **el área sobre un intervalo representa la proporción (frecuencia relativa) de observaciones que caen en ese intervalo.**

Es la idea que, al pasar a la población, se convierte en la función de densidad: el área bajo $f(x)$ entre $a$ y $b$ es $P(a<X<b)$.

### 1.8 Regla empírica y desigualdad de Chebyshev

**Respuesta.**
- **Regla empírica.** Vale **sólo** para distribuciones simétricas y campanulares. Aproximadamente:
  - el 68 % de los datos cae en $\bar x \pm s$;
  - el 95 % cae en $\bar x \pm 2s$;
  - casi todos (99,7 %) caen en $\bar x \pm 3s$.
- **Chebyshev.** Vale para **cualquier** distribución. Para todo $k>1$:
  $$P(|X-\mu| < k\sigma) \ \ge\ 1-\frac{1}{k^2}.$$
  Es una cota mínima, más conservadora que la regla empírica, pero no necesita conocer la forma de la distribución.

**Ejemplo.** El intervalo $E(X)\pm 2{,}5\,\sigma$ contiene **por lo menos el 84 %** de la probabilidad: $1 - 1/2{,}5^2 = 0{,}84$.

**Ejemplo clásico.** Ingresan los 120 mejores de 1000; media 60, desvío 8; el alumno sacó 85.
1. Está a $k = (85-60)/8 = 3{,}125$ desvíos de la media.
2. Por Chebyshev, la proporción de alumnos con $|x-60| \ge 25$ es como mucho $1/3{,}125^2 \approx 0{,}1024$.
3. Eso significa, a lo sumo, 102 alumnos.
4. Por lo tanto, como mucho 102 sacaron 85 o más, y él (que está entre ellos) queda entre los 102 mejores.
5. 102 < 120: **su afirmación es válida**, sin conocer la forma de la distribución.

### 1.9 ¿Qué gráfico sirve para estudiar precisión y error sistemático?

> Se quiere estudiar la precisión de una balanza y si comete errores sistemáticos. Hay 7 mediciones de un objeto cuyo peso real es 10 kg.

**Respuesta.** Un **diagrama de caja (box-plot)**, o un diagrama de puntos, de las 7 mediciones, con una línea de referencia en 10 kg.
- La **precisión** se ve en la **dispersión**: el ancho de la caja (rango intercuartil) y el largo de los bigotes. Cuanto más angosto, más precisa la balanza.
- El **error sistemático** (sesgo) se ve en la **posición**: si la mediana queda claramente corrida respecto de 10 kg, la balanza mide de más o de menos de manera sistemática.

### 1.10 V/F: "Si la remuneración media de tres ejecutivos es \$180.000, ninguno puede cobrar \$550.000"

**Respuesta.** **Verdadero.** La suma de las tres remuneraciones es $3\cdot 180.000 = \$540.000$. Como ninguna remuneración puede ser negativa, ninguno puede cobrar más que el total, y \$550.000 es imposible.

---

## Unidad 2 — Probabilidad

### 2.1 ★★★ Sucesos excluyentes vs. independientes (con prueba)

**Respuesta.**
- Dos sucesos son **excluyentes** (mutuamente excluyentes) si **no pueden ocurrir a la vez**: $A\cap B=\varnothing$, y por lo tanto $P(A\cap B)=0$. Es una propiedad de los **conjuntos**: se ve en el espacio muestral sin necesidad de probabilidades.
- Dos sucesos son **independientes** si la ocurrencia de uno **no modifica la probabilidad** del otro: $P(A\mid B) = P(A)$, o lo que es equivalente, $P(A\cap B) = P(A)\,P(B)$. Es una propiedad de la **medida de probabilidad**.

**Prueba de que, con probabilidades positivas, excluyentes ⇒ no independientes.** Sean $P(A)>0$ y $P(B)>0$, con $A$ y $B$ excluyentes.
1. Por ser excluyentes, $P(A\cap B) = 0$.
2. Pero $P(A)\,P(B) > 0$, porque es un producto de dos números positivos.
3. Entonces $P(A\cap B) \ne P(A)\,P(B)$, y los sucesos **no son independientes**.

Intuitivamente, si se sabe que ocurrió $B$, la probabilidad de $A$ pasa a ser 0: $P(A\mid B)=0 \neq P(A)$. Saber que ocurrió $B$ da muchísima información sobre $A$.

> En el V/F típico ("si A y B son excluyentes son independientes"), la respuesta es **falso**, con esta justificación.

### 2.2 ★ Probabilidad condicional e independencia: definiciones

**Respuesta.** Sean $A$ y $B$ sucesos de un espacio muestral $S$, con $P(B)>0$. La **probabilidad condicional** de $A$ dado que ocurrió $B$ es
$$P(A\mid B) = \frac{P(A\cap B)}{P(B)}.$$
Representa la probabilidad de $A$ cuando el espacio muestral se reduce a $B$.

$A$ y $B$ son **independientes** si y sólo si se cumple cualquiera de estas condiciones, todas equivalentes:
- $P(A\mid B)=P(A)$
- $P(B\mid A)=P(B)$
- $P(A\cap B)=P(A)P(B)$

### 2.3 V/F sobre sucesos excluyentes

> Si A y B son excluyentes, ¿es cierto que a) $P(A)+P(B)=1$; b) $P(A\cap B)=0$; c) $P(A\cup B)=1$?

**Respuesta.**
- **a) Incorrecta.** Ser excluyentes no implica que entre los dos cubran todo $S$. Eso pasaría si además fueran **complementarios**. Ejemplo: al tirar un dado, $A=\{1\}$ y $B=\{2\}$ son excluyentes y suman $2/6$.
- **b) Correcta.** $A\cap B=\varnothing$ implica $P(A\cap B)=0$.
- **c) Incorrecta**, por lo mismo que la a). Lo que sí vale es $P(A\cup B) = P(A)+P(B)$.

### 2.4 V/F con dos materias aprobadas

> A: un alumno elegido al azar tiene aprobada Álgebra. F: tiene aprobada Física. ¿V o F? a) $P(A)\ge P(A\cap F)$; b) $P(A)+P(F)$ nunca puede ser mayor a 1; c) la probabilidad de tener aprobadas ambas es mayor que la de tener aprobada al menos una.

**Respuesta.**
- **a) $P(A)\ge P(A\cap F)$: verdadera.** $A\cap F \subseteq A$, y la probabilidad de un subconjunto no puede superar a la del conjunto.
- **b) "$P(A)+P(F)$ nunca puede ser mayor a 1": falsa.** Sólo vale si son excluyentes. Si el 80 % aprobó Álgebra y el 70 % Física, la suma da 1,5. Lo que no puede pasar de 1 es $P(A\cup F) = P(A)+P(F)-P(A\cap F)$.
- **c) "P(ambas) > P(al menos una)": falsa.** $A\cap F \subseteq A\cup F$, así que $P(A\cap F)\le P(A\cup F)$.

### 2.5 V/F: "Si $P(A\mid B)=P(A)$ entonces $P(A\cup B)=P(A)+P(B)-P(A)P(B)$"

**Respuesta.** **Verdadera.** $P(A\mid B)=P(A)$ es la definición de independencia, así que $P(A\cap B)=P(A)P(B)$. Reemplazando en la regla de la suma, $P(A\cup B)=P(A)+P(B)-P(A\cap B)$, se obtiene la expresión del enunciado.

### 2.6 Probabilidad a priori vs. a posteriori

**Respuesta.**
- Una probabilidad **a priori** se asigna **antes** de observar el resultado de la experiencia, con la información previa. Por ejemplo: "el 30 % de las piezas viene de la máquina 1", $P(M_1)=0{,}3$.
- Una probabilidad **a posteriori** es la probabilidad de esa misma causa **actualizada** después de observar un resultado. Por ejemplo: "sabiendo que la pieza salió defectuosa, ¿cuál es la probabilidad de que venga de la máquina 1?", $P(M_1\mid D)$.
- El **teorema de Bayes** pasa de una a otra:
  $$P(M_i\mid D) = \frac{P(M_i)\,P(D\mid M_i)}{\sum_j P(M_j)\,P(D\mid M_j)}.$$
  El denominador es $P(D)$, que sale del teorema de la probabilidad total.

> **2.7 a 2.11 salen del teórico de la cátedra (U2, Material Teórico 2023).** No figuran en las listas de teoría de finales (`fuentes/finales/teoria/`), pero **sí aparecen en parciales**: clásica vs. frecuencial (2017, 2019, 2021), probabilidad total (2021, "bases conceptuales" 2024–2025), A y $\bar B$ independientes (2021) y confiabilidad con supuesto (2025–2026). **2.12 a 2.17 salen de parciales de 1° parcial (`archivo/Examenes/Parciales/1° Parcial/`).**

### 2.7 Definición de probabilidad: clásica, frecuencial y propiedades

**Respuesta.**
- **Clásica (Laplace):** si los resultados de $S$ son finitos e **igualmente posibles**, $P(A) = \dfrac{\text{casos favorables}}{\text{casos posibles}}$. Se asigna **a priori**, sin hacer la experiencia. Es restrictiva: no sirve si los resultados no son equiprobables.
- **Frecuencial:** $P(A)$ es el valor al que tiende la **frecuencia relativa** $f_A = n_A/n$ cuando la experiencia se repite indefinidamente. Es la proporción de veces que ocurriría $A$ en "infinitas" repeticiones.
- Las propiedades de la frecuencia relativa pasan a la probabilidad:
  1. $0 \le P(A) \le 1$
  2. $P(S) = 1$
  3. Si $A$ y $B$ son excluyentes, $P(A\cup B) = P(A) + P(B)$
- De ellas se deducen:
  - $P(\varnothing) = 0$
  - $P(\bar A) = 1 - P(A)$
  - si $A \subseteq B$, entonces $P(A) \le P(B)$
  - $P(A\cup B) = P(A) + P(B) - P(A\cap B)$

**Prueba de la regla de la suma general.** Se escribe $A\cup B$ como unión de excluyentes: $A\cup B = A \cup (\bar A\cap B)$. Entonces $P(A\cup B) = P(A) + P(\bar A\cap B)$. Como $B = (A\cap B)\cup(\bar A\cap B)$, también excluyentes, $P(\bar A\cap B) = P(B) - P(A\cap B)$. Reemplazando queda $P(A\cup B) = P(A)+P(B)-P(A\cap B)$.

### 2.8 Partición y teorema de la probabilidad total (con prueba)

**Respuesta.** $A_1, A_2, \dots, A_n$ forman una **partición** de $S$ si:
1. $A_1 \cup A_2 \cup \dots \cup A_n = S$: cubren todo el espacio muestral;
2. $A_i \cap A_j = \varnothing$ para $i \ne j$: son excluyentes de a pares;
3. $P(A_i) > 0$ para todo $i$.

**Teorema.** Si $A_1,\dots,A_n$ es una partición de $S$ y $B$ es un suceso cualquiera,
$$P(B) = \sum_{i=1}^{n} P(A_i)\,P(B\mid A_i).$$

**Prueba.**
1. $B = B\cap S = B\cap(A_1\cup\dots\cup A_n) = (B\cap A_1)\cup\dots\cup(B\cap A_n)$.
2. Los $B\cap A_i$ son excluyentes de a pares, porque los $A_i$ lo son. Entonces $P(B) = \sum P(B\cap A_i)$.
3. Por la regla del producto, $P(B\cap A_i) = P(A_i)\,P(B\mid A_i)$, y queda la fórmula.

**Interpretación.** $P(B)$ es un promedio ponderado de las $P(B\mid A_i)$, con pesos $P(A_i)$. Ejemplo de la cátedra: el porcentaje de desocupados de una provincia sale de los porcentajes de cada región, pesados por la población de cada región.

> En el final, **verificar la partición** antes de aplicar el teorema: que las causas sean excluyentes y sumen 1.

### 2.9 Teorema de Bayes (con prueba)

**Respuesta.** Con $A_1,\dots,A_n$ partición de $S$ y $P(B)>0$:
$$P(A_k\mid B) = \frac{P(A_k)\,P(B\mid A_k)}{\sum_{i=1}^{n} P(A_i)\,P(B\mid A_i)}.$$

**Prueba.** Por definición de probabilidad condicional, $P(A_k\mid B) = \dfrac{P(A_k\cap B)}{P(B)}$. El numerador, por la regla del producto, es $P(A_k)\,P(B\mid A_k)$. El denominador, por el teorema de la probabilidad total, es $\sum P(A_i)\,P(B\mid A_i)$.

**Interpretación.** Permite "dar vuelta" la condicional: se conocen $P(B\mid A_i)$ (cómo se comporta cada causa) y se obtiene $P(A_k\mid B)$ (qué causa es más probable, sabiendo que se observó $B$). Actualiza la probabilidad **a priori** $P(A_k)$ y da la **a posteriori** $P(A_k\mid B)$ (ver 2.6).

### 2.10 Si A y B son independientes, también lo son A y $\bar B$ (con prueba)

**Respuesta.** La cátedra propone probarlo para $A$ y $\bar B$, $\bar A$ y $B$, y $\bar A$ y $\bar B$.

**Prueba para $A$ y $\bar B$.**
1. $A = (A\cap B)\cup(A\cap\bar B)$, con los dos sucesos excluyentes. Entonces $P(A\cap\bar B) = P(A) - P(A\cap B)$.
2. Por independencia, $P(A\cap B) = P(A)P(B)$, así que $P(A\cap\bar B) = P(A) - P(A)P(B) = P(A)\,[1-P(B)]$.
3. Como $1 - P(B) = P(\bar B)$, queda $P(A\cap\bar B) = P(A)\,P(\bar B)$: son independientes.

Para $\bar A$ y $\bar B$ se aplica dos veces el mismo resultado: de $A$, $B$ independientes sale $A$, $\bar B$; y de ahí, $\bar A$, $\bar B$.

**Intuición.** Si saber que ocurrió $B$ no cambia la probabilidad de $A$, saber que **no** ocurrió tampoco la cambia.

### 2.11 Confiabilidad de sistemas en serie y en paralelo

**Respuesta.** Sea $F_i$ el suceso "la componente $i$ funciona", con las componentes funcionando **en forma independiente** (el funcionamiento de una no influye en el de la otra).
- **Serie:** el sistema funciona si funcionan **todas**:
  $$P(\text{sistema}) = P(F_1\cap F_2) = P(F_1)\,P(F_2).$$
- **Paralelo:** el sistema funciona si funciona **al menos una**:
  $$P(\text{sistema}) = P(F_1\cup F_2) = 1 - P(\bar F_1\cap\bar F_2) = 1 - P(\bar F_1)\,P(\bar F_2).$$

El paso del paralelo usa De Morgan ($\overline{F_1\cup F_2} = \bar F_1\cap\bar F_2$) y la 2.10: si $F_1$ y $F_2$ son independientes, también lo son sus complementos.

> En serie la confiabilidad del sistema es **menor** que la de cada componente; en paralelo es **mayor**. Hay que **nombrar el supuesto de independencia**: sin él no se puede multiplicar.

### 2.12 ★ Independencia con números: V/F y opción múltiple (parciales 2021)

> a) $P(A\mid B)=0{,}20$, $P(B)=0{,}60$, $P(A)=0{,}20$. ¿A y B son independientes? ¿Excluyentes? ¿Cuánto vale $P(A\cap\bar B)$? ¿Es cierto que $P(B\mid A)=P(A\mid B)$? b) $P(A)=0{,}30$, $P(A\cup B)=0{,}60$, $P(A\cap B)=0{,}10$. ¿A y $\bar B$ son independientes?

**Respuesta.**
- **a)**
  - **Independientes:** $P(A\mid B)=0{,}20=P(A)$.
  - **No excluyentes:** $P(A\cap B)=P(A)P(B)=0{,}12\ne 0$.
  - $P(A\cap\bar B)=P(A)-P(A\cap B)=0{,}20-0{,}12=0{,}08$.
  - $P(B\mid A)=0{,}12/0{,}20=0{,}60\ne P(A\mid B)$: la condicional **no es simétrica**.
  - Trampa: $P(\bar A)+P(\bar B)=0{,}8+0{,}4=1{,}2$, no 1. Sólo suman 1 un suceso y **su propio** complemento.
- **b)**
  - Por la regla de la suma, $0{,}60=0{,}30+P(B)-0{,}10$, así que $P(B)=0{,}40$. En particular, $P(B)<P(A)$ es **falso**.
  - $P(A\cap\bar B)=0{,}30-0{,}10=0{,}20$, pero $P(A)P(\bar B)=0{,}30\cdot0{,}60=0{,}18$.
  - Son distintos: **A y $\bar B$ no son independientes**. Por la 2.10 tampoco lo son A y B: $P(A\mid B)=0{,}25\ne P(A)$.

### 2.13 V/F cortos de sucesos (parciales 2019–2023)

**Respuesta.**
- **"Si $B\subset A$, entonces $P(A\mid B)=1$": verdadera.** $A\cap B=B$, así que $P(A\mid B)=P(B)/P(B)=1$. Si ocurrió B, seguro ocurrió A.
- **"La probabilidad del suceso imposible es cero": verdadera.** $S$ y $\varnothing$ son excluyentes y $S\cup\varnothing=S$, así que $1=P(S)=P(S)+P(\varnothing)$ y $P(\varnothing)=0$.
- **"Un suceso y su complementario son excluyentes": verdadera.** $A\cap\bar A=\varnothing$: en una misma realización no pueden ocurrir los dos. Además son **complementarios**: $P(A)+P(\bar A)=1$.
- **"El espacio muestral es el conjunto de todos los resultados posibles": verdadera.** No es siempre finito y su probabilidad es siempre 1.
- **"La probabilidad incondicional también se llama marginal": verdadera.** En una tabla de doble entrada sale del total marginal, por ejemplo $P(A)$, sin condicionar.

### 2.14 ★ Clásica vs. frecuencial en contexto (parciales 2017, 2019, 2021)

**Respuesta.**
- **"Con el enfoque frecuencial, la estimación se hace más precisa a medida que aumentan las observaciones": verdadera.** La probabilidad es el valor al que tiende la frecuencia relativa $n_A/n$. Con $n$ grande la frecuencia se estabiliza cerca de $P(A)$.
- **Una bolsa con 4 bolillas de distinto color: ¿conviene sacar 1500 veces para estimar $P(\text{roja})$?** No hace falta. Los resultados son **equiprobables**, así que vale la definición **clásica**: $P(\text{roja})=1/4$, a priori, sin experimentar.
- **"¿Cómo cree que se determinaron los porcentajes del enunciado?"** (por ejemplo, "el 5 % de las piezas es defectuosa"): por el enfoque **frecuencial**, como la proporción observada en un número grande de piezas. Es la frecuencia relativa usada como estimación de la probabilidad.

### 2.15 ★★ Clasificar sucesos en contexto y justificar (parciales 2022–2026)

> Indique qué característica tienen los sucesos (excluyentes, independientes, complementarios…) y justifique.

**Respuesta.** Hay que responder **dos preguntas distintas**, cada una con su criterio:
1. **¿Pueden ocurrir a la vez?** Si no pueden, son **excluyentes**. Es un criterio de conjuntos: $A\cap B=\varnothing$.
2. **¿Saber que ocurrió uno cambia la probabilidad del otro?** Si no la cambia, son **independientes**: $P(A\mid B)=P(A)$.

**Ejemplos de parciales:**
- **"Sale rojo en la 1ª tirada de ruleta" y "sale rojo en la 2ª":**
  - No son excluyentes: pueden ocurrir los dos.
  - Son **independientes**: la ruleta no tiene memoria, así que el resultado de una tirada no influye en la otra.
- **"A obtiene el contrato" y "E obtiene el subcontrato":**
  - No son excluyentes: si A gana, puede subcontratar a E.
  - No son independientes: $P(E)$ cambia según quién gane el contrato.
- **"Se sospecha que el empleado del turno noche deja pasar archivos maliciosos": ¿qué habría que mostrar?** Que $M$ ("malicioso") y $N$ ("turno noche") **no** son independientes: $P(M\mid N)\ne P(M)$, en particular $P(M\mid N)>P(M)$.

> Con números, se verifica con $P(A\cap B)$ contra $P(A)P(B)$ y **se escriben los dos valores**.

### 2.16 ★ "Indique las bases conceptuales del ejercicio" (parciales 2024 y 2025)

> Pregunta que acompaña a un ejercicio de árbol (probabilidad total + Bayes).

**Respuesta modelo.**
1. Las causas $A_1,\dots,A_n$ forman una **partición** de $S$: son excluyentes de a pares, su unión es $S$ y suman 1.
2. Los datos del enunciado son probabilidades **a priori** $P(A_i)$ y **condicionales** $P(B\mid A_i)$.
3. Cada rama del árbol se calcula con la **regla del producto**: $P(A_i\cap B)=P(A_i)P(B\mid A_i)$.
4. $P(B)$ sale del **teorema de la probabilidad total**: $P(B)=\sum P(A_i)P(B\mid A_i)$.
5. "Sabiendo que ocurrió B, ¿de qué causa viene?" se responde con **Bayes**: es la probabilidad **a posteriori** $P(A_k\mid B)$.

Ver 2.6, 2.8 y 2.9.

### 2.17 ★ "¿Realizó algún supuesto?" (parciales 2024–2026)

**Respuesta.** Casi siempre el supuesto es la **independencia**:
- **Confiabilidad:** para multiplicar $P(F_1)P(F_2)$ se supone que las componentes funcionan en forma independiente: la falla de una no influye en la otra (ver 2.11).
- **"Dos pedidos seguidos":** para calcular $P(\text{1º y 2º})=P(\text{1º})P(\text{2º})$ se supone que un pedido no influye en el otro.

Si el supuesto no se cumple, hay que usar la regla del producto general, $P(A\cap B)=P(A)P(B\mid A)$, y conocer la condicional.

> **Comparar ramas de un sistema** (2026: serie de 3 componentes de 0,99 contra paralelo de 2 componentes de 0,99): la serie da $0{,}99^3=0{,}9703$ y el paralelo $1-0{,}01^2=0{,}9999$. Agregar componentes **en serie baja** la confiabilidad; **en paralelo la sube**.

---

## Unidad 3 — Variables aleatorias y sus distribuciones

### 3.1 Varianza de una variable aleatoria: definición e interpretación

**Respuesta.** La varianza de $X$ es la **esperanza del cuadrado del desvío respecto de la media**:
$$V(X) = E\big[(X-\mu)^2\big],$$
- en el caso discreto: $V(X)=\sum (x_i-\mu)^2\,p(x_i)$;
- en el caso continuo: $V(X)=\int (x-\mu)^2 f(x)\,dx$.

Por eso "puede expresarse como una media": es el **promedio poblacional de los desvíos cuadráticos**. Mide cuánto se alejan, en promedio, los valores de la variable de su media. A mayor varianza, mayor dispersión. Su unidad es el cuadrado de la unidad de $X$; por eso se interpreta su raíz, el desvío estándar $\sigma$. Para calcularla es práctico usar $V(X)=E(X^2)-\mu^2$.

**Ejemplo.**
- $X$ = cantidad de caras en 2 tiradas de moneda, con valores 0, 1 y 2 y probabilidades 1/4, 1/2 y 1/4.
- $\mu = 1$.
- $V(X) = (0-1)^2\tfrac14 + 0 + (2-1)^2\tfrac14 = 0{,}5$.

### 3.2 ★ Función de densidad, E(X) y V(X) de una variable continua

**Respuesta.** $f(x)$ es la función de densidad de la variable continua $X$ si cumple:
1. $f(x)\ge 0$ para todo $x$;
2. $\int_{-\infty}^{\infty} f(x)\,dx = 1$;
3. $P(a<X<b)=\int_a^b f(x)\,dx$, es decir, las probabilidades son **áreas** bajo la curva.

Consecuencias:
- $P(X=a)=0$ para todo valor puntual;
- $f(x)$ **no** es una probabilidad: puede ser mayor que 1.

La **esperanza** $E(X)=\int x f(x)\,dx$ es el promedio poblacional, el "centro de gravedad" de la distribución. La **varianza** $V(X)=\int (x-\mu)^2 f(x)\,dx$ mide la dispersión alrededor de esa media. Ambas son **parámetros**: describen a la población, no a una muestra.

### 3.3 Error en: "Si E(X)=3, el valor con mayor probabilidad de ocurrir es el 3"

**Respuesta.** Es un error porque confunde la **esperanza** con la **moda**.
- $E(X)$ es un promedio ponderado de los valores. No tiene por qué ser el más probable, y ni siquiera tiene por qué ser un valor posible.
- Ejemplo: $X$ toma 0 o 6, cada uno con probabilidad 1/2. Entonces $E(X)=3$, pero $P(X=3)=0$.
- El valor más probable es la **moda**. Sólo en distribuciones simétricas y unimodales coincide con la media.

### 3.4 ★★ Hipótesis del modelo binomial; E, V y aproximación normal

**Respuesta.** $X$ = número de éxitos en $n$ ensayos tiene distribución **Binomial(n, p)** si:
1. se realizan $n$ repeticiones (ensayos de Bernoulli), con $n$ fijo;
2. cada ensayo tiene **dos resultados posibles**: éxito ($A$) o fracaso ($\bar A$);
3. la probabilidad de éxito $p=P(A)$ es **constante** en todos los ensayos;
4. los ensayos son **independientes** entre sí.

Bajo esas condiciones:
- recorrido: $R_X=\{0,1,\dots,n\}$;
- $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$;
- $E(X)=np$;
- $V(X)=np(1-p)$.

**Ejemplo**, con $n=100$ y $p=0{,}30$:
- $E(X)=30$: en promedio, de cada 100 ensayos hay 30 éxitos.
- $V(X)=21$, así que $\sigma\approx 4{,}58$: la cantidad de éxitos fluctúa típicamente unos 4 o 5 alrededor de 30.

**Por qué se puede usar la normal.** $X$ es la **suma de $n$ variables de Bernoulli independientes** e idénticamente distribuidas (cada una vale 1 si hay éxito y 0 si no). Con $n$ grande, por el **Teorema Central del Límite**, $X \approx N\big(np,\ \sqrt{np(1-p)}\big)$. El criterio práctico es que $np\ge 5$ y $n(1-p)\ge 5$; acá dan 30 y 70.

### 3.5 ★ Binomial vs. hipergeométrica

**Respuesta.** En los dos modelos se cuentan éxitos en $n$ extracciones. La diferencia está en el muestreo:
- La **hipergeométrica** corresponde a extraer **sin reposición** de una población **finita** de $N$ elementos con $D$ éxitos. Cada extracción cambia la composición de lo que queda, así que la probabilidad de éxito **no es constante** y los ensayos **no son independientes**.
- La **binomial** supone $p$ constante y ensayos independientes, como en un muestreo con reposición.

Cuando la población es **muy grande** respecto de la muestra (regla práctica: $n/N < 0{,}05$), sacar unos pocos elementos casi no cambia la proporción de éxitos, y la binomial con $p = D/N$ aproxima bien a la hipergeométrica. Por eso en los problemas de "lotes grandes" se usa la binomial.

### 3.6 ★★ Relación entre Poisson y Exponencial

**Respuesta.** Supongamos que los eventos ocurren al azar en el tiempo según un **proceso de Poisson** con un promedio de $\lambda$ eventos por unidad de tiempo. Por ejemplo, llegadas de clientes a una caja a razón de $\lambda = 3$ por hora.
- La **cantidad de eventos** en un intervalo de longitud $t$ es Poisson: $X_t \sim P(\lambda t)$.
- El **tiempo entre dos eventos consecutivos** (o hasta el primero) es **Exponencial** con el mismo parámetro: $T\sim \text{Exp}(\lambda)$, con $E(T)=1/\lambda$.

La vinculación es
$$P(T>t) = P(\text{no ocurre ningún evento en } (0,t)) = P(X_t=0) = e^{-\lambda t}.$$

En el ejemplo, el tiempo entre llegadas es exponencial con media $1/3$ h = 20 minutos.

> El $\lambda$ es **el mismo** en las dos distribuciones, así que hay que usar la misma unidad de tiempo.

**V/F:** "Llegan 2 buques por día según Poisson ⇒ el tiempo entre llegadas es exponencial con media 2 días." Es **falso**: la media es $1/\lambda = 1/2$ día, o sea 12 horas.

### 3.7 ★ Poisson: cambio de escala, moda y aditividad

**Respuesta.** En un proceso de Poisson el parámetro es **proporcional a la longitud del intervalo**: si en una unidad el promedio es $\lambda$, en $t$ unidades la cantidad de eventos es $P(\lambda t)$. Además, la **suma de variables Poisson independientes** es Poisson con parámetro igual a la suma de los parámetros.

- Con 2 bloqueos por semana, los bloqueos en un año siguen una $P(2\cdot 52)=P(104)$.
- Hay 1 bache cada 5 km, así que en 10 km $\lambda=2$ y $P(X=0)=e^{-2}\approx 0{,}135$.
- Con media de 0,02 fallas por hora, el valor más probable es **0**. Cuando $\lambda<1$ la moda de la Poisson es 0, porque $P(X=k+1)/P(X=k) = \lambda/(k+1) < 1$ y las probabilidades decrecen desde $k=0$. Acá $P(X=0)=e^{-0{,}02}\approx 0{,}98$.

### 3.8 ★★ Distribución uniforme: qué significa

**Respuesta.** Que $T$, el tiempo de espera del colectivo en minutos, sea **uniforme en $(0,10)$** significa:
- $T$ sólo toma valores entre 0 y 10;
- la densidad es **constante** en ese intervalo, $f(t)=1/10$.

En consecuencia, **intervalos de igual amplitud dentro de $(0,10)$ tienen la misma probabilidad**, sin importar dónde estén. Esperar entre 0 y 2 minutos es tan probable como esperar entre 7 y 9; cada caso tiene probabilidad 2/10. No hay valores "más probables" que otros. Es el modelo de una persona que llega a la parada sin conocer los horarios.

Parámetros de $U(a,b)$:
- $E(X)=\frac{a+b}{2}$, que **coincide con la mediana** por simetría: $F\!\left(\frac{a+b}{2}\right)=0{,}5$;
- $V(X)=\frac{(b-a)^2}{12}$.

**V/F típicos**, con $T\sim U[60;80]$ (tiempo de viaje en minutos):
- **a) "El 50 % de las veces tarda menos de 70": verdadera.** 70 es el punto medio y $P(T<70)=10/20$.
- **b) "Lo más probable es que tarde 70": falsa.** La densidad es constante: ningún valor es más probable que otro, y además $P(T=70)=0$.
- **c) "P(60<T<65) = P(T>75)": verdadera.** Son intervalos de amplitud 5 dentro del recorrido, y los dos valen $5/20$.
- **d) "Las medias de todas las muestras de tamaño 100 se distribuyen $U[60;80]$": falsa.** Por el TCL, $\bar T \approx N\big(70,\ \sqrt{400/12}/\sqrt{100}\big)\approx N(70;\ 0{,}577)$.
- **e)** Sea $X$ = 1 si tardó a lo sumo 65 minutos y 0 si no.
  - Es una Bernoulli con $p=P(T\le 65)=5/20=0{,}25$.
  - $E(X)=0{,}25$ y $V(X)=0{,}25\cdot 0{,}75=0{,}1875$.
- **f)** $Y$ = cantidad de viajes de a lo sumo 65 minutos en 100 viajes: $Y\sim \text{Bi}(100;\,0{,}25)$.
- **g)** $Y=\sum_{i=1}^{100} X_i$, la suma de 100 Bernoulli independientes como la del ítem e).
- **h)** $Y/n$ es la proporción muestral. Por el TCL, $Y/100 \approx N\big(0{,}25;\ \sqrt{0{,}25\cdot0{,}75/100}\big)=N(0{,}25;\ 0{,}0433)$.

**Otro ejemplo.** Si $T\sim U[59;61]$, entonces $p=P(T<59{,}5)=0{,}5/2=0{,}25$. La cantidad $X$ de interruptores, entre 10 independientes, que encienden por debajo de 59,5 °C es $\text{Bi}(10;\,0{,}25)$, con $E(X)=2{,}5$ y $V(X)=1{,}875$. Se justifica porque se cumplen las 4 hipótesis binomiales: 10 ensayos independientes, éxito o fracaso, $p$ constante.

### 3.9 ★ Normal: propiedades sin hacer cuentas

**Respuesta.** La normal es simétrica respecto de $\mu$, campanular, y su forma depende sólo de $\sigma$. Las probabilidades se leen en desvíos: $z=(x-\mu)/\sigma$.

- $X$ e $Y$ son normales con media 0 y $P(X\ge 2)=P(Y\ge 3)$.
  - Si las colas tienen igual probabilidad, los valores estandarizados son iguales: $2/\sigma_X = 3/\sigma_Y$.
  - Entonces $\sigma_Y = 1{,}5\,\sigma_X$.
  - **$Y$ tiene mayor varianza**: necesita llegar más lejos (3) para acumular la misma cola, así que está más dispersa.
- Dos normales con distinta media e igual desvío tienen **la misma forma** (igual altura y ancho), pero una está **trasladada** respecto de la otra, cada una centrada en su media.
- **V/F:** "Si $X\sim N(\mu,\sigma)$ entonces $-X\sim N(-\mu,\sigma)$": **verdadera**. Una transformación lineal de una normal es normal, con $E(-X)=-\mu$ y $\sigma_{-X}=|-1|\sigma=\sigma$.
- **Sin hacer cuentas**, con $X\sim N(100;10)$:
  - **a) $P(90<X<110)=P(100<X<120)$: falsa.** El primero es $\mu\pm1\sigma$ (≈ 0,683). El segundo va de $\mu$ a $\mu+2\sigma$ (≈ 0,477).
  - **b) $P(90<X<110)=P(X<110)-P(X<90)$: verdadera.** Es la definición, $F(110)-F(90)$. Por ser continua no importa si las desigualdades son estrictas.
  - **c) $P(90<X<100) > P(140<X<200)$: verdadera.** El primero va de $-1\sigma$ a la media (≈ 0,34). El segundo empieza a 4 desvíos de la media (≈ 0,00003).

### 3.10 ★ Exponencial: falta de memoria y forma

**Respuesta.**
- **Falta de memoria:** $P(T>s+t\mid T>s)=P(T>t)$. Si un componente con vida exponencial ya funcionó $s$ horas, la probabilidad de que dure $t$ horas más es la misma que tenía uno nuevo. "No envejece". Es la única distribución continua con esta propiedad.
- **Forma:** la densidad $f(t)=\lambda e^{-\lambda t}$ es máxima en 0 y decrece. Es **asimétrica a derecha**, así que el histograma de datos exponenciales **no es simétrico**. Por eso la media ($1/\lambda$) es mayor que la mediana ($\ln 2/\lambda$).
- **$P(T<E(T))$:** vale $1-e^{-\lambda\cdot 1/\lambda}=1-e^{-1}\approx 0{,}632$, para cualquier $\lambda$. Más de la mitad de los valores queda por debajo de la media, lo cual es coherente con la asimetría.
- **V/F: "La suma de exponenciales es exponencial": falsa.** La exponencial **no** es reproductiva. La suma de $n$ exponenciales independientes con el mismo $\lambda$ tiene otra distribución (Gamma o Erlang); con $n$ grande se aproxima por una normal (TCL).

### 3.11 Función de distribución acumulada

**Respuesta.** $F_X(a)=P(X\le a)$. Por complemento, $P(X>a)=1-F_X(a)$.

**V/F:** "Si $F_X(a)=0{,}75$ entonces $P(X>a)=0{,}25$": **verdadera**. En una variable continua, además, $P(X=a)=0$, así que da igual usar $\le$ o $<$.

**Ejemplo.** Con la tabla de la acumulada **sí** se puede calcular todo.
- Asumiendo $x=0,1,2,3,4$ con $F = 0{,}07;\ 0{,}22;\ 0{,}67;\ 0{,}92;\ 1$:
  - las probabilidades puntuales son los saltos: $0{,}07;\ 0{,}15;\ 0{,}45;\ 0{,}25;\ 0{,}08$;
  - $E(X)=2{,}12$ solicitudes por día en promedio;
  - $E(X^2)=5{,}48$;
  - $V(X)=5{,}48-2{,}12^2\approx 0{,}99$;
  - la mediana es 2, el primer valor donde $F\ge 0{,}5$;
  - la moda es 2, el de mayor probabilidad (0,45).
- (La tabla del PDF viene desordenada; si los valores de $x$ fueran otros, el método es el mismo.)

### 3.12 Razonar con binomiales sin hacer cuentas

> a) X: piezas defectuosas en una muestra de 10 de un lote grande con 1 % de defectuosas. ¿Cuál es verdadera: $P(0\le X\le 1)\ge 0{,}90$ o $P(0\le X\le 1)\le 0{,}10$? b) Un sistema tiene 20 componentes en paralelo y cada una falla con probabilidad 0,05. ¿Es igual de probable que fallen menos de 10 que más de 10?

**Respuesta.**
- $X\sim \text{Bi}(10;\,0{,}01)$: $E(X)=0{,}1$. Con un 1 % de defectuosas en 10 piezas, lo esperable es que no aparezca ninguna o, como mucho, una. Lo verdadero es **a) $P(0\le X\le 1)\ge 0{,}90$**; el valor real es 0,996.
- 20 componentes, cada una falla con probabilidad 0,05. La cantidad que falla es $\text{Bi}(20;\,0{,}05)$, con media 1. La distribución está concentrada en 0, 1 y 2 y es muy asimétrica.
  - $P(\text{menos de } 10)\approx 1$;
  - $P(\text{más de } 10)\approx 0$.
  - La afirmación de que son iguales es **falsa**. Serían iguales sólo si la binomial fuera simétrica alrededor de 10, es decir, con $p=0{,}5$.

### 3.13 V/F sobre recorridos conocidos

> $X$ toma valores en $\{1,2,3,4,5\}$ e $Y$ en $\{11,\dots,15\}$; no se conocen sus distribuciones. ¿V o F? a) No se puede decidir si $E(X)$ es menor, igual o mayor que $E(Y)$; b) $V(X)=V(Y)$; c) la mediana de $X$ es 3.

**Respuesta.**
- **a) "No se puede decidir cómo se comparan $E(X)$ y $E(Y)$": falsa.** Toda esperanza está entre el mínimo y el máximo del recorrido: $E(X)\le 5 < 11\le E(Y)$. Entonces $E(X)<E(Y)$ con seguridad.
- **b) "$V(X)=V(Y)$": falsa como afirmación general.** Depende de cómo se repartan las probabilidades. Sólo serían iguales si, por ejemplo, $Y=X+10$.
- **c) "La mediana de X es 3": falsa.** Depende de la distribución. Si $P(X=1)=0{,}9$, la mediana es 1.
- **V/F:** "Si todos los valores de una variable son mayores que los de otra, sus varianzas no pueden ser iguales": **falsa**. $Y=X+10$ tiene todos sus valores mayores y $V(Y)=V(X)$, porque sumar una constante traslada pero no dispersa.

---

## Unidad 4 — Variables bidimensionales, combinaciones lineales y TCL

### 4.1 ★★★ Propiedades de la esperanza y la varianza

**Respuesta.** Para constantes $a, b$ y variables aleatorias $X, Y$:

| Esperanza (vale siempre) | Varianza |
|---|---|
| $E(a)=a$ | $V(a)=0$ |
| $E(aX+b)=aE(X)+b$ | $V(aX+b)=a^2V(X)$: la constante $b$ no dispersa |
| $E(X\pm Y)=E(X)\pm E(Y)$ | $V(X\pm Y)=V(X)+V(Y)\pm 2\,\text{Cov}(X,Y)$ |
| $E\!\left(\sum a_iX_i\right)=\sum a_iE(X_i)$ | Si son **independientes**: $V\!\left(\sum a_iX_i\right)=\sum a_i^2V(X_i)$ |

> **La trampa clásica:** si $X$ e $Y$ son independientes, $V(X-Y)=V(X)+V(Y)$. Las varianzas **se suman también en la resta**, porque el coeficiente $-1$ aparece elevado al cuadrado. Restar variables aleatorias no reduce la incertidumbre: la acumula.

**V/F típicos:**
- **V/F: "$V(-X)=-V(X)$": falsa.** $V(-X)=(-1)^2V(X)=V(X)$. Además, una varianza nunca es negativa.
- **V/F: "$V(X+a)=V(X)+a$": falsa.** $V(X+a)=V(X)$.

### 4.2 ¿Alcanzan los datos para E(Y), V(Y) y la correlación si Y = 2X + 10?

> Se sabe que $E(X)=4$ y $V(X)=1$.

**Respuesta.** **Sí, alcanzan.**
- $E(Y)=2\cdot 4+10=18$.
- $V(Y)=2^2\cdot 1=4$.
- El coeficiente de correlación mide el grado de relación **lineal**. Como $Y$ es una función lineal **exacta** de $X$ con pendiente positiva, $\rho_{XY}=1$, sin necesidad de calcular nada más.
- Si la pendiente fuera negativa, $\rho=-1$.

### 4.3 Covarianza y coeficiente de correlación

**Respuesta.**
- La **covarianza** es $\text{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]=E(XY)-\mu_X\mu_Y$. Su signo indica el sentido de la relación lineal, pero su valor depende de las unidades.
- El **coeficiente de correlación** la estandariza:
  $$\rho=\frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y},\qquad -1\le\rho\le 1.$$
  Mide la **intensidad de la relación lineal**:
  - $\rho=\pm1$ si y sólo si $Y=aX+b$ exactamente, con $a>0$ o $a<0$;
  - $\rho=0$ indica que **no hay relación lineal**.

**V/F:**
- **"Si $\rho=1$ hay relación lineal con pendiente 1": falsa.** $\rho=1$ dice que la relación es lineal y **creciente**, pero la pendiente puede ser cualquier número positivo. $Y=5X$ también tiene $\rho=1$.
- **"Si Cov = 0 entonces X e Y son independientes": falsa.**
  - Independencia implica Cov = 0, pero la recíproca no vale.
  - Cov = 0 sólo descarta una relación **lineal**; puede haber otra.
  - Ejemplo: $X$ simétrica en $\{-1,0,1\}$ e $Y=X^2$. Tienen Cov = 0 y, sin embargo, $Y$ está totalmente determinada por $X$.

### 4.4 ★★★ Teorema Central del Límite: enunciado y aplicación

**Enunciado.** Sean $X_1,\dots,X_n$ variables aleatorias **independientes**, con medias $\mu_i$ y varianzas $\sigma_i^2$ conocidas, y con **cualquier distribución**, aun desconocida. Si $n$ es **suficientemente grande**, la suma $S=\sum X_i$ tiene distribución **aproximadamente normal**:
$$S \ \dot\sim\ N\!\left(\sum\mu_i,\ \sqrt{\textstyle\sum\sigma_i^2}\right).$$
En el caso más usado, $n$ variables idénticamente distribuidas:
- $S \dot\sim N(n\mu,\ \sigma\sqrt n)$;
- $\bar X \dot\sim N(\mu,\ \sigma/\sqrt n)$.

**Cuán grande tiene que ser $n$** depende de la asimetría de los sumandos:
- con uniformes (simétricas) alcanza con unos 6;
- con distribuciones asimétricas, como la exponencial, hacen falta 20 o 30, o más.

**Aplicación.** El tiempo de atención de un cliente tiene media 4 min y desvío 3 min, con distribución desconocida. El tiempo total para atender a 40 clientes es $S\dot\sim N(160,\ 3\sqrt{40}=18{,}97)$, así que
$$P(S>180)\approx P(Z>1{,}05)\approx 0{,}147.$$

> **Distinguirlo de la propiedad reproductiva de la normal.** Si los sumandos ya son **normales** e independientes, la suma es normal **exacta**, para cualquier $n$, aunque sea 2. Eso no es el TCL. Cuando el enunciado pide "enuncie la propiedad que utilizó", nombrá la correcta según el caso.

### 4.5 Normal más error de medición

**Respuesta.** Cada lectura es $L = 30 + E$, con $E\sim N(0;\,2)$. Una constante más una normal sigue siendo normal (transformación lineal de una normal). Por eso $L\sim N(30;\,2)$: el aparato no tiene sesgo, porque su media es el valor verdadero, y su precisión es $\sigma=2$ g.

### 4.6 ¿Por qué es "poco probable" que X + Y supere 80 si no se conoce la distribución de X?

> X: tiempo hasta la falla de una máquina, con $E(X)=56$ h y $V(X)=16$ h². Y: tiempo de reparación, con $E(Y)=5$ h y $V(Y)=4$ h². Son independientes. No se conoce la distribución de X.

**Respuesta.**
1. $E(X+Y)=61$.
2. Por independencia, $V(X+Y)=16+4=20$, así que $\sigma\approx 4{,}47$.
3. El valor 80 está a $(80-61)/4{,}47\approx 4{,}25$ desvíos de la media.
4. Como no se conoce la distribución, no se puede usar la normal, pero sí **Chebyshev**, que vale siempre:
$$P(|X+Y-61|\ge 19)\le \frac{1}{4{,}25^2}\approx 0{,}055.$$

La probabilidad de superar 80 es, como mucho, un 5,5 %. Es poco probable sin suponer nada sobre la forma de la distribución.

---

## Unidad 5 — Distribuciones muestrales e inferencia

### 5.1 ★★★ Parámetro fijo vs. estadístico variable; distribución muestral

**Respuesta.**
- El **parámetro**, por ejemplo $\mu$, es **constante**: una vez definida la población, tiene un único valor, aunque lo desconozcamos.
- El **estadístico**, por ejemplo $\bar X$, se calcula con la muestra y **cambia de una muestra a otra**.
  - **Antes** de tomar la muestra es una **variable aleatoria**.
  - Su distribución de probabilidades, para todas las muestras posibles del mismo tamaño, es la **distribución muestral**.
  - **Después** de tomarla se obtiene un **valor observado**, $\bar x$, que es un número y sirve como **estimación** del parámetro.
  - La diferencia entre ese valor y el parámetro es el **error de estimación**. Conocer la distribución muestral permite acotar ese error con una probabilidad dada.

### 5.2 ★★ Distribución de la media muestral

**Respuesta.**
- **a) Población normal.** Si $X\sim N(\mu,\sigma)$ y la muestra es aleatoria simple, $\bar X$ es una combinación lineal de normales independientes. Por la **propiedad reproductiva**, $\bar X\sim N\!\left(\mu,\ \frac{\sigma}{\sqrt n}\right)$ **exactamente**, cualquiera sea $n$.
- **b) Población con distribución desconocida.** Mientras se conozcan $\mu$ y $\sigma$ y $n$ sea grande (en la práctica, $n\ge 30$), por el **Teorema Central del Límite** $\bar X \dot\sim N\!\left(\mu,\ \frac{\sigma}{\sqrt n}\right)$ de manera **aproximada**.

En los dos casos, $E(\bar X)=\mu$: es insesgado. Además $\sigma_{\bar X}=\sigma/\sqrt n$, que se achica al crecer $n$. Por eso la media de 100 observaciones tiende a quedar más cerca de $\mu$ que la de 20: es más probable que esté a menos de cualquier distancia dada, aunque en una muestra puntual podría no pasar.

### 5.3 ★★ Estimador de una proporción (o de P(A)) y sus propiedades

**Respuesta.** Si se repite la experiencia $n$ veces de manera independiente y $X$ es la cantidad de veces que ocurre $A$, el estimador natural de $p=P(A)$ es la **frecuencia relativa** $\hat p = X/n$. Es un **buen estimador** porque:
1. **Es insesgado:** $E(\hat p)=\frac{E(X)}{n}=\frac{np}{n}=p$. En promedio, sobre todas las muestras posibles, acierta el valor del parámetro.
2. **Es consistente (convergente):** $V(\hat p)=\frac{p(1-p)}{n}\to 0$ cuando $n\to\infty$. Con más observaciones, la estimación se concentra cada vez más alrededor de $p$.
3. **Tiene distribución conocida:** $X\sim\text{Bi}(n,p)$. Para $n$ grande, como $X$ es una suma de Bernoulli independientes, el **TCL** da
$$\hat p\ \dot\sim\ N\!\left(p,\ \sqrt{\tfrac{p(1-p)}{n}}\right).$$

**V/F:** "La frecuencia relativa es un estimador insesgado y convergente de la probabilidad": **verdadera**, por 1 y 2.

**Lo mismo vale para $\bar X$ como estimador de $\mu$** (lo piden demostrar):
- $E(\bar X)=\frac1n\sum E(X_i)=\frac{n\mu}{n}=\mu$;
- $V(\bar X)=\frac{1}{n^2}\sum V(X_i)=\frac{n\sigma^2}{n^2}=\frac{\sigma^2}{n}$, por independencia.

### 5.4 ★★★ ¿Qué significa un intervalo de confianza del 95 %?

**Respuesta.** Hay que separar lo que pasa antes y después de tomar la muestra.
- **Antes de tomar la muestra**, el intervalo $\bar X\pm z\,\sigma/\sqrt n$ tiene **extremos aleatorios**, porque dependen de $\bar X$. La probabilidad de que el intervalo que se va a obtener **cubra** al parámetro $\mu$, que es fijo, es 0,95.
- Dicho de otro modo: si con cada muestra posible de tamaño $n$ se construyera un intervalo así, el **95 % de esos intervalos contendría a $\mu$** y el 5 % no.
- **Después de tomar la muestra**, el intervalo es numérico, por ejemplo $(30;\,36)$. Ya no hay nada aleatorio, así que no tiene sentido hablar de probabilidad: $\mu$ está o no está adentro, y no lo sabemos. Lo que se dice es que el intervalo contiene a $\mu$ **con una confianza del 95 %**, porque se obtuvo con un procedimiento que acierta el 95 % de las veces.

> **Error a evitar:** decir "la probabilidad de que μ esté entre 30 y 36 es 0,95". $\mu$ no es aleatorio.

### 5.5 ★★★ Amplitud, precisión, nivel de confianza y tamaño de muestra

**Respuesta.** Con $\sigma$ conocido, la **cota del error de estimación** (la semiamplitud del intervalo) es
$$e = z_{1-\alpha/2}\,\frac{\sigma}{\sqrt n}.$$
La amplitud depende de tres cosas:
- del **nivel de confianza**, a través de $z$: más confianza implica un $z$ mayor y un intervalo más ancho;
- de la **variabilidad de la población**, $\sigma$: más dispersión, intervalo más ancho;
- del **tamaño de la muestra**, $n$: más $n$, intervalo más angosto.

Un intervalo **más angosto es más preciso**: deja menos incertidumbre sobre el valor del parámetro.

- **Cómo reducir la amplitud manteniendo el nivel de confianza:** **aumentar el tamaño de la muestra.** Como el error disminuye con $\sqrt n$, para reducirlo a la mitad hay que cuadruplicar $n$. Despejando, el tamaño necesario para no superar un error $e$ es $n=\left(\frac{z\,\sigma}{e}\right)^2$, redondeado hacia arriba.
- **El costo de bajar el nivel de confianza:** también achica el intervalo, pero a costa de una menor probabilidad, antes de muestrear, de que el intervalo cubra al parámetro.

**V/F:**
- **"A mayor amplitud, más precisión": falsa.** Es al revés.
- **"Para aumentar la precisión hay que aumentar el nivel de confianza": falsa.** Aumentar la confianza ensancha el intervalo y lo hace menos preciso.
- **"El error de estimación disminuye a medida que aumenta n": verdadera**, a igual nivel de confianza.
- **"A mayor nivel de confianza, menor error": falsa.**
- $X\sim N(\mu;2)$: ¿alcanzan 20 observaciones para un error menor a 1,05 con 98 %? **Verdadera**: $e=2{,}326\cdot 2/\sqrt{20}=1{,}04<1{,}05$.
- "Si se reduce $\sigma$ hay que aumentar $n$": **falsa**. Con menos variabilidad alcanza con menos observaciones.

### 5.6 ★ Varios intervalos con la misma muestra: ¿cuál tiene mayor confianza?

> Con una misma muestra de una población normal se construyeron tres intervalos para μ: I₁ = (30; 36), I₂ = (28; 38), I₃ = (31; 35).

**Respuesta.**
- Los tres salen de la **misma muestra**, así que tienen el mismo centro ($\bar x = 33$), el mismo $\sigma$ (o $s$) y el mismo $n$.
- La única diferencia entre ellos es el percentil del nivel de confianza.
- Mayor confianza implica un percentil mayor y un intervalo más ancho. Por lo tanto:
  - **I₂** (amplitud 10) tiene el **mayor** nivel de confianza;
  - **I₃** (amplitud 4) tiene el **menor**.

### 5.7 ★ V/F sobre el centro y la cobertura del intervalo

> El consumo diario de un colectivo es $X\sim N(100;\,10)$ litros. Con una muestra se arma un intervalo de confianza para la media. ¿V o F? a) El centro del intervalo es 100; b) cualquier intervalo de confianza contiene al 100; c) un intervalo del 98 % contiene al 100.

**Respuesta.**
- **a) "El centro del intervalo es 100": falsa.** El intervalo está centrado en la **media muestral observada** $\bar x$, que varía de muestra en muestra y en general no es exactamente 100.
- **b) "Cualquier intervalo de confianza contiene a 100": falsa.** Una proporción $\alpha$ de los intervalos posibles no lo contiene.
- **c) "Un intervalo del 98 % contiene a 100": falsa.** El 98 % de los intervalos construidos así lo contienen, pero uno en particular puede no contenerlo. La confianza es una propiedad del procedimiento, no una garantía sobre cada intervalo.

### 5.8 V/F: "$\bar X \pm 1{,}96\,\sigma/\sqrt n$ es un intervalo del 95 % para la media muestral"

**Respuesta.** **Falsa.** El intervalo de confianza se construye para estimar un **parámetro**, la media **poblacional** $\mu$, que es desconocida. La media muestral es justamente el centro del intervalo y se conoce después de tomar la muestra: no tiene sentido "estimarla". La forma correcta es: "es un intervalo del 95 % de confianza **para μ**".

### 5.9 ★ Intervalo con t de Student; por qué el error varía de muestra en muestra

**Respuesta.** Cuando $\sigma$ es desconocido y la población es normal, se reemplaza $\sigma$ por $s$ y el estadístico
$$T=\frac{\bar X-\mu}{S/\sqrt n}$$
tiene distribución **t de Student con $n-1$ grados de libertad**. El intervalo es $\bar x \pm t_{n-1;\,1-\alpha/2}\, \frac{s}{\sqrt n}$.

- **V/F** ("el intervalo t se usa para μ cuando no se conoce σ"): **verdadera**, si la población es normal.
- **¿Por qué el error cambia de muestra en muestra?** Con $\sigma$ conocido, la semiamplitud $z\,\sigma/\sqrt n$ es la misma para todas las muestras. Con $\sigma$ desconocido, la cota del error $t\,s/\sqrt n$ depende de $s$, **que es un estadístico y cambia de una muestra a otra**. Por eso, aun con igual $n$ y nivel de confianza, distintas muestras dan errores de distinta magnitud.

### 5.10 ★★ IC inverso: dado un intervalo, ¿se puede obtener otro?

**Respuesta.**
- **Datos:** el IC 95 % para μ es $(229{,}764;\ 233{,}504)$, con $n=5$, población normal y $\sigma$ desconocido.
- **Conclusión:** sí alcanza, porque del intervalo se recuperan $\bar x$ y $s$.

1. **Centro:** $\bar x = \frac{229{,}764+233{,}504}{2}=231{,}634$.
2. **Semiamplitud:** $e = \frac{233{,}504-229{,}764}{2}=1{,}87 = t_{4;\,0{,}975}\frac{s}{\sqrt 5}$. Con $t_{4;\,0{,}975}=2{,}776$, queda $s = \frac{1{,}87\sqrt5}{2{,}776}\approx 1{,}506$, o sea $s^2\approx 2{,}269$.
3. **IC 99 % para μ:** con $t_{4;\,0{,}995}=4{,}604$, $\ 231{,}634 \pm 4{,}604\cdot\frac{1{,}506}{\sqrt5}=231{,}634\pm 3{,}10$, es decir $(228{,}53;\ 234{,}74)$. Es más ancho, como corresponde a más confianza.
4. **IC 99 % para σ²:**
   - Se usa que $\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$ cuando la población es normal.
   - $\left(\frac{4\cdot 2{,}269}{14{,}860};\ \frac{4\cdot 2{,}269}{0{,}207}\right)=(0{,}61;\ 43{,}8)$.
   - No es simétrico alrededor de $s^2$, porque la $\chi^2$ es asimétrica.

### 5.11 ★★★ "No rechazar H₀" no es "aceptar H₀"; errores de tipo I y II

**Respuesta.**
- **Error de tipo I:** rechazar $H_0$ cuando es verdadera. Su probabilidad máxima es $\alpha$, el **nivel de significación**, que se fija de antemano.
- **Error de tipo II:** no rechazar $H_0$ cuando es falsa. Su probabilidad es $\beta$.
- Los dos errores no pueden ocurrir a la vez: el I sólo es posible si se rechaza, y el II sólo si no se rechaza.

Si la muestra **no** cae en la región de rechazo, sólo se concluye que **no hay evidencia suficiente en contra de $H_0$**. No se prueba que $H_0$ sea cierta. Para "aceptarla" habría que controlar el riesgo de error de tipo II ($\beta$), y la prueba no lo fija. Por eso se dice "no se rechaza $H_0$" y no "se acepta". En cambio, cuando se rechaza, el riesgo de equivocarse está acotado por $\alpha$, y la conclusión se apoya en $H_1$.

> **Redacción de la conclusión:** "Con un nivel de significación del 5 %, hay (o no hay) evidencia suficiente para afirmar que [H₁ en palabras del problema]."

### 5.12 ★★ Procedimiento de una prueba de hipótesis (5 pasos)

> Un gerente quiere saber si la duración media de unas pilas es superior a 25 horas. Explique el procedimiento a seguir.

**Respuesta.** Para informar al gerente:
1. **Plantear las hipótesis.** $H_0: \mu \le 25$ (o $\mu=25$) frente a $H_1: \mu>25$. Lo que se quiere demostrar va en $H_1$, porque sólo se concluye con fuerza cuando se rechaza $H_0$.
2. **Definir el estadístico de prueba y su distribución bajo $H_0$.**
   - Si $\sigma$ es conocido: $Z=\frac{\bar X-25}{\sigma/\sqrt n}\sim N(0,1)$.
   - Si es desconocido y la población es normal: $T=\frac{\bar X-25}{S/\sqrt n}\sim t_{n-1}$.
   - Si $n$ es grande, vale la aproximación por TCL.
3. **Fijar el nivel de significación** $\alpha$ según el contexto, por ejemplo 0,05.
4. **Regla de decisión.** Como la prueba es unilateral a derecha, se rechaza $H_0$ si $z_{obs} > z_{1-\alpha}$, o si $t_{obs}>t_{n-1;\,1-\alpha}$. **Graficar** la distribución con la región de rechazo sombreada a la derecha.
5. **Tomar la muestra, calcular el estadístico y concluir en el contexto.** Por ejemplo: "hay evidencia, al 5 %, de que la duración media supera las 25 horas".

### 5.13 ★ Decidir con el intervalo de confianza en lugar de la prueba

**Respuesta.** El intervalo de confianza da los valores del parámetro compatibles con la muestra. Si el valor $\mu_0$ que postula $H_0$ **no** está en el intervalo, hay evidencia para rechazar $H_0$. Si está, no se rechaza.

Hay que hacer coincidir los niveles:
- en una prueba **bilateral** de nivel $\alpha$ se usa el intervalo de confianza $1-\alpha$;
- en una prueba **unilateral** se usa el intervalo **unilateral** que deja todo $\alpha$ de un solo lado, o, de manera equivalente, el bilateral de confianza $1-2\alpha$ mirando sólo el extremo que importa.

### 5.14 V/F: "Si el resultado es significativo al 5 %, el p-valor es mayor que 0,05"

**Respuesta.** **Falsa.** El p-valor es la probabilidad, suponiendo cierta $H_0$, de obtener un resultado tan extremo o más que el observado. Que sea **significativo al 5 %** quiere decir que se rechazó $H_0$ con $\alpha=0{,}05$, y eso ocurre cuando **p-valor ≤ 0,05**.

### 5.15 Región de rechazo para una proporción

> Un fabricante afirma que al menos el 20 % del público prefiere su producto. Con una muestra de 100 personas, ¿qué tan bajo tiene que ser el porcentaje observado para refutarlo con un 95 % de confianza?

**Respuesta.**
1. $H_0: p\ge 0{,}20$ frente a $H_1: p<0{,}20$ (refutar la afirmación). Es una prueba unilateral a izquierda.
2. Bajo $H_0$, con $n=100$, por el TCL $\hat p\ \dot\sim\ N\!\left(0{,}20;\ \sqrt{0{,}2\cdot0{,}8/100}=0{,}04\right)$.
3. Se rechaza si $\hat p < 0{,}20 - 1{,}645\cdot 0{,}04 = 0{,}134$.
4. **Conclusión:** el porcentaje observado tiene que ser **menor que 13,4 %**, es decir, a lo sumo 13 de 100 personas, para refutar la afirmación al 5 %.

### 5.16 Inferencia sobre la varianza: el estadístico χ²

**Respuesta.**
- El estimador de $\sigma^2$ es la varianza muestral $S^2=\frac{1}{n-1}\sum(X_i-\bar X)^2$.
- Se divide por $n-1$ para que sea **insesgado**: $E(S^2)=\sigma^2$.
- Si la población es **normal**, $\frac{(n-1)S^2}{\sigma^2}\sim \chi^2_{n-1}$, y con eso se construyen los intervalos y las pruebas para $\sigma^2$:
  - **intervalo:** $\left(\frac{(n-1)s^2}{\chi^2_{1-\alpha/2}};\ \frac{(n-1)s^2}{\chi^2_{\alpha/2}}\right)$;
  - **prueba:** el estadístico $\chi^2_{obs}=\frac{(n-1)s^2}{\sigma_0^2}$ se compara con los percentiles de la $\chi^2_{n-1}$.
- **Supuesto clave:** normalidad de la población. Sin ella, este método no vale aunque $n$ sea grande.

### 5.17 V/F: "El histograma de una muestra de más de 100 observaciones tiende a una distribución normal"

**Respuesta.** **Falsa.** Al aumentar el tamaño de la muestra, el histograma se parece cada vez más a la **distribución de la población** de la que salen los datos, sea cual sea: si la población es exponencial, el histograma sigue siendo asimétrico. Lo que se vuelve aproximadamente normal con $n$ grande, por el TCL, es la **distribución de la media muestral**, no la de los datos individuales.

---

## Repaso exprés: las 12 que no pueden fallar

1. **Parámetro vs. estadístico.** El parámetro es fijo y describe a la población. El estadístico varía con la muestra y es una v.a. con distribución muestral. → 1.1, 5.1
2. **Excluyentes ⇒ no independientes**, si las probabilidades son positivas: $P(A\cap B)=0\neq P(A)P(B)$. → 2.1
3. **IC 95 %:** el 95 % de los intervalos posibles cubre a μ. No es "P(μ ∈ este intervalo) = 0,95". → 5.4
4. **Amplitud:** crece con la confianza y con σ, y baja con n. Más angosto es más preciso. Para bajarla sin perder confianza, aumentar n. → 5.5
5. **TCL:** una suma o media de muchas v.a. independientes, con cualquier distribución, es aproximadamente normal. Una suma de normales es normal exacta (propiedad reproductiva). → 4.4
6. **$V(X-Y)=V(X)+V(Y)$**, si son independientes; $V(aX+b)=a^2V(X)$. → 4.1
7. **Poisson ↔ Exponencial:** el número de eventos es $P(\lambda t)$; el tiempo entre eventos es Exp(λ), con media 1/λ. → 3.6
8. **Hipótesis binomiales:** n ensayos independientes, dos resultados, p constante. → 3.4
9. **Uniforme:** igual amplitud, igual probabilidad; media = mediana = (a+b)/2. → 3.8
10. **No rechazar H₀ ≠ aceptarla**, porque β no está controlado. → 5.11
11. **Media vs. mediana:** la media es sensible a los atípicos; con asimetría a derecha, media > mediana. → 1.2
12. **$\hat p = X/n$:** insesgado, consistente y aproximadamente normal por el TCL. → 5.3
