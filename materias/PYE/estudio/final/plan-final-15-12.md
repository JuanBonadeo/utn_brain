# PyE — Plan para la mesa del martes 15/12/2026

**Base del plan:** clasifiqué ejercicio por ejercicio los 34 finales de práctica del Drive de la facu, de 2010 a 2026. La lista de 2020 en adelante tiene 15 archivos, pero 2021-11-16 es una copia de 2020-12-01. Los finales recientes pesan más en la prioridad. Se avanza **en el orden del programa**, de U1 a U5, y cada tema recibe tiempo **según cuánto entra**. Los tres finales más nuevos quedan reservados para los simulacros.

- Lectura base: el resumen del Google Doc ([`fuentes/resumen-pye-gdoc.docx`](../../fuentes/resumen-pye-gdoc.docx)), que sigue el mismo orden de unidades.
- Finales: [`fuentes/finales/`](../../fuentes/finales/) (2020–2026 y teoría). Los de 2010–2018 están en `archivo/Examenes/Finales/Práctica/`.
- Tablas (normal, t, χ²): [`fuentes/tablas/`](../../fuentes/tablas/).
- Los finales **2021-05-18, 2021-08-24, 2021-09-28 y 2021-11-16 tienen solución**, pero **no es de la cátedra**: son los exámenes resueltos de una alumna y tienen errores. Sirven como referencia para autocorregirte, no como respuesta modelo.

## Qué entra (frecuencia en finales)

```
Subtema                                   todos(34)  2020+(15)  últimos 6
PH de la media (z o t)                        24         11        5/6
Binomial                                      21         11
Normal (+ inversa: despejar μ, σ, percentil)  14 (+8)    10 (+5)   4/6
Población / variable / parámetro vs estad.   ~16         10
Poisson (cambio de escala, suma)              19          9
TCL (suma de n v.a. no normales)              20          8  ┐
Combinación lineal / suma de normales         17          8  ┘     6/6
Descriptiva U1 (media, mediana, s, CV, boxplot)  17       8        5/6
Exponencial (+ relación con Poisson)          12          7
Probabilidad total + Bayes                    15          5        1/6  ← en baja
Tamaño de muestra                             13          5
IC de la media (incluye IC "inverso")         10          5
Varianza con χ² (IC o PH)                      9          5
PH de proporción                               8          5        5/6  ← en alza
Uniforme                                       6          5             ← en alza
```

**Inferencia (U5) aparece en los 34 finales, sin excepción.** Lo que casi no entra queda para el final, sólo si sobra tiempo: tabla conjunta y covarianza (una sola vez), p-valor y β/potencia en la práctica (desde 2020 no aparecen; los errores tipo I/II sí entran como teoría), hipergeométrica y geométrica (sólo como teoría: "¿por qué Binomial y no hipergeométrica?").

**Formato actual (2023–2026):** 4 o 5 problemas, sin puntajes a la vista. La teoría va dentro del examen, en un ejercicio de V/F o "Responda". Casi siempre arranca con U1 (histograma o boxplot), siempre trae una suma de v.a. y casi siempre pruebas de hipótesis de media y de proporción. Piden mucho **definir población, variable y parámetro**, decir si un valor es **estadístico o parámetro** y **graficar la región de rechazo**. Los ejercicios se reciclan entre mesas.

## Calendario

Cada día de estudio tiene tres bloques:
- **(A) Teoría y fórmulas, 90 min:** leer el tema en el resumen y pasar las fórmulas a la hoja, que se va completando día a día.
- **(B) Práctica, 90 min:** ejercicios de finales viejos, sin mirar la solución.
- **(C) Preguntas de teoría, 30 min:** las del [banco](teoria/banco-preguntas-teoria.md) que corresponden al tema del día. Tapar la respuesta, contestar y comparar.

Así la teoría se va estudiando junto con cada unidad y no queda toda para el final.

