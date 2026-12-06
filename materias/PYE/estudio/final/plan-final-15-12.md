# PyE — Plan para la mesa del martes 15/12/2026

**Base del plan:** clasifiqué ejercicio por ejercicio los 34 finales de práctica del Drive de la facu, de 2010 a 2026. La lista de 2020 en adelante tiene 15 archivos, pero 2021-11-16 es una copia de 2020-12-01. Los finales recientes pesan más en la prioridad. Se avanza **en el orden del programa**, de U1 a U5, y cada tema recibe tiempo **según cuánto entra**. Los tres finales más nuevos quedan reservados para los simulacros.

- Lectura base: el resumen del Google Doc ([`fuentes/resumen-pye-gdoc.docx`](../../fuentes/resumen-pye-gdoc.docx)), que sigue el mismo orden de unidades.
- Finales: [`fuentes/finales/`](../../fuentes/finales/) (2020–2026 y teoría). Los de 2010–2018 están en `archivo/Examenes/Finales/Práctica/`.
- Tablas (normal, t, χ²): [`fuentes/tablas/`](../../fuentes/tablas/).
- Los finales **2021-05-18, 2021-08-24, 2021-09-28 y 2021-11-16 tienen solución**. Sirven para autocorregirte mientras practicás.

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

Cada día son dos bloques de unos 90 min: **(A)** leer el tema en el resumen y armar las fórmulas en la hoja; **(B)** ejercicios de finales sin mirar la solución. La hoja de fórmulas se va completando día a día.

| Día | Tema | Peso |
|---|---|---|
| Dom 6 | U1 Tratamiento de datos + definiciones | alto |
| Lun 7 (feriado) | U2 Probabilidad (rápido) + U3 discretas | alto |
| Mar 8 (feriado) | U3 continuas | alto |
| Mié 9 | U4 Sumas de v.a., combinación lineal, TCL | muy alto |
| Jue 10 | U5 Distribuciones muestrales + intervalos de confianza | muy alto |
| Vie 11 | U5 Pruebas de hipótesis | máximo |
| Sáb 12 (gradu Joaco) | **Simulacro 1**: 2026-09-29 (a la mañana) | — |
| Dom 13 | **Simulacro 2**: 2025-05-20 + teoría + repaso de errores | — |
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
- **Teoría:** media vs mediana ante atípicos; CV invariante a cambios de escala; parámetro fijo vs estadístico variable.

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
- **Teoría:** supuestos de la Binomial; por qué Binomial y no hipergeométrica (población grande).

### Mar 8 — U3 continuas
- **Normal:** estandarizar, y **Normal inversa**, es decir, despejar μ, σ o un percentil. La inversa entró en 2023, 2025 y 2026.
- **Exponencial:** relación con Poisson (tiempo entre eventos) y falta de memoria.
- **Uniforme:** E y V; sacar a y b desde la media y la varianza.
- **Cadena típica:** Normal o Exponencial da una p, y con esa p se arma una Binomial con n piezas.
- **Ejercicios:**
  - 2023-02-14 #1a
  - 2021-03-09 #1
  - 2021-05-18 #2, con solución
  - 2020-12-01 #2
  - 2023-02-14 #2
  - 2021-02-24 #2
- **Teoría:** F de la uniforme en (a+b)/2; P(X > a) = 1 − F(a); por qué el histograma de una exponencial no es simétrico.

### Mié 9 — U4 Sumas, combinación lineal y TCL (6 de los últimos 6 finales)
- **Foco:**
  - E y V de aX + bY y de X₁ − X₂: la varianza **suma** también cuando se restan las variables.
  - Propiedad reproductiva de la normal: una suma de normales es normal.
  - **TCL** para la suma o el promedio de n v.a. con distribución desconocida, uniforme o exponencial.
  - Pasar de la suma a la media.
- **Ejercicios:**
  - 2020-12-01 #3 (solución en 2021-11-16 #3)
  - 2021-08-24 #3, con solución
  - 2024-03-05 #3
  - 2023-11-28 #2
  - 2021-03-09 #3
  - 2021-05-18 #3, con solución
  - 2020-12-15 #3
- **Teoría:** enunciar el TCL y decir dónde lo aplicaste; Cov = 0 no implica independencia (sólo como V/F).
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
- **Teoría:**
  - Qué significa "95 % de confianza".
  - Cómo cambia la amplitud con n y con el nivel.
  - Cómo reducir el error.
  - Estimador de p y su distribución.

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

### Sáb 12 — Simulacro 1 (2026-09-29)
- A la mañana, cronometrado, sin el resumen, con la tabla y la hoja de fórmulas si la dejan usar. Son 5 ejercicios: U1 con boxplot, Exponencial, suma de normales + Binomial, IC inverso + PH, y PH de proporción.
- Corregir enseguida y anotar los errores **por tema**. La tarde queda libre para la gradu.

### Dom 13 — Simulacro 2 (2025-05-20) + teoría
- A la mañana, el simulacro: sólo los ítems de ISI.
- A la tarde:
  1. Rehacer los ejercicios del tema que más falló en los simulacros 1 y 2.
  2. **Teoría** con el [banco de preguntas](banco-preguntas-teoria.md): tapar la respuesta, contestar y comparar. Las ★★★ primero.

### Lun 14 — Simulacro 3 (2025-03-11) + cierre
- A la mañana, el simulacro, que incluye V/F. Ojo: el #4 tiene el enunciado inconsistente (12 trámites / 10).
- A las 14:00, la licencia.
- A la noche, liviano: pasar en limpio la hoja de fórmulas, releer la lista de teoría y dormir temprano.

### Mar 15 — Final
- 30 min de hoja de fórmulas y lista de teoría. Nada nuevo.

## Lista de teoría (por frecuencia)

Las respuestas modelo están en [`banco-preguntas-teoria.md`](banco-preguntas-teoria.md) (y en PDF).

1. Sucesos excluyentes vs independientes.
2. Precisión del IC: amplitud, nivel, n, error; qué significa "95 %".
3. Parámetro (fijo) vs estadístico (variable); estimador y su distribución.
4. TCL: enunciado, dónde se usa, suma con distribución desconocida.
5. Relación Poisson ↔ Exponencial.
6. Propiedades de E y V: V(X + a), V(X₁ − X₂), Y = aX + b, CV invariante a la escala.
7. Uniforme: mediana, F((a+b)/2).
8. Supuestos de la Binomial; Binomial vs hipergeométrica; estimador X/n.
9. Media vs mediana: atípicos y simetría.
10. Menos frecuentes:
    - χ² para la varianza
    - Cov = 0 ⇏ independencia
    - no rechazar H₀ ≠ probarla
    - Chebyshev
    - P(X > a) = 1 − F(a)

## Pendiente de confirmar
- Duración del examen y si se permite hoja de fórmulas (la tabla estadística la dan o se lleva).
- Si el 2025-05-20 sigue marcando "ítems sólo para ISI", qué partes no van para ISI.
