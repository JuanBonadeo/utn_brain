# PyE — U1: fórmulas y práctica para el final

> Todo lo que hay que saber hacer en el ejercicio de U1 del final: las fórmulas, la receta para cada tipo de ítem, los chequeos rápidos y las respuestas redactadas. Al final están los errores que aparecieron practicando.

## 1. Hoja de fórmulas

**Notación:** $n$ = tamaño de la muestra, $N$ = tamaño de la población, $x_k$ = punto medio del intervalo $k$.

| Qué | Datos sueltos | Datos agrupados |
|---|---|---|
| Frecuencia relativa | — | $f_k = n_k / n$ |
| Acumuladas | — | $N_k = n_1 + \dots + n_k$, $\quad F_k = N_k / n$ |
| Media | $\bar x = \dfrac{\sum x_i}{n}$ | $\bar x = \dfrac{\sum x_k\, n_k}{n}$ |
| Varianza muestral | $s^2 = \dfrac{\sum (x_i-\bar x)^2}{n-1}$ | $s^2 = \dfrac{\sum (x_k-\bar x)^2\, n_k}{n-1}$ |
| Varianza (fórmula corta) | $s^2 = \dfrac{\sum x_i^2 - n\bar x^2}{n-1}$ | $s^2 = \dfrac{\sum x_k^2\, n_k - n\bar x^2}{n-1}$ |
| Desvío | $s = \sqrt{s^2}$ | ídem |

La fórmula corta tiene menos restas, pero pierde precisión si redondeás mucho $\bar x$.

| Medida | Fórmula | Para qué |
|---|---|---|
| Rango | $R = x_{max} - x_{min}$ | Amplitud total. Muy sensible a un extremo |
| Rango intercuartílico | $RIQ = q_3 - q_1$ | Ancho del 50 % central. Resistente |
| Coeficiente de variación | $CV = \dfrac{s}{\bar x}\cdot 100\%$ | Dispersión relativa, sin unidades. Para comparar |
| Puntaje z | $z = \dfrac{x - \bar x}{s}$ | A cuántos desvíos de la media está un dato |
| Límites del box-plot | $LI = q_1 - 1{,}5\,RIQ$, $\quad LS = q_3 + 1{,}5\,RIQ$ | Fuera de $[LI ; LS]$ es atípico |
| Media combinada | $\bar x = \dfrac{n_1\bar x_1 + n_2\bar x_2}{n_1+n_2}$ | Unir dos grupos |
| Transformación $y = a x + b$ | $\bar y = a\bar x + b$, $\quad s_y = \lvert a\rvert\, s_x$, $\quad s_y^2 = a^2 s_x^2$ | El $+b$ no dispersa |
| Regla empírica | $\bar x \pm s \approx 68\%$, $\quad \bar x \pm 2s \approx 95\%$, $\quad \bar x \pm 3s \approx 99{,}7\%$ | Sólo campanular y sin los datos |
| Chebyshev | $P(\lvert X-\mu\rvert < k\sigma) \ge 1 - \dfrac{1}{k^2}$ | Cualquier distribución |

**Posición en datos sueltos ordenados** (criterio de la cátedra: "el menor valor que acumula al menos el …%"):

- **Mediana:** con $n$ impar, el dato de la posición $\frac{n+1}{2}$. Con $n$ par, el promedio de los dos centrales.
- **$q_1$ y $q_3$:** el primer dato que acumula al menos el 25 % o el 75 %. Ejemplo con 12, 13, 14, 15, 50: $q_1 = 13$ y $q_3 = 15$.
- **Moda:** el valor que más se repite.

## 2. La tabla de trabajo

Con datos agrupados, armá siempre esta tabla. Las dos últimas columnas son las que hacen falta para la media y el desvío.

| Intervalo | $x_k$ | $n_k$ | $f_k$ (%) | $N_k$ | $F_k$ (%) | $x_k \cdot n_k$ | $(x_k-\bar x)^2\, n_k$ |
|---|---|---|---|---|---|---|---|
| … | punto medio | dato | $n_k/n$ | acumula $n_k$ | acumula $f_k$ | | se llena después de calcular $\bar x$ |
| **Total** | | $n$ | 100 | | | $\sum$ | $\sum$ |

- **Orden de llenado:** $x_k$ → $f_k$ → $N_k$ → $F_k$ → $x_k n_k$ → $\bar x$ → última columna → $s^2$ → $s$ → $CV$.
- La tabla **nunca se reordena por $n_k$**. Va en el orden de la variable, de menor a mayor. El orden por frecuencia es el del diagrama de Pareto, para variables cualitativas.
- Controles: $\sum n_k = n$, $\sum f_k = 100\%$, la última $N_k$ vale $n$ y la última $F_k$ vale 100 %.

## 3. Receta por tipo de ítem

### a) "Defina población y variable. Clasifíquela. ¿Muestra o población?"