| Día | Tema | Peso |
|---|---|---|
| Dom 6 | U1 Tratamiento de datos + definiciones | alto |
| Lun 7 (feriado) | U2 Probabilidad (rápido) + U3 discretas | alto |
| Mar 8 (feriado) | U3 discretas (mañana) + U3 continuas (tarde) | alto |
| Mié 9 | U4 Sumas de v.a., combinación lineal, TCL | muy alto |
| Jue 10 | U5 Distribuciones muestrales + intervalos de confianza | muy alto |
| Vie 11 | U5 Pruebas de hipótesis | máximo |
| Sáb 12 (gradu Joaco) | **Simulacro 1**: 2026-09-29 (a la mañana) | — |
| Dom 13 | **Simulacro 2**: 2025-05-20 + vuelta completa al banco de teoría | — |
| Lun 14 (licencia 14:00) | **Simulacro 3**: 2025-03-11 (a la mañana) + hoja final | — |
| **Mar 15** | **Final** | — |

### Dom 6 — U1 Tratamiento de datos
- **Leer:** resumen §Tratamiento de datos: medidas de posición y dispersión, cuartiles, regla empírica, box-plot.
- **Foco:** media, mediana y moda desde una tabla agrupada o un histograma (intervalo de la mediana); s y CV; cinco números, RIQ y atípicos con 1,5·RIQ; simetría con media vs mediana; regla empírica.
- **Definiciones:** población, variable (clasificarla), parámetro vs estadístico. Entra en 10 de los 15 finales desde 2020.
- **Ejercicios:**
  - 2021-02-24 #1
  - 2023-11-28 #1
  - 2023-02-14 #3a
  - 2021-05-18 #1, que tiene solución
- **(C) Banco:** 1.1 a 1.10. Primero 1.1 ★★★ (población, variable, parámetro vs estadístico), 1.2 y 1.3.

### Lun 7 — U2 Probabilidad (rápido) + U3 discretas
- **U2, sólo lo que entra (~40 min):**
  - **Excluyentes vs independientes**: es la pregunta de teoría más repetida. Con P(A), P(B) > 0, excluyentes ⇒ no independientes.
  - Probabilidad total + Bayes: un ejercicio, 2024-03-05 #1 o 2021-08-24 #1 (con solución).
  - Sistemas en serie y en paralelo: sólo leerlo.
- **U3 discretas:**
  - Binomial: supuestos, E, V, moda.
  - Poisson con **cambio de escala** (λ por hora → λ por día) y suma de Poisson independientes.
  - v.a. discreta definida por tabla: E y V.
- **Ejercicios:**
  - 2020-12-15 #2
  - 2021-09-28 #2, con solución
  - 2024-03-05 #2
  - 2021-03-09 #2
  - 2021-08-24 #2: sólo la parte de la discreta; el TCL queda para el miércoles
- **(C) Banco:**
  - U2: 2.1 a 2.6. Primero 2.1 ★★★ (excluyentes vs independientes, con la prueba).
  - U3 discretas: 3.1, 3.3, 3.4, 3.5, 3.7, 3.12 y 3.13.

