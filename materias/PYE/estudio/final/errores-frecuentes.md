# PyE — Errores frecuentes (final 15/12)

Registro de los errores que aparecen al corregir ejercicios. Se actualiza en cada sesión. **Repasar antes de cada tanda y el día del final.**

`×N` = cantidad de veces que apareció.

## 🔴 Los que más se repiten

| # | Error | Veces | Corrección |
|---|---|---|---|
| 1 | **Falta la conclusión en palabras (o es vacía)** | ×10 | Cada ítem cierra con una frase que **nombra el evento**: "La probabilidad de que pasen 10 días o más entre un accidente y el siguiente es 0,6065." No vale "la probabilidad es de 60,7 %". |
| 2 | **Faltan los supuestos de la binomial** | ×3 | Escribir los "ya que": dos resultados, $\pi$ constante (y de dónde sale), independencia, $n$ fijo. |
| 3 | **Variable con $n$ o $t$ genérico cuando el enunciado lo fija** | ×5 | Parcial 2026-12-01 #2a: "en un lote de $n$ placas" → "en la muestra de **80** placas". Si son 20 impresoras: $Y$ = cantidad, *de las 20*, … y $Y \sim B(n=20;\ \pi)$. Sin $Y_n$. |
| 4 | **Evento impreciso en la definición** | ×3 | Parcial 2026-12-01 #2a: "la placa tiene defectos" → "tiene **al menos un defecto funcional**". Falta "antes de", "menos de", "más de". "Atendidos en 3,5 min" ≠ "atendidos en **menos de** 3,5 min". |
| 5 | **λ: escala, unidad o confusión con la media** | ×3 | $\lambda$ se escala al intervalo ($\lambda t$). Es una **tasa** (por minuto), no un tiempo. Si la media del tiempo es 5 min → $\lambda = 1/5 = 0{,}2$ por min, no 5. |
| 6 | **Letras mezcladas** | ×6 | U5: **α** (alfa, riesgo del intervalo) escrito como λ (lambda, tasa de Poisson); se escribe $z_{1-\alpha/2}$, no $z_{\lambda/2}$ ni $z_{\alpha/2}$ (2021-08-24 #4, en la hoja). $E(X)$ cuando la variable es $T$; $P(A_1)$ por $P(A\mid V_1)$; $T$ mayúscula (v.a.) vs $t$ minúscula (longitud del intervalo): que se distingan en la letra; $P(Z < 240\text{ mm})$: **240 es un valor de $X$**, $Z$ no tiene unidades → $P(Z < z) = 0{,}10$. |
| 7 | **Cola equivocada** (≤ en vez de ≥ o al revés) | ×3 | Garantía: $P(X<t)$ y no $P(Z>x)$; uniforme: $(x-a)/(b-a)$ es $P(X \le x)$, para "superior a" es $(b-x)/(b-a)$. Dibujar la cola antes de calcular. |
| 8 | **No hacer control de razonabilidad** | ×5 | Un resultado de $4\times10^{-16}$ o de 0,2 cuando el promedio sugiere > 0,5 es una alarma: revisar antes de seguir. 2023-02-14 #3d: $S\cdot\sqrt n$ en vez de $S/\sqrt n$ → $t_{obs} = 0{,}092$; el error estándar $s/\sqrt n$ **tiene que ser más chico que $s$**. |
| 9 | **Varianza mal propagada** (varianza usada como desvío, desvíos sumados, $n^2$ en vez de $n$, $\sigma_S = n\sigma$) | ×6 | En sumas: $V(S) = n\,V(X)$ y recién después $\sigma_S = \sqrt{V(S)}$. 2021-08-24 #2a: se usó $0{,}49\cdot\sqrt{30}$ con $0{,}49 = V(X)$; lo correcto es $\sqrt{30\cdot 0{,}49} = 3{,}834$. En la $N(\ ;\ )$ va **σ**, no $\sigma^2$. 2021-08-24 #3: $\sigma_R = 3 + 2 = 5$ en vez de $\sqrt{9+4} = 3{,}6056$. **Escribir siempre la línea de $V(\cdot)$ con los cuadrados antes de sacar σ.** 2020-12-01 #3b: suma de 10 piezas con $10^2 V(Y)$; **una variable × constante → $a^2$; suma de $n$ independientes → $n$.** |

## Notación y definiciones

- Definir sucesos/variables como "Prob de …" → se define el **suceso** o la **variable**, no la probabilidad.
- El parámetro de la Poisson es $\lambda t$: escribir $X_t \sim P(\lambda t = 0{,}2\,t)$, no "$P(\lambda = 0{,}2\,t)$".
- Paralelo: el sistema funciona si funciona **alguno** → unión ($\cup$), no intersección.
- **Parámetro sin definir con palabras** ×2 (U5b ej 1; 2025-05-20 #2a): antes del estimador va el parámetro: "$\mu_i$: resistencia media a la compresión de **todas** las probetas del proveedor $i$, en MPa". Sin eso, el ítem "defina parámetro de interés" queda sin responder.
- **Dos grupos = dos poblaciones** (2025-05-20 #1a): con dos proveedores son dos poblaciones (todas las probetas del proveedor 1; todas las del proveedor 2), y la unidad elemental es la probeta.
- **Unidad de la variable nueva:** si $Y = 100X$ es un costo, $E(Y)$ va en **pesos**, no en mm; $V$ en pesos². Una $N(\ ;\ )$ de $Y$ lleva los parámetros de $Y$, no $N(\mu_X;\sigma_X)$.

## Traducción del enunciado

- "a lo sumo $k$" → $\le k$ (se escribió $\ge$ una vez).
- "al menos $k$" → $1 - P(\le k-1)$: **mostrar el paso del complemento**.
- **"Que ocurra una falla en las primeras $t$ horas" = al menos una**, no exactamente una (final 2026-09-29 #2c): con Poisson es $P(X_{10} \ge 1) = 1 - e^{-10/18} = 0{,}4262$, no $P(X_{10} = 1) = 0{,}3189$. Con la exponencial dada en el enunciado es directo: $P(T \le 10)$. Las dos dan lo mismo porque "la primera falla llega antes de 10 h" ⇔ "en 10 h hay al menos una falla".
- **Leer bien los datos** (×2): "10 min de descanso" era uno por día, no por hora; en 2023-02-14 #1b se usó ±10 en vez de ±15. Antes de calcular, subrayar los números del enunciado y releerlos contra lo cargado en la app.

- **Comparar distribuciones (box-plot o medidas)** (2025-05-20 #1b): se comparó sólo la forma. Siempre los **cuatro ejes**: centro (medianas y medias), dispersión (RIQ, $s$, rango), forma (simetría) y atípicos, cada uno con los números o lo que se lee en el gráfico.
- **V/F sobre un individuo vs. el promedio** (2025-05-20 #1c2): "una probeta del proveedor 1 tendrá mayor resistencia que una del 2" es falso porque las distribuciones **se superponen** (C1 llega abajo hasta ~36, C2 arriba hasta ~54). Justificar con eso, no con "las muestras son aleatorias".

## Condicionales (U2)

- $P(V_3\mid \bar A) \ne 1 - P(V_3\mid A)$. Lo que está detrás de la barra define el universo; el complemento es de lo que está **delante**: $P(\bar V_3\mid A) = 1 - P(V_3\mid A)$.
- Para comparar, $P(C\mid E)$ va contra $P(C\mid \bar E)$, no contra $P(\bar C\mid E)$.
- Verificación de independencia: escribir los números ($0{,}80 \ne 0{,}756$), no sólo "no cumple".

## Continuas

- En una continua $P(X<x) = P(X\le x)$: **nada de 999**.
- Inversa: identificar la cola. "Reemplaza a lo sumo el 5 %" → $P(X < t) = 0{,}05$ (cola **izquierda**), no $P(Z > x) = 0{,}05$.
- El resultado de la inversa sale en la unidad de la variable (horas → horas).
- Redondear hacia el lado que **cumple** la condición: garantía 1088,79 h → **1088 h**.
- **Regla empírica**: sólo para $\mu \pm k\sigma$ con $k = 1, 2, 3$ exactos, y es aproximada. Si el enunciado da una distancia en unidades (15 mm) y no es un múltiplo exacto de $\sigma$ ($15/7{,}8027 = 1{,}92$), se calcula con la normal. Se usó una vez con 15 mm ≈ 2σ.
- "Se alejan en **más** de 15 mm de 250" → **afuera** del intervalo: $P(X<235) + P(X>265)$, no $P(235 \le X \le 265)$.
- Poner la unidad a los parámetros: $\sigma = 7{,}8027$ **mm**.
- **Promedio vs. un componente vs. suma** (final 2026-09-29 #3b): "peso **promedio** entre 12,3 y 12,7" dio 19,74 %, que es $P(12{,}3<X<12{,}7)$ de **un** componente ($z = \pm 0{,}25$ con $\sigma = 0{,}8$). El promedio es $\bar X \sim N(12{,}5;\ 0{,}8/\sqrt{40} = 0{,}1265)$ → $z = \pm 1{,}581$ → **0,8862**. Si se usa la suma $S \sim N(500;\ 0{,}8\sqrt{40})$, los límites también se multiplican por 40: $P(492 < S < 508)$. **Control:** la variable, la media, el desvío y los límites tienen que estar en la misma escala (un componente ≈ 12,5; promedio ≈ 12,5 con desvío chico; suma ≈ 500).

## Inferencia (U5)

- **"Proporción media"** (parcial 2026-12-01 #2a): $\pi$ es una **proporción**, no una media. "$\pi$ = proporción de **todas** las placas … que presentan al menos un defecto funcional".
- **IC unilateral con el signo cambiado** (parcial 2026-12-01 #1d): con $H_a$ de $>$ la cota inferior es $\bar x - t_{n-1;\,1-\alpha}\,s/\sqrt n$, y se sumó: $531 + 8{,}448 = 539{,}448$ en vez de $531 - 8{,}448 = 522{,}552$. **Control: $\bar x$ siempre queda adentro del IC**; $(539{,}45;\ +\infty)$ no contiene a 531.
- **$\sqrt{n-1}$ en el error estándar** (parcial 2026-12-01 #1c, paso 2): $T = \frac{\bar X-520}{S/\sqrt{35}}$; los gl (35) van sólo en el subíndice de la $t$, el error estándar es $S/\sqrt{n} = S/\sqrt{36}$ (en el paso 5 se usó bien).
- **Interpretación del nivel de confianza** ×2 (parcial 2026-12-01 #1d–e: "la $\mu$ va a variar dentro de este intervalo" y "cubre con una confianza del 95 % al dato obtenido": $\mu$ es **fija**, lo que varía es el intervalo, y lo que se cubre es el **parámetro**, no un dato; "con un $\alpha = 0{,}05$" en un IC → "con una confianza del 95 %") (2021-05-18 #4b): lo aleatorio **antes** de la muestra es el **intervalo** $(\bar X \pm \varepsilon)$, y lo que puede quedar adentro o afuera es el **parámetro** $\mu$, que es fijo. Se dijo "96,7 % de chances de que el estimador puntual esté en el IC": está al revés, y además $\bar x$ es el centro del IC, así que está adentro siempre. Fórmula: "Antes de tomar la muestra, la probabilidad de que el intervalo que se va a obtener cubra a $\mu$ es $1-\alpha$. Con la muestra tomada no hay probabilidad: se tiene una confianza de $1-\alpha$ de que el intervalo cubra a $\mu$."
- **Estimador ≠ estimación:** $\bar X$ es el estimador (variable, antes de la muestra); $\bar x = 134{,}5$ es la estimación puntual (número).
- **Tamaño de muestra** (2021-05-18 #4d): $n = 452{,}27$ se redondeó a 452. Se redondea **siempre hacia arriba** (453), porque con 452 el error queda apenas por encima de 3. Y si pregunta "cuántas observaciones **más**", se resta la muestra que ya se tiene: $453 - 100 = 353$.
- **$P(Z<z)$ es $1-\alpha/2$, no $\alpha/2$** (2021-08-24 #4a): se escribió $P(Z<2{,}22)=\alpha/2=0{,}9868$. Atajo: $NC = 1-\alpha = 2\,P(Z<z)-1$.
- **"15 muestras" / "número de muestras"** ×2 (2021-08-24 #4c; 2026-09-29 #4g): es **una** muestra de **tamaño** 15 (15 meses, 15 observaciones). $n$ es el tamaño de la muestra, no la cantidad de muestras.
- **Hoja de fórmulas propia** (revisada el 10/12): decía $z_{0,1}=2{,}33$ → es $z_{0,01}=2{,}33$ ($z_{0,1}=1{,}28$); "si $n<30$ y $\sigma$ desconocido → t" → en la cátedra la t se usa con $\sigma$ desconocido y población normal, **para cualquier $n$**; los dos IC de $\mu$ escritos con "=" entre sí, cuando son casos distintos.
- **Semiamplitud mal leída** (2026-09-29 #4c): se tomó $\varepsilon = 6$ en vez de $(75{,}6-72{,}4)/2 = 1{,}6$ y salió $s = 14{,}77$ en vez de $3{,}94$. Se empezó a verificar reemplazando en el IC y se tachó: **terminar esa verificación** ($74 + 2{,}4377\cdot 14{,}77/6 = 80 \ne 75{,}6$) lo hubiera detectado.
- **Percentil de t con α en el subíndice** ×2 (2026-09-29 #4c: $t_{35;\,0{,}02}$ → $t_{35;\,0{,}99}$; 2025-03-11 #2: el **estadístico** escrito como $T_{\alpha=0,05;\,gl=34}$). El estadístico es $T = \frac{\bar X-\mu}{S/\sqrt n} \sim t_{n-1}$; el percentil es $t_{n-1;\,1-\alpha/2}$: son cosas distintas.
- **Columna equivocada en la tabla t** ×2. 2025-03-11 #2b: para 95 % se usó $1{,}6909$ (columna 0,95) en vez de $2{,}0322$ (0,975). 2020-12-01 #4a: para **99 %** se usó $2{,}0452$ (columna 0,975, que es la del 95 %) en vez de $2{,}7564$ (0,995). Regla: columna $= 1-\alpha/2$; 90 %→0,95, 95 %→0,975, 98 %→0,99, 99 %→0,995. **Escribir la cuenta $1-\alpha/2 = \ldots$ antes de ir a la tabla.**
- **Distribución del estimador** ×2 (2025-05-20 #2a: $\bar X_i = X_{i1} + \dots + X_{i25}$ sin dividir por 25: eso es la **suma**; $\bar X = \frac{1}{n}\sum X_j$) (2026-09-29 #4b): se escribió $\bar X \sim N(\mu\cdot n;\ \sigma/\sqrt n)$ (la media de $\bar X$ es $\mu$; $n\mu$ es la de la **suma**) y se justificó con TCL por "$n = 36 > 30$". Con población **normal** es la **propiedad reproductiva** (exacta, cualquier $n$), y con $\sigma$ desconocido el estadístico es $T = \dfrac{\bar X-\mu}{S/\sqrt n} \sim t_{n-1}$. Supuestos: población normal y muestra aleatoria simple.
- **"Explique" sin justificación** (2026-09-29 #4g): no alcanza con "el IC se achica"; hay que decir por qué ($\sqrt n$ en el denominador de $\varepsilon$).
- **T no es el estimador** (2023-02-14 #3c): se escribió "hay que usar el estimador T". El **parámetro** es $\mu$ (dureza media de **todas** las piezas del proceso), el **estimador** es $\bar X$, y $T = \dfrac{\bar X-\mu}{S/\sqrt n}$ es el **estadístico** (pivote) que se arma con $\bar X$ para hacer inferencia cuando $\sigma$ es desconocido. Respuesta completa: parámetro, estimador, distribución de $\bar X$ (o de $T$) con parámetros, y la justificación ("ya que").
- **Pasos de la PH mezclados** (2023-02-14 #3d): en el paso 2 se calculó el valor observado. Paso 2 = **definir** el estadístico con $\mu_0$ (no $\mu$) y su distribución bajo $H_0$: $T = \dfrac{\bar X-3}{S/\sqrt{40}} \sim t_{39}$. El número $t_{obs}$ va en el paso 5, después de fijar la región de rechazo.
- **TCL con $n$ chico** (2020-12-15 #4, cables): "al ser $n \ge 20$ aplicamos TCL". Con $n = 20$ **no alcanza** para el TCL. Hay que **suponer población normal** y entonces $\bar X \sim N(\mu;\ \sigma/\sqrt{20})$ es exacta (propiedad reproductiva); con $\sigma$ desconocido, $T \sim t_{19}$, que también exige normalidad. Regla: $n \ge 30$ → TCL (aprox.); $n < 30$ → escribir "suponiendo $X$ normal".
- **$T$ vs $t_{obs}$ y distribución omitida** (2020-12-15 #4): se escribió "estadístico $T_{obs} = \frac{\bar x-\mu_0}{S/\sqrt n}$" sin distribución. El **estadístico** es la variable $T = \frac{\bar X-\mu_0}{S/\sqrt n} \sim t_{n-1}$ (mayúsculas); $t_{obs} = \frac{\bar x-\mu_0}{s/\sqrt n}$ es el **número** (minúsculas), y va en el paso 5. Sin la distribución no hay valor crítico.
- **Población sin la condición del enunciado** ×4 (parcial 2026-12-01 #2a: "todas las placas fabricadas por una empresa" → **después de las mejoras en la línea de montaje**) (parcial 2026-12-01 #1a: "todos los ejes fabricados por una empresa" → son los ejes fabricados **con el nuevo tratamiento térmico**; el 520 y el 24 son del proceso viejo) (2021-03-09 #4a: "todos los trabajos ejecutados por operarios de la oficina" → son todas las ejecuciones de ese trabajo **por el empleado recién incorporado**; la sospecha es sobre él) (2020-12-15 #4): "cables producidos en la fábrica" → son los cables producidos **con la nueva técnica**; el 90 y el 5 son del proceso viejo.
- **Hipótesis con $\mu_0$ y Ha al revés** ×2 (2020-12-15 #4a; 2021-03-09 #4b, otra vez $\mu_0 = 5$ vs $\mu_0 \ne 5$ y "$\mu_0$ = la media poblacional es el parámetro"): se planteó $\mu_0 = 90$ vs $\mu_0 < 90$ cuando el enunciado dice "se aspira a que la resistencia media sea **incrementada**". Las hipótesis son sobre el **parámetro** $\mu$ ($\mu_0 = 90$ es un número fijo): $H_0)\ \mu = 90$, $H_a)\ \mu > 90$. Ha = lo que se quiere probar, **copiando la dirección del verbo del enunciado** (aumentar → $>$).
- **Fila de la tabla t: gl = n − 1** ×2 (2020-12-15 #4a; 2021-03-09 #4: $T \sim t_{11}$ con $n = 11$ → es $t_{10}$, y después se usó $t_{10}$ en el paso 4, inconsistente): con $n = 20$ son **19** gl ($t_{19;\,0,95} = 1{,}7291$). Se escribió $t_{29}$ y apareció 1,6991, que es $t_{29;\,0,95}$. Escribir siempre $t_{n-1;\,1-\alpha}$ completo: $t_{19;\,0,95}$.
- **PH sin cerrar** (2020-12-15 #4a): terminó en "rechazamos H0". Falta la frase en contexto que **responde la pregunta**: "Sí. Con un nivel de significación de 0,05, hay evidencia para afirmar que la resistencia media de los cables fabricados con la nueva técnica es mayor a 90 kg."
- **Tabla de χ² en una prueba t** (2021-03-09 #4b): como valores críticos de la t se pusieron 3,247 y 20,4832, que son $\chi^2_{10;\,0,025}$ y $\chi^2_{10;\,0,975}$. Para la media: $\pm t_{10;\,0,975} = \pm 2{,}2281$ (la t es **simétrica**: un solo número con ±). Los dos números distintos y positivos son de la $\chi^2$ (varianza). **El estadístico del paso 2 decide la tabla.**
- **Región de rechazo escrita al revés** ×2 (2025-05-20 #2c: con $H_a)\ \mu > 45$ se escribió "$t_{obs} > t_{24;\,0,95} = t_{obs} < -1{,}7109$" y se pintó la cola **izquierda**; el centro de la $t$ se rotuló $\bar x$, y es 0. La región va del lado de $H_a$: $>$ → derecha, $t_{obs} > 1{,}7109$) (2021-03-09 #4b): "$|t_{obs}| > t_{10;0,975}$ ó $t_{10;0,025} \le t_{obs} \le t_{10;0,975}$": la segunda es la región de **no** rechazo. Escribir sólo: se rechaza $H_0$ si $t_{obs} < -2{,}2281$ o $t_{obs} > 2{,}2281$.
- **α = 0,5** (2021-03-09 #4b): es 0,05. Un α de 0,5 rechazaría la mitad de las veces siendo $H_0$ cierta.
- **Conclusión invertida** ×3 (14/12, duda: "si cae en la región de rechazo, lo que se quería demostrar no se pudo demostrar" → es al revés: **cae en la región = se rechaza $H_0$ = se demuestra $H_a$**, que es lo que se quería probar) (2025-05-20 #2c: con $H_a)\ \mu > 45$ se concluyó "la resistencia media es **menor** que 45" para el proveedor 2 y "no se rechaza" para el 1, que sí rechazaba con $t_{obs} = 2{,}66 > 1{,}7109$. Una prueba con $H_a$ de $>$ sólo puede concluir "es mayor" o "no hay evidencia de que sea mayor"; **nunca** "es menor") (2021-03-09 #4b): "como no se rechaza, podemos afirmar que es distinto a 5". Es al revés: lo que se quiere afirmar está en $H_a$, y **sólo rechazar $H_0$ permite afirmar $H_a$**. No rechazar → "**no** hay evidencia suficiente para afirmar $H_a$". Regla: rechazo ⇒ afirmo $H_a$; no rechazo ⇒ no puedo afirmar nada (ni $H_a$ ni $H_0$).
- **PH de proporción: binomial, no $Z$** (duda del 14/12, ejercicio de timeouts inventado): la hoja propia trae $Z = \frac{f_r-\pi_0}{\sqrt{\pi_0(1-\pi_0)/n}}$. La cátedra hace la prueba **directo con la binomial**: "trabajando directamente con la distribución binomial sin necesidad de definir ninguna fórmula aproximada" (Teórico U5 2024, PH de proporción). Estadístico $Y \sim Bi(n;\ \pi_0)$, región $Y \ge y_c$ (o $\le$) y **α real**. Cola derecha en la app: $y_c$ = percentil + 1, verificar $P(Y \ge y_c) \le \alpha$. La $Z$ queda sólo como control; cerca del borde puede discrepar (timeouts: $z_{obs} = 1{,}633$ vs 1,645, p-valor 0,051 aprox. vs 0,072 exacto). La fórmula aproximada **sí** es la de la cátedra para el **IC** ($f_o \pm z\sqrt{f_o(1-f_o)/n}$).
- Truco del IC inverso: $\bar x$ = punto medio de los extremos, $\varepsilon$ = semiamplitud. **Sólo** en intervalos simétricos (μ con z o t, π aproximada); el de $\sigma^2$ con $\chi^2$ no está centrado en $s^2$.

## Calculadora

- **Punto decimal**, no coma (la coma rompió $\pi = 0{,}05$ y $\lambda = 0{,}1$).
- Verificar los parámetros que repite la línea del resultado.
- **Modo SD (fx-82MS):** la frecuencia va con `SHIFT ,` (`;`), no con el punto. Cargar mal un punto medio no cambia $n$ (2021-02-24: 130 cargado dos veces en lugar de 130 y 190 → $\bar x = 375{,}23$ y $s = 128{,}59$ en vez de 379,66 y 120,82): además de $n$, controlar $\Sigma x$ contra la cuenta a mano o el control de razonabilidad.
- **App de distribuciones: percentil vs probabilidad** (2025-05-20 #2c): para el crítico de la t se cargó 0,95 en el campo $x$ con «P(X ≥ x)», y la app devolvió una **probabilidad** (0,1758), no el percentil. Para un **valor crítico** hay que usar el cálculo inverso (dar la probabilidad y que devuelva $x$): $t_{24;\,0,95} = 1{,}7109$. Regla: 0,95 o 0,05 son **probabilidades**; nunca van en el campo $x$. Control: el crítico de una t al 5 % unilateral está entre 1,64 y 1,8 para gl ≥ 10.
- En la web que usamos, **Exp toma la media** (5), no la tasa. Ante la duda, control de razonabilidad o calcular $1 - e^{-\lambda t}$ a mano.

## Hábitos

- Arrastrar **4 decimales** (0,5034, no 0,503), sobre todo si el resultado se reutiliza como $\pi$ en otro ítem.
- **Error estándar con calculadora, no a ojo** (2025-05-20 #2c): $5{,}57/\sqrt{25} = 1{,}114$, se puso 1,15 → $t_{obs} = -4{,}652$ en vez de $-4{,}8025$.
- No calcular lo que no se pide (V, σ) en el final: tiempo perdido y riesgo de errores.

## Checklist antes de entregar cada ítem

1. ¿Variable definida con palabras, unidad y $n$/$t$ concretos?
2. ¿Distribución con **parámetros** y supuestos ("ya que")?
3. ¿La frase del enunciado está bien traducida (≤, ≥, complemento)?
4. ¿4 decimales?
5. ¿Conclusión en palabras?
6. **PH:** ¿el signo de $H_a$, el lado de la región, el signo del crítico y el gráfico dicen lo mismo? ($>$ → derecha → $+t_{n-1;\,1-\alpha}$; en la app, $P(X\le x) = 1-\alpha$). ¿La conclusión habla de $H_a$?

## Log

- 2026-12-08: creado con los errores de U2 (lun 7) y U3 discretas/continuas (mar 8).
- 2026-12-09: U4, error 9 (varianza usada como desvío en el TCL; desvíos sumados en la obra A+B; $10^2$ en vez de 10 en la suma de piezas; ej 8: $\sigma_S = 35\cdot 1$ en vez de $\sqrt{35}$; ej 9: "presupuesto insuficiente" escrito como $S<58000$ en vez de $S>58000$; ej 10: $\sigma_U = \sqrt8 + 8$ en vez de $\sqrt{8+64}$).
- 2026-12-10: U5a. Interpretación del nivel de confianza al revés (estimador dentro del IC en vez de IC cubriendo a μ); α escrita como λ. Tamaño de muestra redondeado hacia abajo y sin restar las 100 ya tomadas. Ej 2: $P(Z<z)$ igualada a $\alpha/2$; "15 muestras" por muestra de tamaño 15. Ej 3: ε mal leída (6 por 1,6) sin control, $t_{35;0,02}$, $\bar X \sim N(n\mu;\ldots)$ con TCL en vez de reproductiva + t, g sin justificar. Ej 4: columna 0,95 en vez de 0,975; T con α de subíndice; sin conclusión. Ej 5: columna 0,975 para un 99 %.
- 2026-12-11: U5b. Ej 1: T llamado estimador (es $\bar X$); faltó definir el parámetro $\mu$; $\bar x$ redondeada a 3,2. Ej 1d: $S\cdot\sqrt n$ en el denominador ($t_{obs}=0{,}092$ en vez de 3,697) y $t_{obs}$ calculado en el paso 2.
- 2026-12-11: U5b ej 2 (a₀): TCL con n = 20 en vez de suponer normalidad; $T_{obs}$ con $\bar x$ como estadístico y sin distribución; población sin "nueva técnica"; $\approx(\ ;\ )$ sin la N.
- 2026-12-11: U5b ej 2a paso 1: $\mu_0$ en las hipótesis y Ha con $<$ cuando se pide probar un aumento.
- 2026-12-11: U5b ej 2a pasos 2–5: $t_{29}$ escrito en vez de $t_{19}$ (1,6991 vs 1,7291); sin conclusión en contexto (#1 → ×10); siguen $\mu_0$ en las hipótesis y el TCL con n = 20.
- 2026-12-11: U5b ej 3 (operario): población genérica de la oficina; $\mu_0$ como parámetro (×2); $t_{11}$ por $t_{10}$ (×2); α = 0,5; valores críticos de la χ² (3,247 / 20,4832) en la prueba t; región de rechazo con la de no rechazo; $s\sqrt n$ escrito en la fórmula (el número 0,969 estaba bien).
- 2026-12-11: U5b ej 3b: conclusión invertida (no rechazar H0 leído como "se puede afirmar Ha").
- 2026-12-13: simulacro 2025-05-20 #2c: en la app se cargó 0,95 como $x$ (dio la probabilidad 0,1758) en lugar de pedir el percentil $t_{24;\,0,95}=1{,}7109$.
- 2026-12-13: simulacro 2025-05-20 ej 1–2: dos poblaciones escritas como una; comparación de distribuciones sólo por forma; V/F del individuo justificado con "muestras aleatorias"; parámetro sin definir; $\bar X$ escrito como suma sin /25; región de rechazo y gráfico del lado izquierdo con $H_a$ de $>$; $5{,}57/5 = 1{,}15$; conclusiones invertidas ("menor que 45" con $H_a$ de $>$; no rechazo para el proveedor 1).
- 2026-12-14: duda conceptual: se leyó "cae en la región de rechazo" como "no se pudo demostrar lo que se quería" (conclusión invertida → ×3).
- 2026-12-14: parcial 3 del 01/12/2026, ej 1: población sin "con el nuevo tratamiento" (×3); $\bar X \approx (\mu;\ \sigma/\sqrt n)$ sin la $N$; $S/\sqrt{35}$ en el paso 2; cota inferior del IC unilateral sumando ($539{,}45$ en vez de $522{,}55$) sin control; interpretación con "$\mu$ varía" y "cubre al dato"; e) sin la segunda parte (qué se pierde) y f) sin hacer. La PH del c) quedó bien: hipótesis, crítico 1,6896, región a la derecha, gráfico, $t_{obs} = 2{,}2$ y conclusión sobre $H_a$.
- 2026-12-14: parcial 3 del 01/12/2026, ej 2 a–b: población sin "con las mejoras" (×4); evento "tiene defectos" sin "al menos un defecto funcional"; "proporción media"; $Y$ "en un lote de $n$" en vez de la muestra de 80; en a) faltó la distribución **bajo $H_0$**, $Bi(80;\ 0{,}10)$. b) bien: $P(Y\le 2) = 0{,}0107$ con frase.
- 2026-12-15: final 2026-09-29 #2c: "una falla en las primeras 10 h" leída como exactamente una ($P(X_{10}=1)=0{,}3189$) en vez de al menos una ($0{,}4262$). El planteo con Poisson $X_t \sim P(\lambda t)$ y $\lambda t = 10/18$ estaba bien.
- 2026-12-15: final 2026-09-29 #3b: 19,74 % (probabilidad de **un** componente) en vez de 0,8862 para el **promedio**; mezcla de escalas entre $X$, $\bar X$ y $S$.