- **Población:** todas las unidades sobre las que se quiere concluir. No es "los 40 que se midieron".
- **Unidad elemental:** cada pieza, vehículo, empresa…
- **Variable:** $X$ = [característica] **de cada** [unidad elemental], con la unidad si el enunciado la da. Después, el tipo: cualitativa, cuantitativa discreta (cuenta) o continua (mide).
- **¿Muestra?** Sí, si se observó una parte. Justificá: "se observaron 100 vehículos de todos los que pasan por ese punto".

### b) Histograma

- **Eje x:** la variable, con su unidad, y los límites de los intervalos marcados.
- **Eje y:** la frecuencia absoluta $n_k$ (o la relativa $f_k$).
- Las barras van **pegadas**, porque la variable es continua. Si la amplitud es la misma, la altura es la frecuencia. Si no, se usa el área.
- Otros gráficos para continuas: polígono de frecuencias, polígono de frecuencias acumuladas, tallo y hoja, box-plot.

### c) Medidas de posición con datos agrupados: se contesta con un intervalo

| Medida | Cómo se ubica | Cómo se justifica |
|---|---|---|
| Moda $\hat x$ | intervalo de mayor $n_k$ | "es el intervalo de mayor frecuencia ($n_k = 42$)" |
| Mediana $\tilde x$ | primer intervalo con $F_k \ge 50\%$ | "$F_k$ pasa de 30 % a 72 %: ahí se acumula el 50 %" |
| $q_1$ | primer intervalo con $F_k \ge 25\%$ | igual, con el 25 % |
| $q_3$ | primer intervalo con $F_k \ge 75\%$ | igual, con el 75 % |
| Media $\bar x$ | se calcula y se busca en qué intervalo cae | ojo con los bordes (ver abajo) |

**Los bordes de los intervalos.**

- $[a ; b)$: el valor $b$ cae en el intervalo **siguiente**. Por eso, si $\bar x = 3{,}2005$ con intervalos $[3{,}0 ; 3{,}2)$ y $[3{,}2 ; 3{,}4)$, la media está en $[3{,}2 ; 3{,}4)$.
- $(a ; b]$: el valor $b$ cae en el intervalo **propio**. Con $104 < x \le 110$, un auto a 110 exactos no supera el límite.

### d) Proporciones desde la tabla

| Pregunta | Cómo se calcula |
|---|---|
| "menor a $b$" | $F_k$ del intervalo que **termina** en $b$ |
| "mayor a $a$" | $1 - F_k$ del intervalo que **termina** en $a$, o sumar los $n_k$ de arriba |
| "entre $a$ y $b$" | sumar los $n_k$ de los intervalos que están entre $a$ y $b$, y dividir por $n$ |

Ejemplo: 300 probetas, y el primer intervalo $[200 ; 230)$ tiene 10. Las de resistencia mayor a 230 son $(300 - 10)/300 = 96{,}67\%$.

Si un límite cae **adentro** de un intervalo, se reparte en forma proporcional al ancho, suponiendo que los datos están uniformes adentro del intervalo. Es una aproximación, y hay que decirlo.

### e) Media, desvío y coeficiente de variación

- La media se pondera por $n_k$ y se divide por $n$, **no** por la cantidad de intervalos.
- En la varianza, cada resta va **al cuadrado** antes de multiplicar por $n_k$. Se divide por $n - 1$.
- Escribí siempre la **unidad**: $\bar x = 315{,}9$ kN/m², $s = 48{,}06$ kN/m². El CV va en %.
- **Rango con datos agrupados:** no se puede calcular exacto. Como mucho vale el límite superior del último intervalo menos el inferior del primero.

### f) Forma de la distribución

```
x̂ < x̃ < x̄   →  cola a la derecha    →  asimétrica a DERECHA
x̄ < x̃ < x̂   →  cola a la izquierda  →  asimétrica a IZQUIERDA
x̄ ≈ x̃ ≈ x̂   →  simétrica
```

**La media apunta hacia la cola.** En el histograma, la cola es el lado donde las barras bajan de a poco y se estiran.

En un box-plot, la distribución es asimétrica a derecha si:
- $q_3 - \tilde x > \tilde x - q_1$, es decir, la mitad derecha de la caja es más larga;
- y el bigote derecho es más largo que el izquierdo.

Para asimetría a izquierda es al revés.

### g) Box-plot con medidas resumen

1. Calculá $RIQ = q_3 - q_1$.
2. Calculá $LI = q_1 - 1{,}5\,RIQ$ y $LS = q_3 + 1{,}5\,RIQ$.
3. Compará el mínimo con $LI$ y el máximo con $LS$. Es atípico sólo lo que queda **fuera**. Si un valor cae exactamente en el límite, no lo es.
4. Dibujá la caja de $q_1$ a $q_3$, con una línea en $\tilde x$, y los bigotes hasta el último valor no atípico. Si sólo tenés las medidas resumen y hay un atípico, el bigote va hasta el límite y el atípico se marca como un punto. Esto es criterio general.