- **Estado al cierre (Lun 7, 21:40):** U1 se terminó a la mañana. U2 quedó hecha de más: 5 ejercicios (2021-09-28 #1, 2024-03-05 #1, 2021-08-24 #1, 2012-02-22 #1 y serie/paralelo de 2016-03-10 #1 y 2016-08-16 #2) y la teoría leída. **U3 discretas no se empezó**: pasa a la mañana del martes. Pendientes: banco U2 2.1–2.6 y banco U1 1.1–1.10 (este último va a la vuelta del Dom 13).

### Mar 8 — U3 discretas (mañana) + U3 continuas (tarde)
Día completo de feriado. Las continuas se recortan a lo que más entra.

**Mañana — U3 discretas (~3 h)**
- **(A) Teoría, 20 min:** `Material teórico V.A.D 2023.pdf` (en `archivo/…/3 - Variables aleatorias…/`), pp. 7–9 (Binomial y sus supuestos) y 12–13 (Poisson y cambio de escala). Hoja: [u3-discretas-sprint](practica/u3-discretas-sprint.md).
- **(B) Ejercicios, en este orden:**
  1. 2024-03-05 #2: está en el sprint.
  2. 2021-09-28 #2: está en el sprint.
  3. 2020-12-15 #2
  4. 2021-03-09 #2
  5. 2021-08-24 #2: E y V de la v.a. dada por tabla y el b) (Binomial). El a) es TCL y queda para el miércoles.
- **(C) Banco, 30 min:** U2 2.1 ★★★ a 2.6 y U3 discretas 3.1, 3.3, 3.4, 3.5, 3.7, 3.12 y 3.13.

**Tarde — U3 continuas (~3 h)**
- **Normal:** estandarizar, y **Normal inversa**, es decir, despejar μ, σ o un percentil. La inversa entró en 2023, 2025 y 2026.
- **Exponencial:** relación con Poisson (tiempo entre eventos) y falta de memoria.
- **Uniforme:** E y V; sacar a y b desde la media y la varianza.
- **Cadena típica:** Normal o Exponencial da una p, y con esa p se arma una Binomial con n piezas.
- **Ejercicios** (los primeros cuatro son obligatorios; el resto, si sobra tiempo):
  - 2023-02-14 #1a
  - 2021-03-09 #1
  - 2020-12-01 #2
  - 2023-02-14 #2
  - 2021-05-18 #2 (la solución es de una alumna)
  - 2021-02-24 #2
- **(C) Banco:** 3.2, 3.6, 3.8, 3.9, 3.10 y 3.11. Primero 3.6 (Poisson ↔ Exponencial) y 3.8 (uniforme).

- **Estado al cierre (Mar 8):**
  - **Discretas, completas:** sprint ej. 1 y 2, 2020-12-15 #2, 2021-03-09 #2 (a y b) y 2021-08-24 #2b con E y V.
  - **Continuas, completas:** las 5 de [u3-continuas-practica](practica/u3-continuas-practica.md) (2021-03-09 #1, 2023-02-14 #1a-b, 2020-12-01 #2, 2023-02-14 #2 y la uniforme de la práctica extra).
  - **No se hicieron:** 2021-05-18 #2 y 2021-02-24 #2. Quedan como repaso, si hay tiempo.
  - **Banco de teoría U2/U3: no se hizo.** Pasa al miércoles o a la revisión del Dom 13.
  - Se creó [errores-frecuentes](errores-frecuentes.md), que se repasa antes de cada tanda. Los más repetidos: conclusión vacía (×5), letras mezcladas (×4), λ y supuestos de la binomial (×3) y cola equivocada (×2).

### Mié 9 — U4 Sumas, combinación lineal y TCL (6 de los últimos 6 finales)
- **Foco:**
  - E y V de aX + bY y de X₁ − X₂: la varianza **suma** también cuando se restan las variables.
  - Propiedad reproductiva de la normal: una suma de normales es normal.
  - **TCL** para la suma o el promedio de n v.a. con distribución desconocida, uniforme o exponencial.
  - Pasar de la suma a la media.
- **Arranque (teoría, 20 min):** U4 teórico 2023 §4.7.2 (propiedad reproductiva de la normal) y §4.7.3 (Binomial y Poisson).
- **Ejercicios:**
  - **Pendientes de ayer:**
    - 2023-02-14 #1c: 5 piezas N(250 ; 7,8027), P(S > 1260) ≈ 0,2833.
    - 2021-08-24 #2a: TCL, E = 1,1 y V = 0,49.
    - 2021-03-09 #2c: enunciar la propiedad reproductiva de Poisson, con la hipótesis de independencia.
  - 2020-12-01 #3 (solución en 2021-11-16 #3)
  - 2021-08-24 #3, con solución
  - 2024-03-05 #3
  - 2023-11-28 #2
  - 2021-03-09 #3
  - 2021-05-18 #3, con solución
  - 2020-12-15 #3
- **(C) Banco:** 4.1 a 4.6. Primero 4.1 ★★★ (propiedades de E y V) y 4.4 ★★★ (TCL: enunciado y aplicación).
- **Se saltea:** tabla conjunta y covarianza (sólo si sobra tiempo: 2020-12-15 #1).

### Jue 10 — U5a Distribuciones muestrales + intervalos de confianza
- **Distribuciones:** de x̄ (z con σ conocida; t con s y población normal), de p̂ y de s² (χ²).
- **Intervalos:**
  - IC de la media.
  - **IC inverso**: sacar x̄, s o el nivel desde un intervalo dado. Entró en 2021 dos veces y en 2026.
  - IC de la proporción.
  - IC de la varianza (χ²).
  - **Tamaño de muestra**, incluida la variante "reducir el error un 20 %".
- **Ejercicios:**
  - 2021-05-18 #4, con solución
  - 2021-08-24 #4, con solución
  - 2021-02-24 #3
  - 2023-11-28 #3 (distribución de x̄ + IC con χ²)
  - 2020-12-01 #4b
- **(C) Banco:** 5.1 a 5.10. Primero 5.1, 5.4 y 5.5, que son ★★★ (parámetro vs estadístico, qué significa el 95 %, amplitud y precisión).

### Vie 11 — U5b Pruebas de hipótesis (el tema que más entra)
- **Procedimiento de 5 pasos:** H₀/H₁, estadístico y su distribución, región de rechazo **graficada**, decisión y conclusión en el contexto del problema.
- **Pruebas:**
  - **Media** con z o con t, uni o bilateral.
  - **Proporción** con aproximación normal. En 2026 también se pidió con la Binomial exacta.
  - **Varianza** con χ².
- **Decidir con el IC** en lugar de la prueba.
- **"No rechazar H₀" ≠ "aceptar H₀".**
- **Errores tipo I y II:** sólo la definición, para teoría.
- **Ejercicios:**
  - 2023-02-14 #3b y #4
  - 2021-03-09 #4
  - 2020-12-15 #4
  - 2021-09-28 #4, con solución
  - 2024-03-05 #4
  - 2021-02-09 #3d
- **Si sobra tiempo:** p-valor y β (2013-03-11 #3 es la prueba completa clásica).
- **(C) Banco:** 5.11 a 5.17. Primero 5.11 ★★★ (no rechazar H₀ ≠ aceptarla) y 5.12 (los 5 pasos).

### Sáb 12 — Simulacro 1 (2026-09-29)
- A la mañana, cronometrado, sin el resumen, con la tabla y la hoja de fórmulas si la dejan usar. Son 5 ejercicios: U1 con boxplot, Exponencial, suma de normales + Binomial, IC inverso + PH, y PH de proporción.
- Corregir enseguida y anotar los errores **por tema**. La tarde queda libre para la gradu.

### Dom 13 — Simulacro 2 (2025-05-20) + teoría
- A la mañana, el simulacro: sólo los ítems de ISI.
- A la tarde:
  1. Rehacer los ejercicios del tema que más falló en los simulacros 1 y 2.
  2. **Vuelta completa al banco**, sólo las ★★★ y ★★, tapando la respuesta. Las que no salgan, marcarlas para el lunes.

### Lun 14 — Simulacro 3 (2025-03-11) + cierre
- A la mañana, el simulacro, que incluye V/F. Ojo: el #4 tiene el enunciado inconsistente (12 trámites / 10).
- A las 14:00, la licencia.
- A la noche, liviano: pasar en limpio la hoja de fórmulas, repasar las preguntas del banco marcadas el domingo y leer el **Repaso exprés** del final del banco. Dormir temprano.

### Mar 15 — Final
- 30 min: hoja de fórmulas y **Repaso exprés** del banco (las 12 que no pueden fallar). Nada nuevo.

## Pendiente de confirmar
- Duración del examen y si se permite hoja de fórmulas (la tabla estadística la dan o se lleva).
- Si el 2025-05-20 sigue marcando "ítems sólo para ISI", qué partes no van para ISI.