**Ejemplo de práctica**, armado sin usar ningún final: mínimo 10, $q_1 = 20$, $\tilde x = 24$, $q_3 = 32$, máximo 60.

- $RIQ = 12$, $LI = 20 - 18 = 2$ y $LS = 32 + 18 = 50$.
- El 60 es atípico; el 10 no.
- $q_3 - \tilde x = 8 > \tilde x - q_1 = 4$ y el bigote derecho es largo: es asimétrica a derecha.

**Cómo se leen los cuartiles:** debajo de $q_1$ queda el 25 % de los datos, entre $q_1$ y $q_3$ el 50 %, y por encima de $q_3$ el 25 %. "El 75 % tarda más que $q_1$" es verdadero.

**Para comparar dos grupos:** la posición se compara con la mediana o la media, y la dispersión con **más de una medida**: RIQ, desvío y CV. Si las medias son muy distintas o las unidades no coinciden, la dispersión se compara con el CV.

### h) Regla empírica: ¿se puede usar?

- **Sí**, si la distribución es aproximadamente simétrica y campanular y **no tenés los datos**.
- **No**, si es claramente asimétrica (media muy corrida respecto de la mediana, un bigote mucho más largo) o si tenés los datos. En ese caso, se calcula el intervalo y se cuentan los datos.

## 4. Chequeos rápidos antes de seguir

- **La media** tiene que caer dentro del rango de los datos, cerca de donde están las barras más altas. Si da algo como 18 con datos entre 100 y 580, dividiste mal.
- **El desvío** en una distribución con forma de campana suele andar entre $\frac{1}{6}$ y $\frac{1}{4}$ del rango. Si te da 3,3 con datos de 200 a 410, hay un error. Esto es conocimiento general, no sale del material de la cátedra.
- **Las desviaciones sin elevar al cuadrado** suman cero. Si la suma te da casi cero, te olvidaste el cuadrado.
- **Media contra histograma:** si la media te queda del lado contrario a la cola, revisá.

## 5. Respuestas redactadas para copiar el formato

**Población y variable.**

> Población: todas las piezas producidas por el proceso. Variable: X = dureza de una pieza; cuantitativa continua.

**¿Parámetro o estadístico?**

> Es un estadístico, porque se calculó con los datos de la muestra; con otra muestra tomaría otro valor. El parámetro correspondiente es μ, la media de toda la población, que es fija pero desconocida.

**¿Es correcto decir que μ = 3,2?**

> No. 3,2 es x̄, una estimación puntual de μ. Para afirmar algo sobre μ hay que hacer inferencia, por ejemplo un intervalo de confianza.

**Media vs mediana.**

> La media (379,66 kWh) es menor que la mediana, que se encuentra en [400 ; 460). La distribución es asimétrica a izquierda: unas pocas empresas tienen consumos muy bajos, que arrastran a la media hacia ese lado porque es sensible a los extremos. La mediana depende sólo de la posición central y no se ve afectada.

**Coeficiente de variación.**

> CV ≈ 6,5 %: el desvío es el 6,5 % de la media. La dispersión relativa es baja y los datos son homogéneos alrededor de la media.

**Verdadero o falso con $\bar x \pm k s$.**

> x̄ − 3s = 171,72 y x̄ + 3s = 460,08. Todos los datos están entre 200 y 410, así que el intervalo contiene el 100 % de la muestra: verdadero.

## 6. Errores que aparecieron practicando

| Error | Lo correcto |
|---|---|
| Nombrar la asimetría por el lado del pico, por ejemplo "media > mediana, asimétrica a izquierda" | Por el lado de la cola: media > mediana es asimétrica a **derecha** |
| Media = suma de puntos medios / cantidad de intervalos | $\sum x_k n_k / n$ |
| Varianza sin elevar al cuadrado | $(x_k - \bar x)^2 \cdot n_k$ |
| "Mayor a 230" leído con la $F_k$ | $F_k$ acumula desde abajo; "mayor a" es $1 - F_k$ |
| Proporción "mayor a 110" contando sólo el último intervalo | Todos los intervalos por encima de 110 |
| Regla empírica para refutar un 100 % teniendo los datos | Calcular el intervalo y contar |
| CV "indica cómo es la distribución" | Indica la dispersión relativa; la forma sale de media vs mediana |
| Mediana con $[a ; b)$ en un ejercicio con $(a ; b]$ | Copiar la forma de los intervalos del enunciado |
| Sobrescribir un resultado bien calculado (106,94 → 106,48) | Si una cuenta da bien, no la cambies sin rehacerla |
| Responder sólo la cuenta | Falta "¿qué información da?": interpretar en el contexto |
