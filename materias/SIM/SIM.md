# SIM — Wiki

> Simulación · UTN-ISI · 4° año
> Cátedra: jefe **Leale**. Docentes que aparecen en exámenes viejos: Weitz, Lara, Flamini, De Federico.
> Software: **AnyLogic** (y, en años anteriores, Wolfram Mathematica).

### Bibliografía de la cátedra

Los tres apuntes **oficiales** vigentes desde que Leale es jefe de cátedra (nota de febrero 2021 en
`fuentes/apuntes-catedra/LEER-apuntes-vigentes.txt`):

| Apunte | Contenido | De dónde sale |
|---|---|---|
| **Apunte Weitz** (`Apunte Weitz con hojas rotadas y acotado.pdf`) | Cap. 1 (simulación básica), inventario, 10 pasos, cap. 13 (modelos de colas), caps. 9 y 10 en inglés (análisis de salidas y comparación de sistemas) | Fotocopias de Law & Kelton, *Simulation Modeling and Analysis*, y de un libro de modelos de colas |
| **Naylor, cap. 4** (`Tecnicas de Simulación en Computadoras - Naylor Cap. 4.pdf`) | Generación de valores de variables aleatorias: transformada inversa, rechazo, composición, y las distribuciones una por una | Naylor et al., *Técnicas de simulación en computadoras* |
| **Números pseudoaleatorios** | Generadores: cuadrados centrales, congruenciales, período, en R | Capítulo de bookdown |

Lo que está en `fuentes/apuntes-extra/` (Gordon, teoría de colas, Law & Kelton completo, números
aleatorios de Lascano) **son apoyos, no material obligatorio** — se usaban antes con Lara y otros
profesores. Aun así, `Números aleatorios.pdf` de Lascano es la mejor fuente para los tests de
Chi-cuadrado y corridas, que sí se toman.

El libro de texto principal es **Ross, *Simulación*** (2ª ed. 1997 en español; 5ª ed. 2013 en inglés,
fotocopiada en 2019). El cap. 2 de Ross es la base de la Unidad 6.

### Régimen de cursado

> De los apuntes manuscritos de clase de 2022 (`fuentes/teoria-flamini/`). **Verificá si sigue igual
> este año** — es información de hace cuatro años.

- **Regularizar**: TPs individuales con 75% aprobados + 1 o 2 parciales con 60% de aprobación (hay recuperatorio y globalizador) + entregar el TP integrador grupal (máximo 3 integrantes) a fin de año.
- **Aprobación directa**: aprobar el TP integrador, regularizar **antes** del globalizador, y asistencia.

## Índice

0. **[Mapa del parcial 1](#mapa-del-parcial-1--qué-entra-y-de-dónde-sale)** — qué entra, de dónde sale, y qué falta en el resumen
1. [Unidad 1 — Introducción a la simulación](#unidad-1--introducción-a-la-simulación)
2. [Unidad 2 — Simulación a eventos discretos (DES)](#unidad-2--simulación-a-eventos-discretos-des)
3. [Unidad 3 — Modelo de cola con un servidor](#unidad-3--modelo-de-cola-con-un-servidor)
4. [Unidad 4 — Modelo de inventarios (s, S)](#unidad-4--modelo-de-inventarios-s-s)
5. [Unidad 5 — Pasos de un estudio de simulación](#unidad-5--pasos-de-un-estudio-de-simulación)
6. [Unidad 6 — Elementos de probabilidad](#unidad-6--elementos-de-probabilidad)
7. [Unidad 7 — Generación de números y variables aleatorias](#unidad-7--generación-de-números-y-variables-aleatorias)
8. [Unidad 8 — Modelos analíticos de colas](#unidad-8--modelos-analíticos-de-colas)
9. [Unidad 9 — Análisis de los datos de salida](#unidad-9--análisis-de-los-datos-de-salida)
10. [Unidad 10 — Comparación de sistemas alternativos](#unidad-10--comparación-de-sistemas-alternativos)
10b. [AnyLogic y modelado por procesos](#anylogic-y-modelado-por-procesos-bibliografía-de-práctica) — paradigmas, M/M/1 con bloques
11. [TPs de práctica (1.1 a 3)](#tps-de-práctica-11-a-3) — resumen; el repaso completo está en `estudio/repaso-tps.md`
12. [TPI — consigna y estado](#tpi--trabajo-práctico-integrador)
13. [Dudas / pendientes](#dudas--pendientes)

---

## Mapa del parcial 1 — qué entra y de dónde sale

> Esta sección no es teoría: es el mapa de estudio. Sale de cruzar el resumen que vas a usar
> (`fuentes/Resumen Simulación.pdf`) con los parciales y finales viejos de `fuentes/examenes/`
> y con las dos transcripciones de clase pre-examen (`fuentes/clase-preexamen/`).

> 🟢 **Alcance oficial** (Guillermo Leale, Classroom, 31/10/2026). El parcial es **integrado, teórico-práctico**.
>
> - **Teoría**:
>   - **Weitz** hasta antes del *Chapter 9* (Law cap. 1, cap. 1 en castellano con los elementos y los 10 pasos, y cap. 13 completo);
>   - **Ross** hasta el Poisson no homogéneo.
> - **Práctica**:
>   - Naylor (lo visto en el TP 2.2);
>   - *AnyLogic in Three Days*;
>   - Gordon (no está subido al Classroom);
>   - *The Art of Process-Centric Modeling*;
>   - las referencias de los TP.
>
> El material del Classroom está en `fuentes/classroom-2026/`. **No entran** los caps. 9 y 10 (análisis de salida y comparación de sistemas).
>
> 📌 **Para el parcial del 7/11/2026**: `estudio/resumen-parcial1.md` (todo lo que entra, en formato para multiple choice)
> y `estudio/banco-preguntas.md` (el parcial 2025 con **la clave corregida**: el alumno erró 14 de 32, más
> 25 preguntas de práctica del alcance 2026). El alcance de este año está en `estudio/parcial1-alcance-2026.md`.
> **Lo que entró en 2025** se ve en `fuentes/resumenes/Resumen Simulación 2025 (con preguntas de parcial).docx`. Es el resumen de
> alumnos del año pasado: Law cap. 1, Weitz 1.5 y 13, Ross cap. 2, **números pseudoaleatorios, Naylor cap. 4 y AnyLogic
> (process-centric)**. Trae una lista de preguntas reales de parcial con sus respuestas, ya integradas al banco.

### 🔴 Lo primero: el formato cambió en 2025

**Confirmá con la cátedra qué formato se toma este año.** Los parciales guardados muestran dos
formatos muy distintos:

| Años | Formato |
|---|---|
| 2019, 2021, 2022, 2023, 2024 | **10 preguntas a desarrollar** (más las de 2021 virtual, 16 y 10) |
| **2025-10-04** (el más reciente) | **Multiple choice + verdadero/falso + un ejercicio numérico** |

**Estructura del parcial 2025** (`fuentes/examenes/parciales/2025/2025-10-04.pdf`), tema 404:

- **Parte 1 — 15 preguntas multiple choice** con opciones A a E, incluyendo las clásicas *"las opciones A y B son correctas"* y *"todas las anteriores son correctas"*. Temas: geométrica, medidas de rendimiento de la cola simple, política (s,S), definición de sistema, proceso de Poisson, población finita, intensidad de tráfico, condición de estado estable de M/M/1, next-event time advance (×2), verificación vs. validación, binomial→Poisson, Poisson no homogéneo, para qué sirven los números aleatorios, segundo paso del estudio.
- **Parte 2 — 17 preguntas de verdadero/falso y de selección múltiple** más sueltas, **incluyendo preguntas sobre AnyLogic y LaTeX**: paradigmas de simulación explicados en "AnyLogic en 3 días" (basado en agentes, sistemas dinámicos, eventos discretos), qué es GIS, qué es LaTeX, si la POO es imprescindible, cuándo surgió la simulación por computadora.
- **Parte 3 — un ejercicio numérico**: calcular el **costo total promedio mensual** de un sistema de inventario con parámetros y números aleatorios dados. (Ver el ejercicio resuelto tipo en la Unidad 4.)

> ⚠️ **Las respuestas marcadas en esa copia son del alumno, no la corrección.** Varias son
> discutibles: la 2.1 ("la simulación reemplaza a la solución analítica…") está marcada V cuando la
> teoría dice lo contrario — si hay solución analítica, **usala**; y la 2.9 C marca como vigente el
> método de la parte media del cuadrado, que la propia teoría descarta. No las tomes como clave.

**Consecuencia práctica**: si el parcial de este año es multiple choice, cambia cómo conviene
estudiar — hay que cubrir **más superficie con precisión de detalle** (fórmulas exactas, condiciones
exactas, qué palabra dice cada definición) en vez de poder desarrollar tres temas en profundidad. Y
hay que mirar el material de **AnyLogic**, que en los parciales viejos no aparecía.

### Qué se toma, sin importar el formato

En los dos formatos el temario es prácticamente el mismo:

- Una o dos de **generación de números / variables aleatorias** (enunciar y demostrar transformada inversa, condiciones de $a$ y $m$ en el congruencial, aplicar transformada inversa discreta).
- Una de **inventarios** (costos, $I(t)$/$I^+(t)$/$I^-(t)$, política (s,S), rutinas) — y desde 2024, **el ejercicio numérico**.
- Una de **colas** (condiciones de M/M/1, relación λ–μ, relaciones entre medidas de rendimiento, notación de Kendall, denegación de servicio).
- Una o dos de los **10 pasos de un estudio de simulación** (te piden desarrollar dos pasos puntuales).
- Dos o tres de **probabilidad** (esperanza/varianza con demostración, una VA discreta a elección, proceso de Poisson homogéneo y no homogéneo).
- Una conceptual de **modelo vs. sistema real / analítico vs. simulación / clasificación de modelos**.
- Una o dos de **DES** (mecanismo de avance del tiempo, componentes del modelo).

### 🎯 Las tres preguntas que se repiten literalmente

Cruzando los parciales de 2022, 2023 y 2024 (formato a desarrollar), **las últimas tres preguntas son
casi idénticas año a año**:

| Nº | Pregunta | 2022 | 2023 | 2024 | Dónde está |
|---|---|:--:|:--:|:--:|---|
| **8** | *"Enuncie y describa las condiciones que hacen que la ocurrencia de ciertos eventos constituya un proceso de Poisson. ¿Qué caracteriza a un proceso de Poisson no homogéneo?"* | ✅ | ✅ | ✅ | Unidad 6, §6.10 |
| **9** | Método congruencial (multiplicativo o mixto) para generar números aleatorios; condiciones deseables para $a$ y $m$; cómo se modifica en el mixto | ✅ | ✅ | — | Unidad 7, §7.4 |
| **10** | *"Enuncie y demuestre el algoritmo de la transformada inversa para la generación de variables aleatorias continuas. Luego elija una variable aleatoria continua, y aplique dicho algoritmo para generarla."* | ✅ | ✅ | — | Unidad 7, §7.6.A |

En el parcial 2025 (multiple choice) el proceso de Poisson vuelve a aparecer **dos veces** (1.5 y 1.13).
Si vas a priorizar algo, priorizá esas tres.

Otras que se repiten mucho:

- *"Luego de la definición del sistema bajo estudio y la generación del modelo de simulación base, se deben efectuar: a) la recolección y el análisis de datos, y b) la generación del modelo preliminar"* → 2022 P5, globalizador 2023 P7, final 2021 P8, parcial 2021-10 P14. **Cuatro veces.** (Unidad 5, pasos 3 y 4 de Weitz.)
- *"Describa la notación de Kendall"* → 2022 P6, 2024 P5.
- *"Describa los costos asociados a un modelo de simulación de inventarios"* → 2021-10 P1, 2021-12 P5, globalizador 2023 P5.
- Relación entre tasas y medidas de rendimiento en colas → 2021-10 P7, 2023 P4, 2024 P4, globalizador 2023 P8, final 2021 P5. **Cinco veces**, cambiando cuál de las tres relaciones piden.

### Qué cubre bien el resumen que vas a usar

`fuentes/Resumen Simulación.pdf` (29 páginas) es un armado de tres fuentes:

| Bloque del resumen | Fuente original | Cubre |
|---|---|---|
| Capítulo 1 (1.1–1.8 + Apéndices 1A y 1B) | **Law & Kelton**, *Simulation Modeling and Analysis*, cap. 1 | Unidades 1, 2, 3, 4, 5 (los 10 pasos de Law) y la intro a colas |
| "Simulación — Darío Weitz" (1.5 y cap. 13) | **Apunte Weitz** (oficial de cátedra) | Unidad 5 (los 10 pasos de Weitz) y Unidad 8 (colas analíticas) |
| Capítulo 2 (2.1–2.9) | **Ross**, *Simulation*, cap. 2 | Unidad 6 completa |

### ⚠️ Huecos del resumen respecto de lo que se toma

Esto es lo importante: **el resumen no cubre tres bloques que aparecen en casi todos los parciales**.

| Hueco | Por qué importa | Dónde está |
|---|---|---|
| **Generación de números y variables aleatorias** (congruencial, transformada inversa, rechazo, tests) | Es la pregunta más repetida de todos los parciales guardados (2021-10 P2/P3/P8, 2021-12 P1/P8/P10, finales 2016 y 2019 con la triangular) | Unidad 7 de esta wiki. Fuentes: Naylor cap. 4 (`fuentes/apuntes-catedra/`), `fuentes/apuntes-extra/Números aleatorios.pdf`, `fuentes/apuntes-catedra/Números pseudoaleatorios.pdf` |
| **Análisis de datos de salida** (transiente/estacionario, terminal/no terminal, intervalos de confianza, precisión absoluta y relativa, nº de réplicas, media de lotes) | La clase pre-examen lo marca explícito ("Cap 9 en inglés sí", "Pag 76 sí, precisión absoluta/relativa") y sale en finales 2016, 2017 y 2019 | Unidad 9. Fuente: `fuentes/resumenes/Resumen 1.pdf` (Pagliaro), secciones 7–8 |
| **Comparación de sistemas alternativos** (t-apareado, Welch, ranking y selección, números aleatorios comunes) | La clase pre-examen dice "Cap 10 sí, pag 86 sí". Sale en parcial 2019-Weitz y final 2019 | Unidad 10. Fuente: `fuentes/resumenes/Resumen 1.pdf`, secciones 9–11 |

**Además**, hay tres detalles chicos que el resumen tampoco trae y que ya se tomaron:

- **Denegación de servicio** en cola finita (parcial 2021-10 P15). → Unidad 8.
- **Variable hipergeométrica** (parcial 2021-10 P10, "pag 32 Ross"). → Unidad 6.
- **Tests de aleatoriedad**: Chi-cuadrado, corridas, series (preguntas frecuentes #2). → Unidad 7.

### Qué NO entra (según la clase pre-examen)

- Página 67 del apunte de Weitz (numerada 62 a lápiz).
- Página 77 del apunte de Weitz.
- Sección 10.2.2 (después de la pág. 86).
- De M/M/c (13.4 de Weitz): **entendimiento general, no las fórmulas**.
- De ahí en adelante, nada.

> Ojo: esta lista es de una clase pre-examen de un año anterior. Los temas pueden cambiar.

### Preguntas frecuentes recopiladas (2020/2021, orales)

De `fuentes/clase-preexamen/Preguntas frecuentes.docx`:

1. ¿Cómo se comparan dos simulaciones? → método de muestras apareadas (t-apareado). **Unidad 10**.
2. ¿Cómo me doy cuenta de que la generación de números aleatorios no me sirve? → tests: Chi-cuadrado y prueba de corridas. **Unidad 7**.
3. Validación del modelo (uno de los 10 pasos). **Unidad 5**.
4. Problema de inventario. **Unidad 4**.
5. Modelo de cola M/M/1. **Unidad 8**.
6. Conociendo la distribución de las variables, ¿qué necesito para los tiempos de eventos aleatorios? → un generador de números aleatorios. **Unidad 7**.
7. Clasificación de modelos (estocástico/determinístico, estático/dinámico, continuo/discreto). **Unidad 1**.
8. Características de un buen generador → IID, sin patrones estadísticos, ciclo grande, reproducible, eficiente. **Unidad 7**.
9. ¿Diferencia con el manejo de inventario de Investigación Operativa? → en IO el control es **continuo** y el pedido se hace apenas se toca el punto de reorden; en Simulación el control es **periódico** (revisión al inicio de cada mes), y por eso puede haber inventario **negativo** (backlog). **Unidad 4**.

---

## Unidad 1 — Introducción a la simulación

### Conceptos clave

- **Sistema**: colección de entidades (personas, máquinas) que actúan e interactúan hacia el cumplimiento de un fin lógico. Qué es "el sistema" **depende de los objetivos del estudio** — un mismo proceso real admite varios sistemas distintos.
- **Estado del sistema**: colección de variables necesarias para describir el sistema en un momento dado, **relativas a los objetivos del estudio**.
- **Modelo**: conjunto de supuestos expresados como relaciones lógicas y matemáticas que representan el comportamiento del sistema.
- **Simulación**: uso de la computadora para **evaluar numéricamente** un modelo, ejercitándolo con las entradas en cuestión para ver cómo afectan las medidas de rendimiento de salida. Genera una "historia artificial" del sistema.

### Clasificación de sistemas

| Tipo | Definición | Ejemplo |
|---|---|---|
| **Discreto** | Las variables de estado cambian instantáneamente en puntos separados del tiempo | Un cliente llega o se va de una cola |
| **Continuo** | Las variables de estado cambian continuamente respecto al tiempo | Posición y velocidad de un avión |

> En la práctica pocos sistemas son puramente uno u otro, pero suele haber un tipo predominante.

### Formas de estudiar un sistema (el árbol de decisión)

Este árbol es pregunta de parcial recurrente (2021-10 P6 y P11). Va de arriba hacia abajo:

```
                      Sistema
                         |
        +----------------+----------------+
        |                                 |
Experimentar con             Experimentar con un
 el sistema real              modelo del sistema
                                      |
                        +-------------+-------------+
                        |                           |
                 Modelo físico            Modelo matemático
                                                    |
                                      +-------------+-------------+
                                      |                           |
                            Solución analítica              Simulación
```

- **Sistema real vs. modelo**: si se puede (y es rentable) alterar el sistema físicamente y dejarlo operar bajo las nuevas condiciones, conviene — no hay dudas sobre si lo que estudiamos es relevante. Pero **rara vez es factible**: sería demasiado caro o perjudicial para el sistema. Por eso se construye un modelo como sustituto, y ahí siempre queda la pregunta de **si el modelo refleja con precisión el sistema** para las decisiones que hay que tomar.
- **Modelo físico vs. matemático**: los físicos (maquetas, simuladores) son poco comunes en investigación operativa. Los matemáticos representan el sistema con relaciones lógicas y cuantitativas que se manipulan para ver cómo reacciona.
- **Solución analítica vs. simulación**: si el modelo es simple, se puede obtener una respuesta **exacta** con fórmulas → **si hay solución analítica disponible y computacionalmente eficiente, usala**. Si el sistema es demasiado complejo, no hay solución analítica cerrada y hay que simular.

### Clasificación de los modelos de simulación (3 ejes independientes)

Pregunta frecuente #7. Los tres ejes se combinan entre sí — un modelo puede ser dinámico, estocástico y discreto a la vez.

| Eje | A | B |
|---|---|---|
| Tiempo | **Estático**: representa el sistema en un instante, o uno donde el tiempo no juega ningún papel (ej: Monte Carlo) | **Dinámico**: representa la evolución del sistema en el tiempo |
| Aleatoriedad | **Determinístico**: sin componentes probabilísticos; la salida se determina una vez fijadas las ecuaciones y las entradas | **Estocástico**: tiene variables aleatorias de entrada; **la salida es una estimación, no un valor exacto** — esa es su principal desventaja |
| Cambio de estado | **Continuo**: describe cambios con ecuaciones diferenciales (flujo de tráfico) | **Discreto**: se enfoca en eventos puntuales (autos individuales) |

> **Ojo, punto fino que se toma**: un modelo discreto no necesariamente modela un sistema discreto, ni viceversa. La decisión entre modelo continuo y discreto **depende de los objetivos del estudio**, no del sistema.

### Cuándo se justifica simular

- Complejidad que impide una solución analítica.
- Imposibilidad, costo o riesgo de experimentar con el sistema real.
- Necesidad de control experimental (mucho mayor que en pruebas reales).
- El sistema todavía no existe (fase de diseño).
- Se quiere comprimir un horizonte temporal largo, o expandir el tiempo para estudiar detalles.

### Cuándo NO

- Hay solución analítica disponible y eficiente (ej: M/M/1).
- Existen otros enfoques de modelado válidos.
- El problema no tiene variabilidad significativa.

> Simulación y métodos analíticos son **complementarios**: la simulación puede verificar la validez de los supuestos de un modelo analítico, y un modelo analítico puede sugerir alternativas que después se investigan por simulación.

### Ventajas

- Permite representar sistemas complejos con elementos estocásticos que no se modelan bien analíticamente.
- Estimar el rendimiento del sistema bajo condiciones operativas distintas.
- Comparar diseños o políticas operativas.
- Control experimental muy superior al de pruebas reales.
- Identificación de cuellos de botella.
- Comunicación de resultados más simple (animaciones).

### Desventajas

- **Cada corrida produce una estimación, no un resultado exacto** — hacen falta varias corridas independientes.
- No es tan eficaz para **optimización** como un modelo analítico válido.
- Costosa y lenta de desarrollar.
- Riesgo de exceso de confianza en resultados de un modelo que no es válido.
- Es arte y ciencia a la vez: requiere experiencia.

### Riesgos que hacen fracasar un estudio de simulación

Agrupados como los pide Law:

- **Planificación y comunicación**: objetivos mal definidos al inicio; nivel de detalle inapropiado; no involucrar a todo el equipo desde el principio; falta de comunicación con la gerencia.
- **Conocimiento y enfoque**: tratar el estudio como si fuera solo programar; falta de personal con conocimiento de simulación y estadística; no recopilar buenos datos del sistema real.
- **Software y herramientas**: software inapropiado o con macros poco documentadas; creer que un software fácil no requiere conocimiento técnico; mal uso de la animación.
- **Datos y aleatoriedad**: no considerar correctamente las fuentes de aleatoriedad; usar distribuciones arbitrarias (normal, uniforme, triangular) como entradas sin justificar; no establecer un período de calentamiento para llegar al estado estable.
- **Análisis y resultados**: basar el análisis en **una sola corrida**; comparar diseños con una sola replicación por diseño; medidas de rendimiento incorrectas.

### Áreas de aplicación

Manufactura y logística, sistemas de salud, redes de comunicaciones, transporte, cadenas de suministro, servicios financieros, sistemas militares (armas y tácticas), políticas de pedido de inventarios, evaluación de requerimientos de hardware/software, organizaciones de servicios, ecosistemas.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Law cap. 1, secciones 1.1, 1.2, 1.8
- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — sección 1
- `fuentes/examenes/parciales/2021/2021-10-23.pdf` — preguntas 6 y 11

---

## Unidad 2 — Simulación a eventos discretos (DES)

### Conceptos clave

- **Evento**: ocurrencia instantánea que **puede (o no)** modificar el estado del sistema. Además de cambiar el estado, un evento puede servir para **finalizar la simulación** o para **programar decisiones** en determinados momentos.
- **DES**: modelar un sistema que evoluciona en el tiempo mediante una representación en la cual las variables de estado cambian **solamente en un número contable de instantes** separados en el tiempo.
- **Reloj de simulación**: variable que registra el valor actual del **tiempo simulado**. No tiene relación con el tiempo real que tarda la computadora en correr la simulación.

### Mecanismos de avance del tiempo

| Mecanismo | Cómo funciona | Ventajas / desventajas |
|---|---|---|
| **Próximo evento** (next-event time advance) | El reloj arranca en 0. Se calculan los tiempos de los eventos futuros. El reloj **salta** al evento más próximo, se actualiza el estado y se recalculan los tiempos futuros. Sigue hasta cumplir la condición de parada. | Es el que usa la mayoría del software de simulación. **Omite los períodos de inactividad** → más eficiente. Los saltos del reloj no son de tamaño uniforme. |
| **Incremento fijo** (fixed-increment) | El reloj avanza en intervalos iguales Δt. Después de cada actualización se revisa si ocurrió algún evento en ese intervalo; si los hubo, **se considera que ocurrieron al final del intervalo**. | **No omite** los períodos de inactividad → más costoso. Introduce **error** al procesar eventos al final del intervalo. Obliga a definir reglas de desempate cuando eventos que no son simultáneos se tratan como simultáneos. Se puede achicar Δt, pero eso aumenta el número de revisiones. |

> **Cuándo se usa incremento fijo**: en sistemas donde los eventos ocurren en instantes que son múltiplos de nΔt — por ejemplo, si los datos solo están disponibles anualmente. **No conviene** para modelos donde los tiempos entre eventos varían mucho.

### Componentes de un modelo DES

Nueve componentes. Se toman de memoria:

| Componente | Qué hace |
|---|---|
| **Estado del sistema** | Conjunto de variables que describen el sistema en un tiempo dado |
| **Reloj de simulación** | Indica el valor actual del tiempo simulado |
| **Lista de eventos (LEV)** | Contiene el próximo tiempo en que ocurrirá cada tipo de evento |
| **Contadores estadísticos** | Variables que acumulan información sobre el desempeño del sistema |
| **Rutina de inicialización** | Inicializa la simulación en tiempo 0 |
| **Rutina de temporización** (timing) | Determina el próximo evento de la lista y avanza el reloj a ese instante |
| **Rutinas de eventos** | Una por cada tipo de evento; actualiza el estado del sistema cuando ese evento ocurre |
| **Rutinas de librería** | Generan observaciones aleatorias de las distribuciones definidas en el modelo |
| **Generador de reportes** | Calcula estimaciones de rendimiento y produce el reporte al finalizar |
| **Programa principal** | Invoca la rutina de temporización, transfiere el control a la rutina de evento correspondiente, revisa la finalización e invoca el generador de reportes |

### Flujo de control (el esqueleto de cualquier motor DES)

```
1. Programa Principal
   └─> invoca Rutina de Inicialización

2. Rutina de Inicialización
   ├─ reloj de simulación = 0
   ├─ inicializar estado del sistema y contadores estadísticos
   └─ inicializar lista de eventos

3. Programa Principal (repetidamente, mientras no termine)
   └─> invoca Rutina de Temporización
       ├─ determinar el próximo tipo de evento, i
       ├─ avanzar el reloj de simulación a ese instante
       └─> invoca Rutina de Evento i
           ├─ actualizar el estado del sistema
           ├─ actualizar los contadores estadísticos
           └─ generar eventos futuros y agregarlos a la lista de eventos

4. Al finalizar → Generador de Reportes
   ├─ calcular las estimaciones de interés
   └─ escribir el reporte
```

### Diagrama de desencadenamiento de eventos

> De `fuentes/practica/ejercicios-resueltos/Ejercicio 1 resuelto.pdf` (S. De Federico). Este diagrama es el
> primer punto que piden en casi todos los ejercicios prácticos y en varios finales.

Representa **qué evento provoca que suceda otro evento**, qué eventos se llaman a sí mismos, y qué
evento inicia el sistema. Para la cola simple:

```
      ┌───────────┐                      ┌───────────┐
   ┌─>│  A        │─── si S = 'D' ──────>│  P        │──┐
   └──│  (Arribo) │                      │ (Partida) │<─┘
      └───────────┘                      └───────────┘
       auto-referencia                    si n > 0, auto-referencia
```

- El **Arribo** se llama a sí mismo (cada arribo programa el siguiente) → es el evento que inicia el sistema.
- El Arribo dispara una **Partida** solo si el servidor está desocupado (`S='D'`).
- La **Partida** se llama a sí misma solo si queda gente en cola (`n>0`).

### Elementos de la simulación (diapositivas del profe y cap. 1 en castellano de Weitz)

Son las definiciones con la redacción de la cátedra. Así aparecen en el multiple choice:

| Elemento | Definición |
|---|---|
| **Sistema** | Conjunto de elementos. Define el alcance |
| **Estado del sistema** | Condición del sistema en un momento determinado |
| **Evento** | Cambio en el estado actual del sistema (en Law, una ocurrencia que **puede** cambiarlo) |
| **Entidad** | Elemento responsable de que cambie el estado del sistema (por ejemplo, el cliente) |
| **Localizaciones** | Lugares donde las entidades pueden detenerse. Son **estáticas** (la fila, la sala de espera) |
| **Recursos** | Dispositivos para llevar a cabo un evento. Son **dinámicos** (el cajero, la máquina) |
| **Atributo** | Característica de una entidad |
| **Variables** | Condiciones cuyos valores se modifican |
| **Reloj de la simulación** | Tiempo simulado |

**Ejemplos de la clase 1**:

- **Banco**: los clientes son las entidades y los cajeros los recursos; el tiempo de espera es la medida de rendimiento.
- **Fábrica**: productos y máquinas; se mide la productividad.
- **Red**: paquetes y routers; se miden la latencia y el *throughput*.

### Tipos de variables en un modelo (vocabulario de la cátedra)

Esta terminología es la que usan los ejercicios de práctica y los finales, y **no aparece en el resumen**:

| Tipo | Qué es | Ejemplo en la cola simple |
|---|---|---|
| **Variables exógenas** | Las variables **aleatorias** que entran al sistema. De ellas hay que conocer su distribución y sus medidas (E[X], Var(X)) para construir o elegir los generadores | Tiempo entre arribos, tiempo de servicio |
| **Variables endógenas** (o de respuesta, o medidas de rendimiento) | Lo que se quiere que el modelo emita como resultado | q(t) tamaño promedio de cola, u(n) utilización, d(n) demora promedio |
| **Variables de estado** | Variables internas que marcan el estado del sistema en un momento dado; participan en la generación de las endógenas | n (tamaño de cola), S (estado del servidor), Reloj, TUE (tiempo del último evento), acumuladores q, b, d |

**Estructuras de datos**:

- **LEV** (Lista de Eventos): una fila por cada evento que existe en el sistema, guardando como mínimo la hora en que va a ocurrir. Se va actualizando durante la corrida.
- **VTA** (Vector de Tiempos de Arribo): guarda los tiempos de arribo de los clientes que entraron a la cola porque el servidor estaba ocupado. Sirve para calcular la demora.

### Notación de la línea de tiempo de eventos

Esta notación se usa en toda la unidad y en la 3:

| Símbolo | Significado |
|---|---|
| $t_i$ | Tiempo de arribo del cliente $i$ (con $t_0 = 0$) |
| $A_i = t_i - t_{i-1}$ | Tiempo **entre** arribos del cliente $i-1$ y el $i$ |
| $S_i$ | Tiempo de servicio del cliente $i$ |
| $D_i$ | Demora (tiempo en cola) del cliente $i$ |
| $c_i = t_i + D_i + S_i$ | Instante en que el cliente $i$ **completa su servicio y se va** |
| $e_i$ | Instante de ocurrencia del evento $i$ (el valor que toma el reloj en ese evento) |

> Se asume que los $A_i$ y los $S_i$ son variables aleatorias **IID** con funciones de distribución acumuladas $F_A$ y $F_S$ respectivamente. IID = independientes e idénticamente distribuidas.

### Traza del método de próximo evento (cola simple)

1. **Inicio.** En $e_0 = 0$ el servidor está inactivo. Se genera $A_1$ de $F_A$ y se lo suma a 0 → primer tiempo de llegada $t_1$. El reloj avanza de $e_0$ a $e_1 = t_1$.
2. **Primera llegada.** El cliente 1 llega en $t_1$. Servidor inactivo → entra a servicio inmediatamente, $D_1 = 0$, servidor pasa a ocupado. Se genera $S_1$ de $F_S$ y se calcula $c_1 = t_1 + S_1$.
3. **Segunda llegada.** Llega en $t_2 = t_1 + A_2$. Si $t_2 < c_1$, el reloj avanza a $e_2 = t_2$. Servidor ocupado → la cola pasa de 0 a 1. **No se genera $S_2$ todavía** (se genera recién cuando entra a servicio).
4. **Tercera llegada.** $t_3 = t_2 + A_3$.
5. **Cambio de evento.** Si $c_1 < t_3$, el reloj avanza a $e_3 = c_1$. El cliente 1 termina y se va; el cliente 2 entra a servicio; se calcula su demora $D_2 = c_1 - t_2$ y su salida $c_2 = c_1 + S_2$. La cola baja en 1.
6. **Fin.** La simulación puede terminar al alcanzar un número específico de observaciones de demoras.

> **Punto conceptual que se toma**: el tiempo de servicio $S_i$ se genera **en el momento en que el cliente entra a servicio**, no cuando llega. Y el tiempo de fin de la simulación es una **variable aleatoria**, porque depende de los arribos y servicios generados.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Law cap. 1, secciones 1.3, 1.3.1, 1.3.2 y Apéndice 1A
- `fuentes/practica/ejercicios-resueltos/Ejercicio 1 resuelto.pdf` (De Federico) — vocabulario exógenas/endógenas/estado, LEV, VTA, diagrama de desencadenamiento
- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — secciones 2 y 2.3

---

## Unidad 3 — Modelo de cola con un servidor

> Es el modelo de referencia de toda la materia. Aparece en el parcial y en todos los finales.

### Planteo del problema

- Los tiempos entre arribos $A_1, A_2, \dots$ son variables aleatorias **IID**.
- Los tiempos de servicio $S_1, S_2, \dots$ son **IID** e **independientes de los arribos**.
- Un cliente que llega y encuentra el servidor libre entra en servicio inmediatamente. Si está ocupado, se une al final de la cola **FIFO**.
- La simulación **comienza en estado vacío e inactivo** (sin clientes, servidor libre).
- El primer arribo ocurre después del primer tiempo entre arribos $A_1$ (no en t = 0).
- La simulación se ejecuta hasta que **n clientes hayan completado su demora en cola** y entren en servicio.
- El tiempo de fin $T(n)$ es una **variable aleatoria**.

### Variables de estado y eventos

| Variable de estado | Para qué sirve |
|---|---|
| Estado del servidor (ocupado/libre) | Determinar si al llegar un cliente puede ser atendido inmediatamente |
| Número de clientes en cola | Decidir si, al terminar un servicio, el servidor queda libre o atiende al siguiente |
| Tiempos de arribo de los clientes en cola | Calcular la demora = tiempo de inicio de servicio − tiempo de arribo |

| Evento | Efecto |
|---|---|
| **Llegada (arribo)** | Si el servidor estaba libre → pasa a ocupado. Si estaba ocupado → cola +1 |
| **Salida (fin de servicio, partida)** | Si no hay cola → servidor pasa a libre. Si hay cola → cola −1 (el servidor sigue ocupado, atiende al siguiente) |

> En este modelo ambos eventos cambian el estado, pero **en general un evento puede no cambiar el estado del sistema**.

### Las tres medidas de rendimiento

Esta es la distinción conceptual más importante de la unidad: **d(n) promedia sobre clientes; q(n) y u(n) promedian sobre tiempo.**

#### 1. d(n) — demora promedio en cola

Demora = tiempo entre el arribo de un cliente y el momento en que **toma servicio**. **No incluye el tiempo de servicio.**

$$\hat{d}(n) = \frac{\sum_{i=1}^{n} D_i}{n}$$

> **No se excluyen** del promedio los $D_i = 0$ (clientes que llegan y encuentran el sistema vacío). Incluirlos ayuda a reflejar el buen desempeño del sistema.

#### 2. q(n) — número promedio de clientes en cola

Promedio **ponderado por tiempo**, no por cliente. Se define con:

- $Q(t)$: número de clientes en la cola en el instante $t$ ($t \ge 0$).
- $T(n)$: tiempo total hasta que $n$ clientes completan sus demoras.
- $T_i$: tiempo total durante el cual hubo exactamente $i$ clientes en cola.
- $p_i = T_i / T(n)$: proporción de tiempo con $i$ clientes en cola.

$$\hat{q}(n) = \sum_{i=0}^{\infty} i \, p_i = \frac{\sum_{i=0}^{\infty} i \, T_i}{T(n)} = \frac{\int_0^{T(n)} Q(t)\,dt}{T(n)}$$

> La sumatoria $\sum i \, T_i$ **es el área bajo la curva $Q(t)$** desde el inicio al fin de la simulación. Eso es lo que hace que la fórmula discreta y la integral sean equivalentes.

#### 3. u(n) — utilización del servidor

Proporción de tiempo, entre 0 y $T(n)$, en que el servidor está ocupado. Su valor está entre 0 y 1.

Se define $B(t) = 1$ si el servidor está ocupado en $t$, y $0$ si está libre. Entonces:

$$\hat{u}(n) = \frac{\text{tiempo total ocupado}}{T(n)} = \frac{\int_0^{T(n)} B(t)\,dt}{T(n)}$$

> **Interpretación**: utilización cercana al 100% → colas largas y posible cuello de botella. Utilización baja → exceso de capacidad, recursos no aprovechados.

Las tres son **estimadores muestrales**: dependen de la corrida particular, por lo que dos corridas del mismo modelo dan valores distintos. De ahí la Unidad 9.

### Ejercicio resuelto tipo — cálculo de q(n) y u(n) por áreas

> Ejemplo del resumen, con $n = 6$. Este es exactamente el tipo de cálculo que puede caer.

**Datos de la trayectoria:**
- Llegadas en los tiempos: 0.4, 1.6, 2.1, 3.8, 4.0, 5.6, 5.8, 7.2
- Salidas en los tiempos: 2.4, 3.1, 3.3, 4.9, 8.6
- La simulación termina en $T(6) = 8.6$

**Cálculo de q(6)** — se acumula cuánto tiempo la cola tuvo longitud $i$:

$$T_0 = (1.6 - 0.0) + (4.0 - 3.1) + (5.6 - 4.9) = 3.2$$
$$T_1 = (2.1 - 1.6) + (3.1 - 2.4) + (4.9 - 4.0) + (5.8 - 5.6) = 2.3$$
$$T_2 = (2.4 - 2.1) + (7.2 - 5.8) = 1.7$$
$$T_3 = (8.6 - 7.2) = 1.4$$
$$T_i = 0 \quad \text{para todo } i \ge 4$$

Suma ponderada (= área bajo $Q(t)$):

$$\sum_{i=0}^{\infty} i \, T_i = (0 \cdot 3.2) + (1 \cdot 2.3) + (2 \cdot 1.7) + (3 \cdot 1.4) = 9.9$$

$$\hat{q}(6) = \frac{9.9}{8.6} = 1.15$$

**Cálculo de u(6)** — tiempo en que el servidor estuvo ocupado:

$$(3.3 - 0.4) + (8.6 - 3.8) = 2.9 + 4.8 = 7.7$$

$$\hat{u}(6) = \frac{7.7}{8.6} = 0.90$$

> El servidor estuvo ocupado el 90% del tiempo. Los huecos son (0, 0.4) antes del primer arribo y (3.3, 3.8) entre que se vacía el sistema y llega el cliente siguiente.

### Ejercicio resuelto tipo — traza paso a paso de la simulación

> Segundo ejemplo del resumen. Acá se ve el mecanismo del reloj y de los acumuladores.

**Datos generados:**
- Tiempos entre arribos: $A_1 = 0.4$, $A_2 = 1.2$, $A_3 = 0.5$, $A_4 = 1.7$, $A_5 = 0.2$, $A_6 = 1.6$, $A_7 = 0.2$, $A_8 = 1.4$, $A_9 = 1.9$, …
- Tiempos de servicio: $S_1 = 2.0$, $S_2 = 0.7$, $S_3 = 0.2$, $S_4 = 1.1$, $S_5 = 3.7$, $S_6 = 0.6$, …

**t = 0 — inicialización**
- Reloj = 0. Servidor libre (estado = 0), cola vacía. Todos los contadores en 0.
- Próxima llegada programada en $0 + A_1 = 0.4$.
- Próxima salida = **∞** (no existe todavía; se pone infinito para que la rutina de temporización elija sí o sí el arribo).
- Áreas acumuladas: $Q = 0$, $B = 0$.

**t = 0.4 — llegada del cliente 1**
- Encuentra el servidor libre → entra directo a servicio. $D_1 = 0$. Clientes con demora completada = 1, tiempo total en cola = 0.
- Servidor pasa a ocupado (estado = 1).
- Próxima llegada: $0.4 + A_2 = 1.6$. Próxima salida: $0.4 + S_1 = 2.4$.
- $B = 0 \times (0.4 - 0) = 0$ · $Q = 0 \times (0.4 - 0) = 0$

**t = 1.6 — llegada del cliente 2**
- Servidor ocupado → espera en la primera posición de la cola. Cola = 1. Se guarda su tiempo de arribo en VTA.
- Próxima llegada: $1.6 + A_3 = 2.1$. Próxima salida sigue siendo 2.4.
- $B = 0 \times 0.4 + 1 \times (1.6 - 0.4) = 1.2$ · $Q = 0 \times 1.6 = 0$

**t = 2.1 — llegada del cliente 3**
- Servidor ocupado → cola = 2. Se guarda su arribo.
- Próxima llegada: $2.1 + A_4 = 3.8$. Próxima salida sigue en 2.4.
- $B = 0 \times 0.4 + 1 \times (2.1 - 0.4) = 1.7$ · $Q = 0 \times 1.6 + 1 \times (2.1 - 1.6) = 0.5$

**t = 2.4 — salida del cliente 1**
- Hay clientes esperando → el servidor toma al cliente 2 y lo atiende inmediatamente. Cola = 1 (queda el cliente 3).
- $D_2 = 2.4 - 1.6 = 0.8$. Demoras completadas = 2, tiempo total en cola = $0 + 0.8 = 0.8$.
- Próxima salida: $2.4 + S_2 = 3.1$.
- $B = 0 \times 0.4 + 1 \times (2.4 - 0.4) = 2.0$ · $Q = 0 \times 1.6 + 1 \times 0.5 + 2 \times (2.4 - 2.1) = 1.1$

> **Patrón a memorizar**: el área se acumula **antes** de actualizar la variable de estado, usando `área += (Reloj − TUE) × valor_viejo`, y recién después se actualiza el valor y se hace `TUE = Reloj`.

### Lógica de las rutinas (versión Law)

**Evento de llegada**

```
1. Programar el siguiente evento de llegada
2. ¿El servidor está ocupado?
   SÍ:
      2.1. Cola += 1
      2.2. ¿Está la cola llena?
           SÍ  → escribir mensaje de error y detener la simulación
           NO  → guardar la hora de llegada de este cliente
   NO:
      2.1. Fijar el tiempo en cola = 0 para este cliente y recopilar estadísticas
      2.2. Incrementar en 1 el número de clientes que completaron la cola
      2.3. Poner el servidor en estado ocupado
      2.4. Programar un evento de salida para este cliente
3. Retornar
```

**Evento de salida**

```
1. ¿Está la cola vacía?
   SÍ:
      1.1. Poner el servidor en estado inactivo
      1.2. Eliminar el evento de salida de consideración (poner en ∞)
   NO:
      1.1. Cola -= 1
      1.2. Calcular el tiempo en cola del cliente que entra en servicio y recopilar estadísticas
      1.3. Incrementar en 1 el número de clientes que completaron tiempo en cola
      1.4. Programar un evento de salida para este cliente
      1.5. Mover cada cliente en cola un lugar hacia adelante
2. Retornar
```

### Pseudocódigo completo con acumuladores (versión cátedra)

> De `fuentes/practica/ejercicios-resueltos/Ejercicio 1 resuelto.pdf`. **Esta es la versión que piden
> escribir en los ejercicios y en los finales** ("hacer una rutina en la que se vea el cálculo de al
> menos una medida de rendimiento").

Acumuladores: `q` (áreas de la cola), `b` (áreas de utilización del servidor), `d` (suma de demoras),
`cli_at` (clientes atendidos), `TUE` (tiempo del último evento), `TIOS` (tiempo en que el servidor
empezó a estar ocupado).

```
PRINCIPAL
  Inicialización
  Mientras Reloj <= Fin_simulación
      Tiempos
      Si evento_seleccionado = 'A'  → ir a Arribo
      Sino                          → ir a Partida
  Fin mientras
  Reporte

TIEMPOS
  Buscar en la LEV el evento con menor tiempo de ocurrencia
  Reloj = ese tiempo

INICIALIZACIÓN
  Reloj = 0 ; q = 0 ; b = 0 ; d = 0
  cli_at = 0                       // clientes atendidos
  n = 0                            // clientes en cola
  S = 'D'                          // servidor desocupado
  Generar tiempo de arribo
  Guardar en LEV(A, tiempo de arribo)
  Guardar en LEV(P, ∞)             // para que Tiempos elija sí o sí el Arribo
  VTA = 0                          // vector de tiempos de arribo
  TUE = 0

ARRIBO
  Si S = 'O'                       // servidor ocupado
      q = q + (Reloj - TUE) * n    // acumular área de la cola ANTES de cambiar n
      n = n + 1
      Guardar Reloj en VTA
  Sino
      S = 'O'
      TIOS = Reloj                 // el servidor empieza a estar ocupado
      cli_at = cli_at + 1
      Generar tiempo de servicio
      Guardar en LEV(P, Reloj + tiempo de servicio)
  Fin Si
  Generar próximo arribo           // el Arribo se llama a sí mismo
  Guardar en LEV(A, Reloj + tiempo de próximo arribo)
  TUE = Reloj

PARTIDA
  Si n = 0
      S = 'D'
      b = b + (Reloj - TIOS)       // acumular área del servidor
      Guardar en LEV(P, ∞)
  Sino
      q = q + (Reloj - TUE) * n
      n = n - 1                    // el primero de la cola entra al servidor
      d = d + (Reloj - VTA[tiempo de ingreso de ese cliente])
      cli_at = cli_at + 1
      Generar tiempo de servicio
      Guardar en LEV(P, Reloj + tiempo de servicio)
  Fin Si
  TUE = Reloj

REPORTE
  q(T)  = q / T                    // tamaño promedio de la cola
  u(T)  = b / T                    // utilización del servidor
  d     = d / cli_at               // demora promedio
```

### Variante: dos servidores en serie (ejercicio 2)

> De `fuentes/practica/ejercicios-resueltos/Ejercicio 2 resuelto.pdf`. Modificaciones al modelo base.

Dos servidores **en serie**, con dos colas. Los clientes que van al servidor 2 son **los que salen del
servidor 1** (ejemplo: recepcionista → médico).

**Punto conceptual clave**: **NO existe una variable exógena "Arribo 2"**. Si la hubiera, sería como si
alguien entrara directamente al médico sin pasar por la recepcionista.

**Eventos**: `A1` (arribo), `P1/A2` (partida del servidor 1 **y** arribo al servidor 2 — es un evento
doble, un solo módulo), `P2` (partida del servidor 2).

Diagrama de desencadenamiento:

```
   A1 ──si S1='D'──> P1/A2 ──si S2='D'──> P2
   ↺                   ↺ (si n1>0)          ↺ (si n2>0)
```

> Notar que en el módulo `P1/A2`, la parte "Arribo servidor 2" **no genera un arribo nuevo** — por eso
> en el diagrama no hay una flecha entera apuntándose a sí misma como en el `A1`.

Todas las variables de estado se duplican: $n_1, n_2$, $S_1, S_2$, $A_{q1}, A_{q2}$, $d_1, d_2$,
$cli\_at_1, cli\_at_2$, $VTA_1, VTA_2$, $TUE_1, TUE_2$.

### La familia completa de ejercicios de práctica

> De `fuentes/practica/ejercicios-resueltos/` (Sara De Federico). Todos son variaciones sobre la cola
> simple, y **es de acá que salen los ejercicios de los finales**. Vale la pena tener claro qué cambia
> en cada uno, porque el enunciado del examen siempre es una variante nueva de esta familia.

| Ejercicio | Sistema | Qué cambia respecto de la cola simple |
|---|---|---|
| **Base 2016** | Cola simple **sin medidas de rendimiento** | Es el esqueleto mínimo para que la simulación corra. Sirve de base para construir cualquier otro |
| **1** | Cola simple completa | Agrega los acumuladores $q$, $b$, $d$ y las tres medidas de rendimiento |
| **2** | **Dos servidores en serie** | Dos colas; el evento `P1/A2` es **doble**; no hay variable exógena "arribo 2" |
| **3** | **$k$ servidores en paralelo** | Un solo arribo, **$k$ eventos de partida $P_i$** ($i = 1..k$). En el diagrama se representan con un **nodo de doble línea** (doble círculo). Todos los servidores tienen la misma distribución de servicio |
| **6** | **$k$ operarios reparando 5 máquinas** | **Población finita** (5 máquinas) → la población finita **delimita también el tamaño de la cola**. Cada cliente es individual y su arribo es exclusivo: una máquina en cola **no puede volver a romperse**. La cola **no es FIFO**: hay prioridad por tiempo de reparación (la cola se vuelve un vector ordenado de menor a mayor). La medida de rendimiento es un **costo** |
| **7.1** | **Dos secciones en serie, la segunda con $k$ servidores** | Se pide **identificar el objetivo de optimización** antes de modelar, y elegir las medidas apropiadas según qué problema se detecte (servidores ociosos vs. cola colapsada) |

**El nodo de doble círculo** (ejercicio 3) es notación de la cátedra y aparece en el final 2017: *"era
un arribo simple y partida con doble círculo, para considerar los 4 consultorios"*. Significa **$k$
instancias del mismo evento**:

```
      ┌───────────┐                      ╔═══════════╗
   ┌─>│  A        │─── si Sᵢ = 'D' ─────>║  Pᵢ       ║──┐
   └──│  (Arribo) │                      ║ i = 1..k  ║<─┘
      └───────────┘                      ╚═══════════╝
                                          si n > 0
```

**Detalle del ejercicio 6 que se puede preguntar** — en población finita, la máquina no sale
físicamente del sistema al ser reparada: queda **inutilizada para trabajar** mientras espera y se
repara, y recién cuando termina la reparación se puede determinar cuándo se volverá a descomponer.
Por eso en el diagrama la flecha va **desde el evento de reparación $R_k$ hacia el de descompostura
$D_i$**, y no al revés. La medida de rendimiento es el costo por hora:

$$\text{Costo promedio por hora} = \frac{50 \times A_{hd} + 10 \times k}{800}$$

donde $A_{hd}$ es la acumulada de horas de máquina detenida y $k$ la cantidad de operarios. Se hace
**una corrida por cada $k$** y se compara.

> **Lo que suelen pedir en el examen** (final 2017, final 2015): (a) el diagrama de desencadenamiento
> de eventos, (b) **qué información falta** en el enunciado, (c) las medidas de rendimiento
> apropiadas, (d) una rutina en pseudocódigo donde se vea el cálculo de al menos una medida, y (e) el
> análisis de resultados **específico para ese ejercicio**, no la teoría general. La consigna suele
> traer datos de contexto que **no forman parte del modelo** — hay que identificarlos y descartarlos.
>
> Y "en los ejercicios se suele pedir **un esquema del sistema real**", que es un dibujo aparte del
> diagrama de eventos.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Law cap. 1, secciones 1.4, 1.4.1, 1.4.3
- `fuentes/practica/ejercicios-resueltos/Ejercicio 1 resuelto.pdf` y `Ejercicio 2 resuelto.pdf` (De Federico)
- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — sección 3

---

## Unidad 4 — Modelo de inventarios (s, S)

> Pregunta fija en el parcial (2021-10 P1 y P16, 2021-12 P5) y en el final oral (2020-08).

### Planteo del problema

Una empresa vende **un solo producto** y quiere decidir cuántos ítems tener en inventario durante los
próximos $n$ meses. El objetivo es **comparar políticas de pedido** distintas.

- **Tiempo entre demandas**: variables aleatorias IID con distribución **exponencial**, media 0.1 meses.
- **Tamaño de la demanda $D$**: variable aleatoria IID (independiente del momento en que ocurre la demanda), con una distribución discreta dada (típicamente D ∈ {1,2,3,4} con sus probabilidades).
- **Revisión periódica**: al **comienzo de cada mes** la empresa revisa su nivel de inventario y decide cuántos artículos pedir.

### Política de reordenamiento (s, S)

Siendo $I$ el nivel de inventario al comienzo del mes, y $Z$ la cantidad a pedir:

$$Z = \begin{cases} S - I & \text{si } I < s \\ 0 & \text{si } I \ge s \end{cases}$$

- **$s$** = punto de pedido (reorder point).
- **$S$** = tope (nivel objetivo).

**Costo de pedido**: $K + i\,Z$, donde $K$ es el **costo fijo** de pedido e $i$ es el **costo por artículo** pedido. Si $Z = 0$, no se incurre en ningún costo.

**Tiempo de entrega (lead time)**: variable aleatoria **uniforme entre 0.5 y 1 mes**.

### Backlog e inventario negativo

- Si hay suficiente inventario, la demanda se satisface de inmediato.
- Si la demanda supera el inventario disponible, el excedente queda **en espera (backlog)** y se cubre con futuras entregas. **Esto hace que el inventario pueda ser negativo.**
- Cuando llega un pedido, primero cubre el backlog y el resto (si queda) se suma al inventario.

> **Pregunta frecuente #9 — diferencia con Investigación Operativa**: en IO el control del inventario es
> **continuo** y el pedido se dispara apenas se llega al nivel mínimo. Acá el control es **periódico**
> (una revisión al inicio de cada mes), y por eso pueden generarse niveles **negativos** de inventario
> entre revisiones.

### Los tres niveles de inventario

| Símbolo | Definición | Significado |
|---|---|---|
| $I(t)$ | Nivel de inventario en el instante $t$ | Puede ser positivo, cero o **negativo** |
| $I^+(t) = \max\{I(t), 0\}$ | Artículos en **existencia física** en $t$ | Lo que realmente hay en el depósito |
| $I^-(t) = \max\{-I(t), 0\}$ | Cantidad en **backlog** en $t$ | Unidades demandadas y no entregadas por falta de stock |

Promedios sobre el período de $n$ meses:

$$\bar{I}^+ = \frac{\int_0^n I^+(t)\,dt}{n} \qquad\qquad \bar{I}^- = \frac{\int_0^n I^-(t)\,dt}{n}$$

### Los costos (esto es lo que preguntan textual)

| Costo | Fórmula | Qué incluye |
|---|---|---|
| **Costo de pedido** | $C_p = K + i\,Z$ | $K$ costo fijo, $i$ costo por artículo, $Z$ cantidad pedida |
| **Costo de almacenamiento** (holding, $h$) | $C_{pa} = \bar{I}^+ \cdot h$ | Alquiler del almacén, seguros, impuestos, mantenimiento y **costo de oportunidad del capital inmovilizado** |
| **Costo por faltante** (shortage, $\pi$ o $p$) | $C_{pr} = \bar{I}^- \cdot \pi$ | Costos administrativos y **pérdida de buena voluntad** de los clientes |

$$\text{Costo total promedio mensual} = \frac{\text{costo de pedido acumulado}}{n} + \bar{I}^+ h + \bar{I}^- \pi$$

> **Cuidado con un error que circula en los exámenes resueltos**: en el parcial 2021-12-02 la respuesta
> a la pregunta 5 invierte $h$ y $\pi$, y también confunde $i$ con $Z$. La versión correcta es la de
> arriba y la del parcial 2021-10-23: **$h$ va con $I^+$** (lo que tenés guardado) y **$\pi$ va con
> $I^-$** (lo que debés). Y en $K + iZ$, $i$ es el costo unitario y $Z$ la cantidad.

### Los cuatro tipos de evento (y por qué el orden importa)

> Detalle fino del apunte de Weitz (Law §1.5.2) que se presta para pregunta de parcial.

| Evento | Tipo |
|---|---|
| Arribo de un pedido del proveedor a la empresa | **1** |
| Demanda del producto por parte de un cliente | **2** |
| **Fin de la simulación** después de $n$ meses | **3** |
| Evaluación de inventario (y posible pedido) al comienzo del mes | **4** |

**Por qué el fin de simulación es el tipo 3 y no el 4**: en el instante $t = n$ quedan programados
**los dos** eventos —"fin de simulación" y "evaluación de inventario"— y se quiere que se ejecute
primero el fin. Como la simulación ya terminó, **no tiene sentido evaluar el inventario y
eventualmente pedir**, incurriendo en un costo de pedido por una orden que nunca va a llegar. La
rutina de temporización, ante un empate de tiempos, **le da preferencia al evento de número más
bajo** — por eso se le asigna el 3.

> **Regla general que vale la pena recordar**: un modelo de simulación debe diseñarse para procesar
> los eventos en el orden apropiado cuando hay empates de tiempo.

**Variables de estado del modelo**: el nivel de inventario $I(t)$, la **cantidad de un pedido
pendiente** de la empresa al proveedor, y el **tiempo del último evento** (necesario para computar las
áreas bajo $I^+(t)$ e $I^-(t)$).

**Diagrama de eventos** (event graph, fig. 1.55 de Law): cuatro nodos — *Order arrival*, *Demand*,
*Evaluate*, *End simulation*. **Demand** y **Evaluate** se auto-programan (arco que vuelve sobre sí
mismos). De **Evaluate** sale un arco hacia **Order arrival**. **End simulation** se programa una sola
vez al inicio.

### Los tres generadores que hace falta programar

1. **Tiempos entre demandas** → exponencial, mismo algoritmo que en la cola simple: $t = -E[X]\ln r$.
2. **Tamaño de la demanda $D$** → discreta, por transformada inversa: se divide el intervalo unitario en subintervalos **contiguos** definidos por las **probabilidades acumuladas**, y se devuelve el $D$ del subintervalo en el que cae $U$. Con los valores canónicos de Law ($D=1,2,3,4$ con $p = 1/6, 1/3, 1/3, 1/6$): $C_1 = [0,\frac{1}{6})$, $C_2 = [\frac{1}{6},\frac{1}{2})$, $C_3 = [\frac{1}{2},\frac{5}{6})$, $C_4 = [\frac{5}{6},1]$. El ancho de cada subintervalo **es** la probabilidad buscada — de ahí que el método funcione.
3. **Demora del proveedor** → uniforme en $[a,b]$: $a + U(b-a)$.

### Parámetros del caso canónico de Law

Por si te dan el ejercicio "como se vio en clase" sin datos:

| Parámetro | Valor |
|---|---|
| Media del tiempo entre demandas | 0,1 mes |
| $D$ | 1 ($p=1/6$), 2 ($p=1/3$), 3 ($p=1/3$), 4 ($p=1/6$) |
| Lead time | Uniforme en $[0{,}5;\ 1]$ mes |
| $K$ (setup cost) | \$32 |
| $i$ (incremental cost) | \$3 |
| $h$ (holding cost) | \$1 por ítem por mes |
| $\pi$ (backlog cost) | \$5 por ítem por mes |
| $I(0)$ | 60, sin pedidos pendientes |
| $n$ | 120 meses |

Y se comparan **nueve políticas** $(s,S)$:

| $s$ | 20 | 20 | 20 | 20 | 40 | 40 | 40 | 60 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| $S$ | 40 | 60 | 80 | 100 | 60 | 80 | 100 | 80 | 100 |

usando el **costo total promedio por mes** (suma de los tres costos promedio) como criterio.

> **Nota de Law que se puede citar**: se ignora que sigue habiendo costos de almacenamiento cuando
> $I^+(t) = 0$. Como el objetivo es **comparar** políticas y ese costo es independiente de la política
> usada, ignorarlo no afecta la decisión de cuál es la mejor.

### Lógica de las rutinas

**Evento de llegada de pedido**
```
1. Incrementar el nivel de inventario en la cantidad previamente pedida
2. Eliminar el evento de llegada de pedido de consideración (∞)
3. Retornar
```

**Evento de demanda**
```
1. Generar el tamaño de esta demanda
2. Disminuir el nivel de inventario en ese tamaño
3. Programar el siguiente evento de demanda
4. Retornar
```

**Evento de evaluación de inventario** (el que corre al inicio de cada mes)
```
1. ¿I(t) < s?
   SÍ:
      1.1. Determinar la cantidad a pedir: Z = S - I(t)
      1.2. Incluir el costo de pedido (K + i·Z) y acumular estadísticas
      1.3. Programar el evento de llegada de pedido para esta orden
           (Reloj + lead time, uniforme entre 0.5 y 1)
2. Programar el siguiente evento de evaluación de inventario (Reloj + 1 mes)
3. Retornar
```

**Actualizar acumuladores estadísticos de tiempo promedio**
```
1. ¿Fue I(t) durante el intervalo anterior negativo, cero o positivo?
   Negativo → actualizar el área debajo de I⁻(t)
   Positivo → actualizar el área debajo de I⁺(t)
   (Cero    → no acumula en ninguno de los dos)
2. Retornar
```

**Diagrama de desencadenamiento de eventos**

```
   Control de inventario ──> Arribo de pedido
        ↺ (auto-referencia)

   Demanda
        ↺ (auto-referencia)
```

> Los dos eventos auto-referenciados (Control de inventario y Demanda) son los que sostienen el
> avance del sistema; el Arribo de pedido solo lo dispara el Control.

### Medidas de desempeño (nomenclatura de la cátedra)

Del final resuelto 2020-08-06:

| Medida | Fórmula | Qué es |
|---|---|---|
| CCP | $ACP / \text{Reloj}$ | Costo de la cantidad pedida (ACP = acumulado de cantidad pedida) |
| CUI | $AIP \cdot h$ | Costo de las unidades en inventario (AIP = acumulado inventario positivo) |
| CUP | $AIN \cdot \pi / \text{Reloj}$ | Costo de las unidades perdidas (AIN = acumulado inventario negativo) |
| **CMP** | $CCP + CUI + CUP$ | **Costo mensual promedio** — es la medida que se compara entre políticas |

### Salida y discusión (Law §1.5.6) — entra, está en las diapositivas del profe

Corrida de 120 meses con $I(0)=60$, $K=32$, $i=3$, $h=1$ y $\pi=5$. Para cada una de las 9 políticas, el informe da el costo total promedio por mes y sus tres componentes:

| (s, S) | Total | Pedido | Mantenimiento | Faltante |
|---|---|---|---|---|
| (20, 40) | 126,61 | 99,26 | 9,25 | 18,10 |
| **(20, 60)** | **122,74** | 90,52 | 17,39 | 14,83 |
| (20, 80) | 123,86 | 87,36 | 26,24 | 10,26 |
| (20, 100) | 125,32 | 81,37 | 36,00 | 7,95 |
| (40, 60) | 126,37 | 98,43 | 25,99 | 1,95 |
| (40, 80) | 125,46 | 88,40 | 35,92 | 1,14 |
| (40, 100) | 132,34 | 84,62 | 46,42 | 1,30 |
| (60, 80) | 150,02 | 105,69 | 44,02 | 0,31 |
| (60, 100) | 143,20 | 89,05 | 53,91 | 0,24 |

**Lo que concluye Law:**

1. **Con $s=20$ fijo, al subir $S$:**
   - el mantenimiento sube;
   - el faltante baja;
   - el costo de pedido baja, porque se piden lotes más grandes, menos veces, y el fijo $K$ se paga menos veces.
2. **Con $S=100$ fijo, al subir $s$:**
   - el faltante baja;
   - el mantenimiento sube, porque se deja caer menos el inventario.
3. **La dirección de cada componente se podía prever; la magnitud no.** Y como los componentes van en sentidos opuestos, sin simular no se sabe ni para dónde va el total.
4. **(20, 60) parece la mejor, pero es una sola corrida** (una muestra de tamaño 1, con mucha varianza). Con otros números aleatorios los valores, **y el orden de las políticas**, pueden cambiar.
5. **Con la duración de la corrida fijada por el problema, una corrida por política no alcanza.** Cuántas corridas hacen falta lo trata el cap. 9.
6. **Aun con el mismo generador, los resultados variaron entre lenguajes, compiladores y computadoras** (apéndice 1C).

El dibujo del nivel de inventario y de los eventos está en `estudio/resumen-parcial1.md` §5 (figuras `figs/p1-inventario-*.png`).

### Ejercicio resuelto tipo — simulación numérica del inventario a mano

> ⚠️ **Esto apareció como ejercicio en los parciales 2024 (P2) y 2025 (punto 3).** Es el único ejercicio
> de cálculo numérico de los parciales recientes. Te dan los parámetros y **cinco números aleatorios**,
> y tenés que llegar al costo total promedio mensual.

**Consigna 2025-10-04**: determinar el costo total promedio mensual para un sistema de inventario con
la política de pedidos vista en clase, con estos datos:

| Dato | Valor |
|---|---|
| Tiempo entre demandas | Exponencial con **media 0,55** |
| Demora del proveedor (lead time) | Uniforme en $[0{,}5;\ 1]$ |
| Tamaño de la demanda | $D=3$ con $p=1/3$ · $D=4$ con $p=1/6$ · $D=5$ con $p=1/6$ · $D=6$ con $p=1/3$ |
| Costos | $K = 50$ · $i = 5$ · $h = 2{,}5$ · $\pi = 6$ |
| Política e inicio | $s = 30$ · $S = 60$ · $I_0 = 40$ |
| Números aleatorios | 0,9501 — 0,1304 — 0,9700 — 0,3546 — 0,9258 |

*(La versión 2024 es idéntica en estructura: media 0,4, lead time uniforme $[0{,}2;0{,}6]$, $D$ con
probabilidades 1/8, 1/4, 3/8, 1/4, $K=20$, $i=5$, $h=2{,}5$, $\pi=6$, $s=15$, $S=30$, $I_0=20$,
números 0,9015 — 0,1096 — 0,8901 — 0,3546 — 0,9317.)*

#### Paso 1 — armar los tres generadores por transformada inversa

**a) Tiempo entre demandas** (exponencial, media $E[X] = 0{,}55$, o sea $\alpha = 1/0{,}55$):

$$t = -E[X]\ln r = -0{,}55\,\ln r$$

**b) Tamaño de la demanda** (discreta) — se acumula la distribución:

| $D$ | $p$ | $F(D)$ acumulada | Intervalo de $r$ |
|---|---|---|---|
| 3 | 1/3 ≈ 0,3333 | 0,3333 | $0 \le r < 0{,}3333$ |
| 4 | 1/6 ≈ 0,1667 | 0,5000 | $0{,}3333 \le r < 0{,}5000$ |
| 5 | 1/6 ≈ 0,1667 | 0,6667 | $0{,}5000 \le r < 0{,}6667$ |
| 6 | 1/3 ≈ 0,3333 | 1,0000 | $0{,}6667 \le r \le 1$ |

**c) Demora del proveedor** (uniforme en $[a,b] = [0{,}5;\ 1]$):

$$L = a + (b-a)\,r = 0{,}5 + 0{,}5\,r$$

#### Paso 2 — precalcular los valores de cada número aleatorio

Conviene hacer esta tabla primero, porque no sabés de antemano para qué se va a usar cada número:

| $r$ | Como tiempo: $-0{,}55\ln r$ | Como demanda | Como lead time: $0{,}5+0{,}5r$ |
|---|---|---|---|
| 0,9501 | $-0{,}55 \times (-0{,}05119) = 0{,}0282$ | 6 | 0,9751 |
| 0,1304 | $-0{,}55 \times (-2{,}03715) = 1{,}1204$ | 3 | 0,5652 |
| 0,9700 | $-0{,}55 \times (-0{,}03046) = 0{,}0168$ | 6 | 0,9850 |
| 0,3546 | $-0{,}55 \times (-1{,}03677) = 0{,}5702$ | 4 | 0,6773 |
| 0,9258 | $-0{,}55 \times (-0{,}07710) = 0{,}0424$ | 6 | 0,9629 |

#### Paso 3 — correr los eventos

Los números se consumen **en el orden dado, a medida que la simulación los necesita**. Arranca así:

**$t = 0$ — Evaluación de inventario.** $I = 40$. ¿$I < s$? $40 \not< 30$ → **$Z = 0$, no se pide nada, costo de pedido = 0.** Se programa la próxima evaluación en $t = 1$.
Se genera el primer tiempo entre demandas con $r_1 = 0{,}9501$ → $0{,}0282$. Próxima demanda en $t = 0{,}0282$.

**$t = 0{,}0282$ — Demanda.** Tamaño con $r_2 = 0{,}1304$ → $D = 3$. $I: 40 \to 37$.
Área acumulada de $I^+$: $40 \times (0{,}0282 - 0) = 1{,}128$.
Próximo tiempo entre demandas con $r_3 = 0{,}9700$ → $0{,}0168$. Próxima demanda en $t = 0{,}0450$.

**$t = 0{,}0450$ — Demanda.** Tamaño con $r_4 = 0{,}3546$ → $D = 4$. $I: 37 \to 33$.
Área acumulada de $I^+$: $+\ 37 \times (0{,}0450 - 0{,}0282) = 0{,}622$ → total 1,750.
Próximo tiempo con $r_5 = 0{,}9258$ → $0{,}0424$. Próxima demanda en $t = 0{,}0874$.

**$t = 0{,}0874$ — Demanda.** Acá **se agotan los números aleatorios provistos**: harían falta más para
el tamaño de esta demanda y para seguir.

> ⚠️ **Confirmar con la cátedra el protocolo exacto**: con cinco números y el orden de consumo natural
> (tiempo, tamaño, tiempo, tamaño, tiempo…) la simulación no llega ni al primer mes, así que el
> enunciado tiene que estar asumiendo otra cosa — por ejemplo que los cinco números son **solo tamaños
> de demanda** con tiempos entre demandas dados por la media, o que la corrida es de un número fijo de
> demandas y no de meses. **El procedimiento de arriba es el correcto; lo que falta confirmar es cuántos
> eventos hay que simular y en qué orden se consumen los números.**

#### Paso 4 — cerrar el cálculo de costos

Una vez terminada la corrida de $n$ meses, se arma:

$$\bar{I}^+ = \frac{\text{área acumulada bajo } I^+(t)}{n} \qquad \bar{I}^- = \frac{\text{área acumulada bajo } I^-(t)}{n}$$

$$\boxed{\text{CMP} = \underbrace{\frac{\sum (K + iZ)}{n}}_{\text{costo de pedido}} \ +\ \underbrace{\bar{I}^+ \cdot h}_{\text{almacenamiento}} \ +\ \underbrace{\bar{I}^- \cdot \pi}_{\text{faltante}}}$$

**Checklist para no perder puntos en este ejercicio:**

- [ ] Acumular el área **antes** de actualizar $I$, con `área += (Reloj − TUE) × I_viejo`.
- [ ] Separar el área en $I^+$ y $I^-$ según el **signo de $I$ en el intervalo anterior**, no en el actual.
- [ ] El costo de pedido solo se cobra si $Z > 0$ (si $I \ge s$ no hay costo, **ni siquiera el fijo $K$**).
- [ ] El pedido **no llega en el momento**: llega en $t + L$ con $L$ generado uniforme.
- [ ] Cuando llega el pedido, primero **cubre el backlog** y el resto va al inventario.
- [ ] Dividir por $n$ (meses), no por la cantidad de eventos.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Law cap. 1, secciones 1.5, 1.5.1, 1.5.2
- `fuentes/examenes/parciales/2021/2021-10-23.pdf` — preguntas 1 y 16
- `fuentes/examenes/finales/Final 2020-08-06 (Resuelto).docx`
- `fuentes/teoria-flamini/Plantilla Inventario.pdf`

---

## Unidad 5 — Pasos de un estudio de simulación

> ⚠️ **Hay dos listas de 10 pasos distintas** y las dos circulan en los exámenes. La de **Law** y la de
> **Weitz**. Los parciales resueltos usan la de **Weitz** (hablan de "escenario pesimista, optimista e
> intermedio", que solo aparece ahí). El enunciado del TPI, en cambio, usa la de **Law**. Conviene
> saber las dos y, si te piden "desarrolle los pasos a) y b)", identificar por el vocabulario cuál te
> están pidiendo.

### Los 10 pasos de Law

1. **Formular el problema y planificar el estudio.** El problema lo plantea el gerente, pero puede no estar bien definido — es un proceso iterativo. Reuniones iniciales con gerente, analistas y expertos (SMEs) para definir: objetivos generales y preguntas específicas, métricas de desempeño, alcance del modelo y configuraciones a modelar, cronograma y recursos. Seleccionar el software de simulación.
2. **Recopilar datos y definir el modelo.** Ninguna persona ni documento alcanza por sí solo; puede haber información errónea (hay que identificar a los verdaderos expertos); los procedimientos pueden no estar formalizados. Obtener datos para parámetros y distribuciones. **Redactar un documento de supuestos.** Si se puede, recopilar datos del sistema actual para validar después. Elegir el nivel de detalle según objetivos, disponibilidad de datos, credibilidad, opiniones de expertos y limitaciones de recursos. **No debe haber correspondencia uno a uno entre cada elemento del modelo y cada elemento del sistema.** Empezar simple y crecer.
3. **Validar el documento de supuestos.** Revisión estructurada ante gerentes, analistas y expertos. Asegura corrección y completitud, fomenta la apropiación del modelo, y **debe hacerse antes de programar** para evitar reprocesos.
4. **Construir y verificar el programa.** Programar el modelo y **verificarlo** (debugging): asegurar que corre como se pretendía.
5. **Realizar corridas piloto.** Ejecuciones preliminares para preparar la validación.
6. **Validar el modelo programado.** Si existe un sistema real, comparar resultados del modelo con datos reales. Revisión por analistas y expertos. **Análisis de sensibilidad** para identificar los factores críticos.
7. **Diseñar experimentos.** Para cada configuración: duración de la simulación, período de calentamiento (si aplica), número de repeticiones independientes (con distintos números aleatorios).
8. **Realizar corridas de producción.** Corridas completas para el análisis formal.
9. **Analizar los datos de salida.** Desempeño absoluto de cada configuración y comparación relativa entre alternativas.
10. **Documentar, presentar y utilizar resultados.** Documentar supuestos, programa y resultados. Usar animaciones para audiencias no técnicas. Explicar el proceso de modelado y validación para ganar credibilidad. Usar los resultados en la toma de decisiones si son válidos y creíbles.

> **Verificación vs. validación** — se toma seguido:
> - **Verificación** (paso 4): ¿el programa hace lo que yo quise programar? Es debugging.
> - **Validación** (pasos 3 y 6): ¿el modelo representa el sistema real? Se hace comparando con datos reales y con el juicio de los expertos.

### Los 10 pasos de Weitz

1. **Definición del sistema bajo estudio.** Establecer objetivos y supuestos. Definir variables de decisión, sus interacciones y alcances. Desarrollar el modelo conceptual con fronteras, elementos, flujos y variables clave.
2. **Generación del modelo base.** Traducir el modelo conceptual a lenguaje de simulación. Incluir interrelaciones entre subsistemas. Definir animaciones si hacen falta. Incorporar variables aleatorias y sus distribuciones. **No demasiado detallado.**
3. **Recolección y análisis de datos.** Recopilar información estadística de las variables aleatorias. Validar calidad y formato. Si la información es insuficiente, hacer estudios estadísticos. Identificar las distribuciones de probabilidad apropiadas.
4. **Generación del modelo preliminar.** Integrar análisis de datos, supuestos e información requerida. Estimar rangos de variación o valores constantes para procesos nuevos. Sugerir distribuciones basadas en experiencia.
5. **Verificación del modelo.** Comprobar la correcta programación. Validar el funcionamiento de los parámetros. Detectar errores de programación o de alimentación de datos. Actualizar supuestos si cambiaron durante el desarrollo.
6. **Validación del modelo.** Probar el modelo con información real o condiciones actuales de operación. Validar el comportamiento con las expectativas del cliente. Justificar comportamientos contrarios a la experiencia de los especialistas. Para procesos nuevos, usar escenarios sugeridos por el cliente.
7. **Generación del modelo final.** Modelo validado y listo. **Será el modelo base para comparar escenarios** (modelo raíz).
8. **Definición de escenarios.** Acordar con el cliente los escenarios a analizar. **Se suele usar: pesimista, optimista e intermedio** para la variable de respuesta más importante. Considerar múltiples variables de respuesta. Usar las herramientas de simulación para múltiples réplicas. El analista también puede sugerir escenarios que considere importantes, para reducir las combinaciones posibles.
9. **Análisis de sensibilidad.** Comparar estadísticamente los mejores escenarios. Analizar la **intersección de los intervalos de confianza**. Si hay traslape, hacer más réplicas o aumentar el tiempo de simulación para acortar los intervalos y poder diferenciar las soluciones.
10. **Documentación y conclusiones.** Documentar el modelo completo para uso futuro: supuestos, distribuciones, alcances, limitaciones, consideraciones de programación. Agregar sugerencias sobre el uso del modelo y sobre los resultados. Presentar conclusiones. Elaborar reportes ejecutivos para la presentación final.

### Cómo se toma esto en el parcial

La forma típica es: *"Desarrolle los siguientes pasos a) y b) en la realización de un estudio de
simulación: a) la determinación de los escenarios para el análisis, b) la documentación del modelo,
sugerencias y conclusiones"* (parcial 2021-10 P5 y 2021-12 P6). Eso es **Weitz pasos 8 y 10**.

Otra variante: *"Luego de la definición del sistema bajo estudio y la generación del modelo de
simulación base, se debe efectuar: a) la recolección y el análisis de datos, y b) la generación del
modelo preliminar"* (parcial 2021-10 P14). Eso es **Weitz pasos 3 y 4**.

> Es decir: **te dan el nombre del paso y tenés que desarrollarlo**. Vale la pena memorizar el nombre
> exacto de los 10 pasos de Weitz en orden.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Law 1.7 y Weitz 1.5
- `fuentes/examenes/parciales/2021/2021-10-23.pdf` — preguntas 5 y 14
- `fuentes/examenes/parciales/2021/2021-12-02.txt` — pregunta 6
- `fuentes/examenes/finales/Final 2020-08-06 (Resuelto).docx`

---
## Unidad 6 — Elementos de probabilidad

> Ross, *Simulation*, cap. 2. En los parciales 2022, 2023 y 2024 hay **tres preguntas de esta unidad**
> (esperanza/varianza con demostración, una variable aleatoria a elección, y proceso de Poisson).

### 6.1 Espacio muestral y eventos

- **$S$**: espacio muestral, el conjunto de todos los resultados posibles del experimento.
- **$A$**: evento, subconjunto de $S$ formado por resultados posibles.
- **Unión** $A \cup B$: los resultados que están en $A$, en $B$ o en ambos.
- **Intersección** $AB$ (o $A \cap B$): los resultados que están en $A$ **y** en $B$.
- **Complemento** $A^c$: todos los resultados de $S$ que **no** están en $A$. $A^c$ ocurre ⟺ $A$ no ocurre. $S^c = \emptyset$.
- **Mutuamente excluyentes**: si $AB = \emptyset$, $A$ y $B$ no pueden ocurrir a la vez.

### 6.2 Axiomas de probabilidad

Para cada evento $A$ existe un número $P(A)$ que cumple:

| Axioma | Enunciado | Lectura |
|---|---|---|
| **1** | $0 \le P(A) \le 1$ | La probabilidad de que el resultado esté en $A$ es un número entre 0 y 1 |
| **2** | $P(S) = 1$ | Con probabilidad 1, el resultado es un elemento del espacio muestral |
| **3** | $P\left(\bigcup_{i=1}^{n} A_i\right) = \sum_{i=1}^{n} P(A_i)$ para eventos mutuamente excluyentes | Para eventos mutuamente excluyentes, la probabilidad de que **al menos uno** ocurra es la suma de sus probabilidades |

**Consecuencia inmediata**: como $A$ y $A^c$ son mutuamente excluyentes y $A \cup A^c = S$:

$$1 = P(S) = P(A \cup A^c) = P(A) + P(A^c) \implies \boxed{P(A^c) = 1 - P(A)}$$

### 6.3 Probabilidad condicional e independencia

$$P(A|B) = \frac{P(AB)}{P(B)}$$

Si $P(A|B) = P(A)$, entonces $A$ y $B$ son **independientes** y se cumple $P(AB) = P(A)\,P(B)$. La relación es **simétrica**: si $A$ es independiente de $B$, $B$ es independiente de $A$.

### 6.4 Variables aleatorias

Una **variable aleatoria** es una cantidad numérica determinada por el resultado del experimento. Su **función de distribución** es:

$$F(x) = P(X \le x)$$

- **Discreta**: asume un número finito (o contable) de valores. Su **función de masa de probabilidad** es $p(x) = P(X = x)$, con $\sum_{i=1}^{\infty} p(x_i) = 1$.
- **Continua**: existe una función no negativa $f(x)$ (densidad) tal que para cualquier conjunto $C$ de reales, $P(X \in C) = \int_C f(x)\,dx$. El conjunto de valores posibles es un intervalo.

### 6.5 Esperanza

$$E[X] = \sum_i x_i\,P(X = x_i) \quad \text{(discreta)} \qquad\qquad E[X] = \int_{-\infty}^{\infty} x\,f(x)\,dx \quad \text{(continua)}$$

**Propiedad 1** — $E[aX + b] = a\,E[X] + b$ (se pide demostrar en el parcial 2022 P7 y globalizador 2023 P1):

$$E[aX+b] = \sum_x (ax + b)\,p(x) = a\sum_x x\,p(x) + b\sum_x p(x) = a\,E[X] + b\cdot 1 = a\,E[X] + b$$

> El truco de la demostración es que $\sum_x p(x) = 1$.

**Propiedad 2** — linealidad: $E[X_1 + X_2] = E[X_1] + E[X_2]$, generalizable a

$$E\left[\sum_{i=1}^n X_i\right] = \sum_{i=1}^n E[X_i]$$

> Esta propiedad vale **aunque las variables no sean independientes**.

### 6.6 Varianza

Si $X$ tiene media $\mu$:

$$\mathrm{Var}(X) = E[(X - \mu)^2]$$

**Forma alternativa** (la que se usa siempre para calcular):

$$\mathrm{Var}(X) = E[(X-\mu)^2] = E[X^2 - 2\mu X + \mu^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - \mu^2 = \boxed{E[X^2] - (E[X])^2}$$

**Propiedad** — $\mathrm{Var}(aX + b) = a^2\,\mathrm{Var}(X)$ (se pide demostrar en el parcial 2024 P6):

$$\begin{aligned}
\mathrm{Var}(aX+b) &= E[(aX+b)^2] - (E[aX+b])^2 \\
&= E[a^2X^2 + 2abX + b^2] - (a\,E[X] + b)^2 \\
&= a^2E[X^2] + 2ab\,E[X] + b^2 - \left(a^2(E[X])^2 + 2ab\,E[X] + b^2\right) \\
&= a^2E[X^2] - a^2(E[X])^2 \\
&= a^2\left(E[X^2] - (E[X])^2\right) = a^2\,\mathrm{Var}(X)
\end{aligned}$$

> **Lectura**: la constante aditiva $b$ **no afecta la varianza** (desplaza la distribución sin cambiar su dispersión); la constante multiplicativa entra **al cuadrado**.

**Varianza de una suma de independientes**: si los $X_i$ son independientes, $\mathrm{Var}\left(\sum X_i\right) = \sum \mathrm{Var}(X_i)$.

### 6.7 Chebyshev y las leyes de los grandes números

#### Desigualdad de Markov

Si $X$ solo toma valores no negativos, para cualquier $a > 0$:

$$P(X \ge a) \le \frac{E[X]}{a}$$

*Demostración*: se define $Y = a$ si $X \ge a$, y $Y = 0$ si $X < a$. Entonces $E[Y] = a\,P(X \ge a) + 0\cdot P(X<a) = a\,P(X\ge a)$. Como $X \ge 0$, se tiene $X \ge Y$, luego $E[X] \ge E[Y] = a\,P(X \ge a)$, y despejando queda el resultado.

#### Desigualdad de Chebyshev

Si $X$ tiene media $\mu$ y varianza $\sigma^2$, para cualquier $k > 0$:

$$P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$$

*Demostración*: se aplica Markov a la variable $(X-\mu)^2/\sigma^2$, cuya esperanza es
$E\left[\frac{(X-\mu)^2}{\sigma^2}\right] = \frac{1}{\sigma^2}E[(X-\mu)^2] = \frac{1}{\sigma^2}\mathrm{Var}(X) = 1$, con $a = k^2$.

> **Lectura**: acota la probabilidad de alejarse de la media más de $k$ desvíos, **sin conocer la distribución**. Con $k=2$: a lo sumo el 25% de la masa está a más de 2 desvíos.

#### Ley Débil de los Grandes Números

Sea $X_1, X_2, \dots$ una sucesión IID con media $\mu$. Para cada $\epsilon > 0$:

$$P\left(\left|\frac{X_1 + \dots + X_n}{n} - \mu\right| > \epsilon\right) \to 0 \quad \text{cuando } n \to \infty$$

*Idea de la demostración*: se define $\bar{X}_n = \frac{X_1+\dots+X_n}{n}$. Entonces
$E[\bar{X}_n] = \frac{1}{n}(n\mu) = \mu$ y $\mathrm{Var}(\bar{X}_n) = \frac{1}{n^2}(n\sigma^2) = \frac{\sigma^2}{n}$, o sea desvío $= \sigma/\sqrt{n}$ (**el desvío muestral**). Aplicando Chebyshev con $\epsilon = k\sigma/\sqrt{n}$ queda $P(|\bar{X}_n - \mu| \ge \epsilon) \le \frac{\sigma^2}{\epsilon^2 n}$, que tiende a 0 cuando $n \to \infty$.

> **Esto es la base estadística de toda la simulación**: promediar muchas réplicas hace que el promedio muestral se acerque a la media verdadera, y el **desvío del promedio cae con $\sqrt{n}$**. Por eso duplicar la precisión exige cuadruplicar las réplicas.

#### Ley Fuerte de los Grandes Números

A largo plazo, el promedio de una sucesión IID **converge** a su media:

$$\lim_{n\to\infty} \frac{X_1 + \dots + X_n}{n} = \mu$$

### 6.8 Variables aleatorias discretas

| Distribución | Cuándo | Función de masa | $E[X]$ | $\mathrm{Var}(X)$ |
|---|---|---|---|---|
| **Bernoulli** $Be(p)$ | Un ensayo con éxito/fracaso | $P(X=1)=p$, $P(X=0)=1-p$ | $p$ | $p(1-p)$ |
| **Binomial** $Bi(n,p)$ | Nº de **éxitos** en $n$ ensayos independientes con probabilidad $p$ | $P(X=i)=\binom{n}{i}p^i(1-p)^{n-i}$ | $np$ | $np(1-p)$ |
| **Poisson** $\mathcal{P}(\lambda)$ | Nº de eventos en un intervalo; aproxima a la binomial con $n$ grande y $p$ chica | $P(X=i)=e^{-\lambda}\dfrac{\lambda^i}{i!}$ | $\lambda$ | $\lambda$ |
| **Geométrica** $G(p)$ | Nº del **primer** ensayo que resulta éxito | $P(X=n)=p(1-p)^{n-1}$ | $1/p$ | $(1-p)/p^2$ |
| **Binomial negativa** (Pascal) | Nº de ensayos necesarios para obtener $r$ éxitos | $P(X=n)=\binom{n-1}{r-1}p^r(1-p)^{n-r}$, $n \ge r$ | $r/p$ | $r(1-p)/p^2$ |
| **Hipergeométrica** | Muestra de tamaño $n$ **sin reemplazo** de una urna con $N$ claras y $M$ oscuras; $X$ = claras elegidas | $P(X=i)=\dfrac{\binom{N}{i}\binom{M}{n-i}}{\binom{N+M}{n}}$ | $np$ con $p=\frac{N}{N+M}$ | $np(1-p)\frac{N+M-n}{N+M-1}$ |

**Relaciones que se toman:**

- Una **Bernoulli** es una binomial con $n = 1$: $Be(p) = Bi(1,p)$.
- Una **binomial** es la suma de $n$ Bernoulli IID: $X = \sum_{i=1}^n X_i$, de donde salen $E[X] = np$ y $\mathrm{Var}(X) = np(1-p)$ por linealidad y por independencia.
- **Binomial → Poisson**: si $n$ es grande, $p$ es chica y $\lambda = np$, entonces $Bi(n,p) \approx \mathcal{P}(\lambda)$. La derivación usa tres límites cuando $n \to \infty$:
  $$\frac{n(n-1)\cdots(n-i+1)}{n^i} \approx 1, \qquad \left(1-\frac{\lambda}{n}\right)^n \approx e^{-\lambda}, \qquad \left(1-\frac{\lambda}{n}\right)^i \approx 1$$
  De ahí sale $E[X] = np = \lambda$ y $\mathrm{Var}(X) = np(1-p) \approx \lambda$ para $p$ chica, es decir **$E[X] = \mathrm{Var}(X) = \lambda$**, la propiedad característica de la Poisson.
- **Diferencia binomial vs. hipergeométrica**: la binomial es **con** reemplazo (o población infinita), la hipergeométrica **sin** reemplazo.

> ⚠️ **Cuidado con la geométrica: hay dos convenciones y las dos aparecen en el material.**
>
> | | **Ross** (el resumen, y el parcial 2025) | **Naylor** (el apunte de generación) |
> |---|---|---|
> | Qué cuenta $X$ | El **número del ensayo** en que ocurre el primer éxito ($X \ge 1$) | El número de **fracasos antes** del primer éxito ($X \ge 0$) |
> | Masa | $P(X=n) = p(1-p)^{n-1}$ | $f(x) = p\,q^x$ |
> | $E[X]$ | $1/p$ | $q/p$ |
> | $\mathrm{Var}(X)$ | $(1-p)/p^2$ | $q/p^2$ |
>
> Las dos difieren en 1: $X_{\text{Ross}} = X_{\text{Naylor}} + 1$. El parcial 2025 (pregunta 1.1) usa
> la de **Ross** — la define como "número de ensayos necesarios para obtener el primer éxito" con
> media $1/p$ y varianza $(1-p)/p^2$. Usá esa salvo que el enunciado diga otra cosa.

### 6.9 Variables aleatorias continuas

#### Uniforme en $(a,b)$

$$f(x) = \frac{1}{b-a} \ \text{ para } a<x<b, \quad 0 \text{ fuera} \qquad F(x) = \frac{x-a}{b-a}$$

$$E[X] = \frac{a+b}{2} \qquad \mathrm{Var}(X) = \frac{(b-a)^2}{12}$$

> *Derivación de la varianza*: $E[X^2] = \frac{1}{b-a}\int_a^b x^2 dx = \frac{b^2+ab+a^2}{3}$, y restando $\left(\frac{a+b}{2}\right)^2$ queda $\frac{(b-a)^2}{12}$.
>
> **Inversas útiles**: $a = E[X] - \sqrt{3\,V(X)}$ y $b = 2E[X] - a$.

#### Normal $N(\mu, \sigma^2)$

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\,e^{-(x-\mu)^2/2\sigma^2}, \quad -\infty<x<\infty$$

$$E[X] = \mu \qquad \mathrm{Var}(X) = \sigma^2$$

Curva **de campana, simétrica alrededor de $\mu$**. Si $X \sim N(\mu,\sigma^2)$, entonces $aX+b \sim N(a\mu+b,\ a^2\sigma^2)$.

**Estandarización**: $Z = \dfrac{X-\mu}{\sigma}$ tiene $E[Z]=0$ y $\mathrm{Var}(Z)=1$ (se prueba con las dos propiedades de arriba). Su función de distribución es

$$\phi(x) = P(Z \le x) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{x} e^{-t^2/2}\,dt$$

y entonces $F(x) = P(X \le x) = \phi\!\left(\dfrac{x-\mu}{\sigma}\right)$.

> **La acumulada de la normal no existe en forma explícita** — por eso no se puede aplicar transformada inversa directamente (ver Unidad 7).

#### Exponencial $\mathrm{Exp}(\lambda)$

$$f(x) = \lambda e^{-\lambda x}, \quad 0<x<\infty \qquad F(x) = \int_0^x \lambda e^{-\lambda t}dt = 1 - e^{-\lambda x}$$

$$E[X] = \frac{1}{\lambda} \qquad \mathrm{Var}(X) = \frac{1}{\lambda^2} = (E[X])^2$$

> **Para qué se usa en un modelo de colas** (pregunta textual del parcial 2021-10 P13): en un M/M/1
> **tanto los tiempos entre arribos como los tiempos de servicio siguen una distribución exponencial**.
> El parámetro $\lambda$ es la tasa: $\lambda = 1/E[X]$ arribos por unidad de tiempo.
>
> Relación con Poisson: si los **tiempos entre eventos** son exponenciales con parámetro $\lambda$,
> entonces el **número de eventos** en un intervalo es Poisson con parámetro $\lambda t$. Son las dos
> caras del mismo proceso.

#### Gamma / Erlang

Si un proceso consiste en $k$ eventos sucesivos y el tiempo total es la suma de $k$ exponenciales independientes con el mismo $\alpha$, la suma tiene distribución **gamma** con parámetros $\alpha$ y $k$:

$$f(x) = \frac{\alpha^k x^{k-1} e^{-\alpha x}}{(k-1)!}, \quad \alpha>0,\ k>0,\ x \ge 0$$

$$E[X] = \frac{k}{\alpha} \qquad \mathrm{Var}(X) = \frac{k}{\alpha^2}$$

> **No existe forma explícita para la acumulada.** A medida que $k$ crece, la gamma tiende asintóticamente a la normal. Inversas: $\alpha = E[X]/V(X)$ y $k = (E[X])^2/V(X)$.
>
> En notación de Kendall, la $k$-Erlang se abrevia $E_k$.

#### Teorema Central del Límite

Sea $X_1, X_2, \dots$ una sucesión IID con media finita $\mu$ y varianza finita $\sigma^2$. Entonces:

$$\lim_{n\to\infty} P\left(\frac{X_1 + \dots + X_n - n\mu}{\sigma\sqrt{n}} < x\right) = \phi(x)$$

> **Por qué importa acá**: (a) justifica usar la distribución **t de Student** / normal para construir los
> intervalos de confianza sobre las medias de las réplicas (Unidad 9); (b) da un método directo para
> **generar valores normales** sumando uniformes (Unidad 7).

### 6.10 Proceso de Poisson

> ⚠️ **Esta es la pregunta 8 del parcial en 2022, 2023 y 2024 — tres años seguidos, casi textual.**
> "Enuncie y describa las condiciones que hacen que la ocurrencia de ciertos eventos constituya un
> proceso de Poisson. ¿Qué caracteriza a un proceso de Poisson no homogéneo?"

Sea $N(t)$ el número de eventos que ocurren en el intervalo $[0,t]$. Estos eventos constituyen un **proceso de Poisson con razón $\lambda > 0$** si:

| # | Condición | Nombre |
|---|---|---|
| a | $N(0) = 0$ | **Condición inicial** — comienza en el instante 0 |
| b | El número de eventos en intervalos de tiempo **disjuntos** son independientes | **Incrementos independientes** |
| c | La distribución del número de eventos en un intervalo dado depende **solo de su longitud**, no de su posición en el tiempo | **Incrementos estacionarios** |
| d | $\displaystyle\lim_{h\to 0}\frac{P(N(h)=1)}{h} = \lambda$ | En un intervalo pequeño de longitud $h$, la probabilidad de que ocurra **exactamente un** evento es aproximadamente $\lambda h$ |
| e | $\displaystyle\lim_{h\to 0}\frac{P(N(h)\ge 2)}{h} = 0$ | En un intervalo pequeño, la probabilidad de que ocurran **dos o más** eventos es aproximadamente 0 |

### Proceso de Poisson **no homogéneo**

El homogéneo asume que los eventos ocurren con la misma probabilidad en cualquier intervalo de igual longitud. Eso no siempre es realista (pensá en los arribos a un banco: no es lo mismo las 10 de la mañana que las 3 de la tarde). El **no homogéneo** permite que la tasa varíe en el tiempo: tiene una **función de intensidad $\lambda(t)$**, y cumple:

| # | Condición |
|---|---|
| a | $N(0) = 0$ (igual) |
| b | Incrementos independientes (igual) |
| c | $\displaystyle\lim_{h\to 0} \frac{P\{\text{exactamente 1 evento entre } t \text{ y } t+h\}}{h} = \lambda(t)$ |
| d | $\displaystyle\lim_{h\to 0} \frac{P\{\text{2 o más eventos entre } t \text{ y } t+h\}}{h} = 0$ |

> **La respuesta corta a "¿qué los diferencia?"** (así se toma en 2021-10 P12): el homogéneo cumple la
> **hipótesis de incremento estacionario** — la distribución del número de eventos en un intervalo
> depende solo de su longitud y no de su posición. El no homogéneo **no la cumple**: su tasa
> $\lambda(t)$ varía con el tiempo. Esa es **la única condición que se pierde**.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Ross cap. 2 completo (2.1 a 2.9)
- `fuentes/resumenes/Resumen 5.pdf` — Naylor cap. 4, distribuciones (gamma, hipergeométrica)
- `fuentes/examenes/parciales/2022/2022-09-24.jpg`, `2023/2023-09-16.jpg`, `2024/2024-10-19.jpg`

---

## Unidad 7 — Generación de números y variables aleatorias

> ⚠️ **Este es el bloque que NO está en el resumen que vas a usar, y es el que más se toma.**
> En los parciales 2022 y 2023 son las preguntas **9 y 10**; en 2021-10 son las **2, 3 y 8**; en
> 2021-12 son las **1, 8 y 10**; en el globalizador 2023 son las **3 y 4**; en 2019-Leale es toda la
> parte práctica; y en los finales 2016 y 2019 es el ejercicio de la distribución triangular.

Hay que distinguir dos cosas que se confunden:

1. **Generar números aleatorios** $u_i \sim U(0,1)$ — la materia prima.
2. **Generar variables aleatorias** con una distribución cualquiera **a partir de** esos $u_i$.

### 7.1 Números aleatorios: verdaderos vs. pseudoaleatorios

**Verdaderos**: se basan en una fuente de aleatoriedad física, teóricamente impredecible (cuántica) o prácticamente impredecible (caótica). Ejemplos: random.org (ruido atmosférico), ERNIE (ruido térmico en transistores, lotería de bonos del Reino Unido), la tabla de un millón de números de RAND Corporation (1955, ruleta electrónica).

> **Desventaja**: son costosos, lentos y **no reproducibles**.

**Pseudoaleatorios**: se generan secuencialmente con un algoritmo **determinístico**. Se definen por tres funciones:

- **Función de inicialización**: recibe la **semilla** y pone al generador en su estado inicial.
- **Función de transición**: transforma el estado del generador.
- **Función de salida**: transforma el estado para producir el número.

> Consecuencia: **una sucesión de números pseudoaleatorios está completamente determinada por la semilla**. Eso es una desventaja teórica pero una ventaja práctica enorme: permite **reproducir** una corrida y comparar escenarios bajo las mismas condiciones (ver *números aleatorios comunes*, Unidad 10).

### 7.2 Propiedades de un buen generador

Pregunta frecuente #8. Un buen generador produce sucesiones que son:

1. **Uniformemente distribuidas** en $(0,1)$.
2. **Estadísticamente independientes** (no correlacionadas).
3. **Reproducibles** — necesario para comparar dos o más alternativas bajo la misma situación de eventos generados.
4. **Sin repetición** dentro de una longitud determinada de la sucesión (**período largo**).
5. Generadas **a gran velocidad** (computacionalmente eficientes).
6. Con **mínimo requerimiento de almacenamiento**.

Dicho como en el parcial (2021-10 P3): las constantes $a$ y $m$ deben satisfacer tres criterios:

1. Para cualquier semilla inicial, la sucesión resultante **tiene la "apariencia"** de ser una sucesión de variables aleatorias independientes y uniformes en $(0,1)$.
2. Para cualquier semilla inicial, **el número de variables que se pueden generar antes de que comience la repetición es grande**.
3. Los valores **se pueden calcular de manera eficiente** en una computadora digital.

### 7.3 Método de los cuadrados centrales (middle square)

Von Neumann, 1946. Para 4 dígitos:

1. Se parte de una semilla de 4 dígitos: `seed = 9731`
2. Se la eleva al cuadrado, produciendo un número de 8 dígitos (**completando con ceros a la izquierda** si tiene menos): `9731² = 94692361`
3. Los **4 dígitos del centro** son el siguiente número de la secuencia: `seed = 6923`
4. Se calcula $U_i = Z_i / 10000$ e itera.

**Por qué no sirve**: cae rápidamente en ciclos cortos. Si aparece un cero, **se propaga para siempre**. Ejemplo con semilla 1931: `7287 → 1003 → 60 → 36 → 12 → 1 → 0 → 0 → 0 …`. Y con semilla 9731, después de ~44 iteraciones entra en el ciclo `6100 → 2100 → 4100 → 8100 → 6100 …` de período 4.

> **Conclusión que se pide**: no cumple **uniformidad** en $(0,1)$ (tiende a números cada vez más chicos y no vuelve a valores cercanos a 1) ni **independencia** (todo $U_i$ está determinado por $U_{i-1}$). No es aplicable en simulación.
>
> Nota histórica: Metropolis logró 750.000 números distintos con semillas de 38 bits en binario, pero el método sigue sin considerarse bueno.

### 7.4 Generadores congruenciales lineales (GCL)

> **Este es el que se toma.** Aparece en 2021-10 P3, 2021-12 P1, 2022 P9, 2023 P9, globalizador 2023 P3, final 2021 P1, y como ejercicio práctico en 2019-Leale.

Son métodos **determinísticos**: los procesos aritméticos determinan unívocamente cada término. Aunque no son aleatorios, las sucesiones resultantes **superan las pruebas estadísticas**, lo que permite tratarlas como si lo fueran.

#### GCL mixto ($c > 0$)

$$Z_i = (a \cdot Z_{i-1} + c) \bmod m \qquad\qquad U_i = \frac{Z_i}{m}$$

Donde:
- $a$ = **multiplicador**, entero > 0
- $c$ = **incremento**, entero > 0
- $m$ = **módulo**
- $Z_0$ = **semilla**, a partir de la cual se puede regenerar la secuencia
- Además debe ser $m > 0$, $m > a$, $m > c$, $m > Z_0$

**Forma cerrada** (permite saltar directo al $i$-ésimo):

$$Z_i = \left(a^i Z_0 + \frac{c(a^i - 1)}{a-1}\right) \bmod m$$

#### GCL multiplicativo ($c = 0$)

$$Z_i = (a \cdot Z_{i-1}) \bmod m$$

Es el caso especial con $c = 0$. Debe cumplir $m>0$, $m>a$, $m>Z_0$.

#### GCL aditivo

$$Z_{i+1} = (Z_i + Z_{i-k}) \bmod m$$

Presupone $k$ valores iniciales. Con $k=1$ genera la sucesión de Fibonacci. **Es el único método que produce períodos mayores que $m$.**

#### Período completo

El período $p$ es el mínimo $h > 0$ tal que $Z_h = Z_0$. Como $Z_i \le m$ para todo $i$, **es imposible obtener sucesiones que no se repitan** con métodos congruenciales — el máximo alcanzable es $p = m$, y en ese caso el generador es de **período completo**.

**Teorema (GCL mixto)** — un GCL mixto es de período completo si y solo si:

1. El único entero que divide a **$m$ y a $c$ simultáneamente es 1** (son primos entre sí / primos relativos).
2. Si $q$ es un número **primo** que divide a $m$, entonces $q$ divide a $a - 1$.
3. Si **4 divide a $m$**, entonces 4 divide a $a - 1$.

**Ejemplo trabajado** (ejercicio del parcial 2019-Leale, con $Z_0=7$, $a=5$, $c=3$, $m=16$):

| Criterio | Con $a=5$, $c=3$, $m=16$ | Con $a=6$, $c=4$, $m=16$ |
|---|---|---|
| $m$ y $c$ primos entre sí | ✅ Solo el 1 divide a 16 y a 3 | ❌ 2 y 4 dividen a 16 y a 4 |
| $q$ primo divide a $m$ ⟹ $q$ divide a $a-1$ | ✅ 2 divide a 16 y a 4 ($=5-1$) | ❌ 2 divide a 16 pero no a 5 ($=6-1$) |
| 4 divide a $m$ ⟹ 4 divide a $a-1$ | ✅ 4 divide a 16 y a 4 ($=5-1$) | ❌ 4 divide a 16 pero no a 5 ($=6-1$) |
| **Resultado** | **Período completo** ($p = 16$) | **No es de período completo** |

> Para el **multiplicativo** no se puede aplicar este teorema, pero sí se pueden encontrar valores de $a$, $m$ y $Z_0$ que den $p = m$.

#### Generadores recomendados en la práctica

| Tipo | Fórmula | Autor |
|---|---|---|
| Mixto | $Z_i = (5^{15}Z_{i-1} + c) \bmod 2^{35}$ | Coveyou |
| Mixto | $Z_i = (314{,}159{,}269 \cdot Z_{i-1}) \bmod 2^{31}$ | Kobayashi |
| **Multiplicativo** | $Z_i = (7^5 \cdot Z_{i-1}) \bmod (2^{31}-1)$ | El de `rand` de Matlab antes de 1995 |

> **La respuesta a "condiciones deseables para $a$ y $m$"** que se espera en el parcial: que $m$ sea un
> **número primo grande, de tamaño aproximado al de la palabra del sistema**. Para una palabra de 32
> bits: $m = 2^{31} - 1$ y $a = 7^5 = 16807$.
>
> ⚠️ En el parcial 2021-12-02 resuelto figura "$a = 7^5 = 1608$" — **es un error de tipeo**, el valor
> correcto es **16807**.

#### Generadores famosos: el malo y el estándar actual

Del resumen 2025 de alumnos, que se toma como referencia de lo que entra:

- **RANDU** (IBM, décadas del 60 y 70): un GCL multiplicativo **muy usado y malo**. Si se grafican ternas consecutivas $(U_i, U_{i+1}, U_{i+2})$, los puntos **caen en pocos planos (15)**. Muestra una correlación fuerte que los tests de una dimensión no detectan.
- **Defecto estructural de todo GCL**: en dimensiones altas los puntos quedan sobre **pocos hiperplanos**, el resultado de Marsaglia. Son eficientes cuando $m$ es potencia de 2, porque el módulo se calcula truncando bits.
- **Mersenne Twister** (Matsumoto y Nishimura, **1997**): período $2^{19937}-1$, mejor distribución multidimensional y pasa las baterías de tests. Es el generador por defecto de **Python, R, Ruby, C++, Excel y Matlab**. Hoy es el estándar, y le gana a los GCL en período, en uniformidad en varias dimensiones y en calidad estadística.
- **Tipos de pruebas de aleatoriedad**: hay **dos tipos**, empíricas y teóricas (Law §7.4). Chi-cuadrado, póker, corridas, series y "espera" son **pruebas concretas**, no tipos. Esto se tomó como pregunta.

### 7.5 Tests de aleatoriedad

Pregunta frecuente #2: *"¿Cómo me doy cuenta de que la generación de números aleatorios no me sirve?"*

Se dividen en:

- **Teóricos**: trabajan con la **expresión** del generador para evaluar si los números que produciría serían uniformes e independientes.
- **Empíricos**: trabajan con los **números obtenidos** del generador para verificar esas propiedades.

| Test | Qué chequea | Cómo |
|---|---|---|
| **Chi-cuadrado** (frecuencia) | **Uniformidad** (asume independencia) | Dividir $(0,1)$ en $k$ subintervalos de igual longitud, generar $n$ números, contar cuántos $f_j$ cayeron en cada uno, calcular $\chi^2 = \frac{k}{n}\sum_{j=1}^{k}\left(f_j - \frac{n}{k}\right)^2$ y comparar con $\chi^2_{k-1,\,1-\alpha}$. Si $\chi^2$ **supera** el valor de tabla → se **rechaza** $H_0$ (los números **no** son uniformes). Se pide $n/k \ge 5$ |
| **Series** | Uniformidad, con más precisión | Generalización del chi-cuadrado a $d$ dimensiones: se arman $d$-tuplas no superpuestas y se cuenta en qué celda del hipercubo $[0,1]^d$ cae cada una. $\chi^2$ con $k^d - 1$ grados de libertad. Requiere $n/k^d \ge 5$ |
| **Corridas** (runs) | **Independencia** | Identificar las subsecuencias crecientes contiguas de longitud máxima. Contar $r_i$ = cantidad de corridas de longitud $i$ (con $i=1..5$, y $r_6$ = corridas de longitud $\ge 6$). Calcular $R = \frac{1}{n}\sum_{i=1}^{6}\sum_{j=1}^{6} a_{ij}(r_i - n b_i)(r_j - n b_j)$ con $a_{ij}$ y $b_i$ de tabla, y comparar con $\chi^2_{6,\,1-\alpha}$. Si supera → se rechaza $H_0$ (los números **no** son independientes). Se pide $n \ge 4000$ |
| **Producto rezagado** | Independencia | Con rezago $k$: $C_k = \frac{1}{N-k}\sum_{i=1}^{N-k} r_i r_{i+k}$. Si no hay correlación, los $C_k$ se distribuyen normalmente con media 0,25 y desvío $\sqrt{(13N-19k)}/(12(N-k))$ |
| **Distancia** | Uniformidad de dígitos | Para un dígito $d$, mide la longitud de las distancias entre apariciones de $d$. Para una sucesión verdaderamente aleatoria, $P(k) = (0{,}9)^k(0{,}1)$. Se compara con chi-cuadrado |
| **Máximos** | Uniformidad | $\max(r_1,\dots,r_N)$ tiene una distribución conocida por estadísticas de orden; $R^N$ debe estar uniformemente distribuida en $(0,1)$. Es una prueba de frecuencias sobre eso |
| **Poker** | Uniformidad de combinaciones | Prueba de frecuencia especial para combinaciones de 5 o más dígitos: pares, dos pares, tercias, fulles, etc. contra sus frecuencias esperadas |

> **La respuesta corta de la pregunta frecuente #2**: hay tests para evaluarlos — **Chi-cuadrado**
> (uniformidad) y **prueba de corridas** (independencia).

### 7.6 Generación de variables aleatorias: los tres métodos

Naylor identifica tres métodos para generar valores de variables aleatorias a partir de números uniformes.

#### A. Método de la transformada inversa

> ⚠️ **La pregunta 10 del parcial en 2022 y 2023, palabra por palabra**: "Enuncie y demuestre el
> algoritmo de la transformada inversa para la generación de variables aleatorias continuas. Luego elija
> una variable aleatoria continua, y aplique dicho algoritmo para generarla."

**Enunciado (proposición)**: Sea $U$ una variable aleatoria uniforme en $(0,1)$. Para cualquier función de distribución continua e invertible $F$, la variable aleatoria $X$ definida como

$$X = F^{-1}(U)$$

tiene distribución $F$. ($F^{-1}$ se define como el valor de $x$ tal que $F(x) = u$.)

**Demostración**: Sea $F_X$ la función de distribución de $X = F^{-1}(U)$. Entonces

$$\begin{aligned}
F_X(x) &= P\left(F^{-1}(U) \le x\right) \\
&= P\left(F(F^{-1}(U)) \le F(x)\right) &&\text{(aplicando } F \text{, que es creciente)}\\
&= P\left(U \le F(x)\right) &&\text{pues } F(F^{-1}(U)) = U \\
&= F(x) &&\text{pues } U \text{ es uniforme en } (0,1)
\end{aligned}$$

> El último paso es la clave: si $U \sim U(0,1)$, entonces $P(U \le a) = a$ para $a \in (0,1)$.

**Algoritmo**: para generar $X$ a partir de la distribución continua $F$ → generar un número aleatorio $U$ y hacer $X = F^{-1}(U)$.

**Aplicación 1 — uniforme en $(a,b)$**:
$$F(x) = \frac{x-a}{b-a} = r \implies \boxed{x = a + (b-a)\,r}$$

**Aplicación 2 — exponencial**:
$$F(x) = 1 - e^{-\lambda x} = r \implies e^{-\lambda x} = 1-r \implies x = -\frac{1}{\lambda}\ln(1-r)$$

Y como $r$ y $1-r$ tienen la misma distribución $U(0,1)$ (intercambiabilidad de $F(x)$ y $1-F(x)$), se usa la forma simplificada:

$$\boxed{x = -\frac{1}{\lambda}\ln r = -E[X]\ln r}$$

> Los valores de $x$ resultan siempre no negativos, como corresponde a la exponencial.

**Aplicación 3 — geométrica** (discreta, pero se hace igual): con $1 - F(x) = q^{x+1}$ y notando que el rango de $(1-F(x))/q$ es unitario, resulta $r = q^x$, de donde

$$x = \frac{\log r}{\log q}, \quad \text{redondeando siempre al entero menor}$$

#### A'. Transformada inversa **discreta**

> Pregunta textual de 2021-10 P8, 2021-12 P8, globalizador 2023 P4 y final 2021 P4.

Para una variable discreta se genera $U$ y se determina el valor de $X$ **hallando el intervalo $(F(x_{j-1}), F(x_j))$ en el que cae $U$** — equivalentemente, hallando la inversa de $F$ en $U$.

**Ejemplo trabajado** (el que se toma literal): $P(X=1)=1/6$, $P(X=2)=1/3$, $P(X=3)=1/3$, $P(X=4)=1/6$.

Se acumula: $F(1)=1/6$, $F(2)=1/6+1/3=1/2$, $F(3)=1/2+1/3=5/6$, $F(4)=1$.

```
Generar U ~ U(0,1)
Si U < 1/6   → X = 1 y terminar
Si U < 1/2   → X = 2 y terminar
Si U < 5/6   → X = 3 y terminar
En caso contrario → X = 4
```

#### B. Método de rechazo (aceptación-rechazo)

Se usa cuando $f(x)$ es **acotada** y $x$ tiene **rango finito** $a \le x \le b$ (típicamente porque no se puede invertir $F$).

**Etapas**:

1. **Normalizar el rango de $f$**: encontrar $c$ tal que $c \cdot f(x) \le 1$ para $a \le x \le b$.
2. **Definir $x$ como función lineal de $r$**: $x = a + (b-a)\,r$.
3. **Generar parejas** de números aleatorios $(r_1, r_2)$.
4. **Aceptar o rechazar**: si la pareja satisface
   $$r_2 \le c \cdot f\left[a + (b-a)\,r_1\right]$$
   se **acepta** y se usa $x = a + (b-a)\,r_1$ como el valor generado. Si no, se descarta la pareja y se generan dos números nuevos.

> **Intuición geométrica**: se tiran puntos al azar dentro del rectángulo $[a,b]\times[0,1/c]$ y se
> aceptan los que caen **debajo de la curva** $f(x)$. La proporción de aceptados en cada franja
> vertical es proporcional a $f(x)$, que es exactamente lo que se busca.

#### C. Método de composición

Se expresa $f(x)$ como una **mezcla probabilística** de funciones de densidad más simples $g_n(x)$:

$$f(x) = \sum_n g_n(x)\,p_n$$

Se elige primero cuál $g_n$ usar (con probabilidad $p_n$) y después se genera de esa $g_n$. La guía para elegir las $g_n$ es la bondad del ajuste y minimizar $\sum T_n p_n$, donde $T_n$ es el tiempo esperado de cómputo para generar de $g_n$.

### 7.7 Generación por distribución (tabla de recetas)

| Distribución | Método | Fórmula / procedimiento |
|---|---|---|
| **Uniforme** $(a,b)$ | Transformada inversa | $x = a + (b-a)r$ |
| **Exponencial** | Transformada inversa | $x = -\frac{1}{\alpha}\ln r = -E[X]\ln r$ |
| **Gamma / Erlang** $(\alpha, k)$ | Reproducir el proceso: sumar $k$ exponenciales | $x = \sum_{i=1}^{k} x_i = -\frac{1}{\alpha}\sum_{i=1}^{k}\ln r_i = -\frac{1}{\alpha}\ln\left(\prod_{i=1}^{k} r_i\right)$ |
| **Normal** $(\mu,\sigma)$ | **TCL** (no hay inversa explícita) | Sumar $K$ uniformes y estandarizar: $x = \sigma\sqrt{\frac{12}{K}}\left(\sum_{i=1}^{K} r_i - \frac{K}{2}\right) + \mu$ |
| **Geométrica** | Transformada inversa | $x = \dfrac{\log r}{\log q}$, redondeado al entero menor |
| **Binomial** $(n,p)$ | Rechazo / ensayos de Bernoulli | Fijar $x_0 = 0$. Para cada $r_i$ ($1\le i\le n$): $x_i = x_{i-1}+1$ si $r_i \le p$, si no $x_i = x_{i-1}$. El resultado es $x_n$ |
| **Hipergeométrica** | Bernoulli con $N$ y $p$ variables | Igual que la binomial pero actualizando en cada extracción: $N_i = N_{i-1}-1$ y $p_i = \dfrac{N_{i-1}p_{i-1} - S}{N_{i-1}-1}$, donde $S=1$ si el elemento $i-1$ era de la clase I y 0 si no |
| **Poisson** $(\lambda)$ | Acumular exponenciales | Determinar $x$ con $\displaystyle\sum_{i=0}^{x} t_i \le \lambda < \sum_{i=0}^{x+1} t_i$, con $t_i = -\ln r_i$. Equivalente: $\displaystyle\prod_{i=0}^{x} r_i \ge e^{-\lambda} > \prod_{i=0}^{x+1} r_i$ |

**Por qué la normal se genera con el TCL**: la acumulada de la normal **no existe en forma explícita**, así que no se puede invertir. Se usa la interpretación del TCL: si $r_1,\dots,r_K$ son uniformes en $(0,1)$, cada una tiene $\theta = E[r_i] = \frac{0+1}{2} = \frac{1}{2}$ y $\sigma = \frac{b-a}{\sqrt{12}} = \frac{1}{\sqrt{12}}$. Entonces

$$z = \frac{\sum_{i=1}^{K} r_i - K/2}{\sqrt{K/12}}$$

es aproximadamente normal estándar, y despejando $x$ de $z = (x-\mu_x)/\sigma_x$ queda la fórmula de la tabla.

**Alternativa exacta — el "procedimiento directo" (Box-Muller)**: Naylor da un segundo método que, a
diferencia del anterior, **no es una aproximación**. Con dos uniformes independientes $r_1$ y $r_2$ en
$(0,1)$ se obtienen **dos** valores normales estándar de una sola vez:

$$x_1 = \sqrt{-2\ln r_1}\ \cos(2\pi r_2) \qquad\qquad x_2 = \sqrt{-2\ln r_1}\ \operatorname{sen}(2\pi r_2)$$

> Su velocidad es comparable a la del método del límite central, y **da resultados exactos**. Si te
> piden generar normales y querés lucirte, mencioná los dos: el del TCL (aproximado, simple) y este
> (exacto).

**Distribuciones derivadas de la normal** (por si aparecen en el análisis de salidas):

| Distribución | Definición | $E[X]$ | $\mathrm{Var}(X)$ |
|---|---|---|---|
| **Ji cuadrada** $\chi^2_m$ | $\sum_{i=1}^{m} z_i^2$ con $z_i$ normales estándar; es una gamma con $k=m/2$ y $\alpha=1/2$ | $m$ | $2m$ |
| **t de Student** | $t = \dfrac{z}{\sqrt{\chi^2_m/m}}$ | 0 | $\dfrac{m}{m-2}$ |
| **F** | $F_{m,n} = \dfrac{\chi^2_m/m}{\chi^2_n/n}$ | $\dfrac{n}{n-2}$, $n>2$ | $\dfrac{2n^2(m+n-2)}{m(n-2)^2(n-4)}$, $n>4$ |

> La **t** es la que se usa para los intervalos de confianza de la Unidad 9, y la **Ji cuadrada** es la
> de los tests de aleatoriedad de la §7.5. Para $m > 30$ ambas se aproximan bien con la normal.

### Ejercicio resuelto tipo — generador para una distribución triangular

> Este ejercicio salió en el final 2016-07-05 (P1) y en el final 2019-07-02 (P4). Es el caso testigo
> de "te dan una densidad rara y tenés que armar el generador".

**Consigna (final 2019)**: $f(t) = 0$ si $t<0$ o $t>1$; $f(t) = f_0(1-t)$ si $0\le t\le 1$.
a) Encontrar $f_0$. b) Armar un generador de números aleatorios con esa función.

**a) Encontrar $f_0$** — toda densidad debe integrar 1:

$$\int_0^1 f_0(1-t)\,dt = f_0\left[t - \frac{t^2}{2}\right]_0^1 = f_0\left(1 - \frac{1}{2}\right) = \frac{f_0}{2} = 1 \implies \boxed{f_0 = 2}$$

Queda $f(t) = 2(1-t)$ en $[0,1]$, que es exactamente la densidad del final 2016.

**b) Generador por transformada inversa** — primero la acumulada:

$$F(x) = \int_0^x 2(1-t)\,dt = 2\left[t - \frac{t^2}{2}\right]_0^x = 2x - x^2$$

Se iguala a $r$ y se despeja:

$$2x - x^2 = r \implies x^2 - 2x + r = 0 \implies x = \frac{2 \pm \sqrt{4-4r}}{2} = 1 \pm \sqrt{1-r}$$

Como $x$ debe estar en $[0,1]$, se descarta la raíz con $+$:

$$\boxed{x = 1 - \sqrt{1-r}}$$

Y como $r$ y $1-r$ son ambas $U(0,1)$, se puede simplificar a $x = 1 - \sqrt{r}$.

**Verificación de coherencia**: $f(t)=2(1-t)$ es decreciente, así que debería producir más valores
cerca de 0 que de 1. Con $r = 0{,}5$ da $x = 1-\sqrt{0{,}5} = 0{,}293$: **la mediana de la distribución
es 0,293**, bastante por debajo del punto medio del intervalo (0,5). Justo lo que se espera de una
densidad decreciente. Otro chequeo: $r \to 0$ da $x \to 0$ y $r \to 1$ da $x \to 1$, o sea que el
generador cubre todo el soporte.

> **Método alternativo** si la inversa no sale: usar el **método de rechazo**. Acá $f$ es acotada
> ($\max f = f(0) = 2$) y de rango finito $[0,1]$, así que con $c = 1/2$ queda $c\,f(x) \le 1$ y se
> aplica el procedimiento de la sección 7.6.B.

### Ejercicio resuelto tipo — pseudocódigo del generador uniforme

> Consigna del parcial 2019-Leale, ejercicio 1: dados 10 números uniformes y $f(x) = \frac{1}{b-a}$ en
> $[a,b]$, obtener (a) la acumulada, (b) la inversa, (c) un pseudocódigo con sus parámetros de entrada,
> (d) generar 10 valores.

a) **Acumulada**: $F(x) = \dfrac{x-a}{b-a}$ para $a \le x \le b$.

b) **Inversa**: de $r = \frac{x-a}{b-a}$ sale $x = a + (b-a)\,r$.

c) **Pseudocódigo**:

```
FUNCIÓN generar_uniforme(a, b, n)
    // Parámetros de entrada:
    //   a : límite inferior del intervalo
    //   b : límite superior del intervalo
    //   n : cantidad de valores a generar
    Para i = 1 hasta n
        r  = generar_aleatorio_U01()      // número uniforme en (0,1)
        x[i] = a + (b - a) * r            // transformada inversa
    Fin Para
    Retornar x
Fin FUNCIÓN
```

d) Con los números de la tabla `0.485, 0.406, 0.383, 0.457, 0.712, 0.171, 0.393, 0.678, 0.976, 0.218`
se aplica $x_i = a + (b-a)\,r_i$ con los $a$ y $b$ que dé la consigna.

### Fuentes

- `fuentes/apuntes-catedra/Tecnicas de Simulación en Computadoras - Naylor Cap. 4.pdf` — **apunte oficial de cátedra**
- `fuentes/apuntes-catedra/Números pseudoaleatorios.pdf` — **apunte oficial de cátedra** (middle square, GCL, en R)
- `fuentes/apuntes-extra/Números aleatorios.pdf` (Lascano, UTN Rosario) — GCL, período completo, tests
- `fuentes/resumenes/Resumen 5.pdf` — Naylor caps. 3 y 4 resumidos
- `fuentes/resumenes/Resumen Simulación 2025 (con preguntas de parcial).docx` — 7.1 números pseudoaleatorios (RANDU, Mersenne Twister, tipos de prueba) y Naylor cap. 4 en resumen
- `fuentes/examenes/` — prácticamente todos

---
## Unidad 8 — Modelos analíticos de colas

> Weitz cap. 13. Ojo con la distinción de toda la materia: acá se resuelve la cola **analíticamente**
> (fórmulas cerradas de estado estacionario), mientras que en la Unidad 3 se la **simulaba**. La
> pregunta "¿qué relación tiene el modelo M/M/1 con el modelo analítico?" es clásica del final oral.

### 8.1 Componentes de un sistema de colas

Un sistema de colas se caracteriza por **tres componentes**:

**a) Proceso de llegada** — cómo llegan los clientes.
- Si los tiempos entre arribos $A_1, A_2,\dots$ son IID, el tiempo promedio entre llegadas es $E(A)$ y la **tasa de llegada** es
  $$\lambda = \frac{1}{E(A)}$$
- **Determinístico**: los clientes llegan en intervalos fijos y conocidos.
- **Probabilístico**: los tiempos entre llegadas son inciertos, modelados con una distribución. Usualmente **exponencial**.

**b) Mecanismo de servicio** — se define especificando: el **número de servidores** $s$; si hay **una cola por servidor o una única cola** para todos; y la **distribución** de los tiempos de servicio.
- Si los $S_i$ son IID, el tiempo promedio de servicio es $E(S)$ y la **tasa de servicio de un servidor** es
  $$\omega \text{ (o } \mu) = \frac{1}{E(S)}$$
- Servidores **idénticos** (todos a la misma velocidad — lo usual en los modelos básicos) o **no idénticos**.

**c) Disciplina de la cola** — qué cliente se atiende cuando un servidor queda libre.
- **FIFO / PEPS**: primero en entrar, primero en salir.
- **LIFO**: último en entrar, primero en salir.
- **Prioridad**: según importancia o requerimientos de servicio.

**Otras características que se preguntan:**
- **Población de clientes**: **infinita** (el número de clientes potenciales es muy grande frente a la capacidad del sistema — un supermercado) o **finita** (4 máquinas en un taller; el análisis es más complejo, y la **tasa de llegada varía con el tiempo**).
- **Cantidad de colas**: una única cola o varias.
- **Número de espacios en cola**: limitado (finito) o ilimitado (infinito).
- **Prioridad / interrupción**: si un servidor puede detener la atención de un cliente para atender a otro que acaba de llegar.

### 8.2 Las dos fases de todo sistema de colas

| Fase | Qué es |
|---|---|
| **Fase transitoria** | Período inicial en el que **se conservan los efectos de las condiciones iniciales** |
| **Estado estable** (estacionario) | Condición del sistema después de que se han eliminado las condiciones iniciales |

> ⚠️ **Todos los modelos analíticos son válidos solamente en estado estable.** Este es el puente con la
> Unidad 9: si querés comparar la simulación con la fórmula analítica, tenés que dejar pasar el
> **período de calentamiento** (warm-up) primero.

### 8.3 Notación de Kendall

> Pregunta directa en los parciales 2022 (P6) y 2024 (P5).

$$A/S/c/K/L$$

| Posición | Qué describe | Símbolos |
|---|---|---|
| **A** | Distribución de los **tiempos entre llegadas** | **D** determinístico · **M** exponencial (markoviano) · **G** o **GI** general · **$E_k$** $k$-Erlang |
| **S** | Distribución de los **tiempos de servicio** | mismos símbolos |
| **c** | Número de **estaciones/servidores en paralelo** | entero |
| **K** | Número **máximo de clientes en el sistema** en cualquier momento (capacidad) | entero |
| **L** | Número total de clientes de la **población** | entero |

> **Cuando se omite alguno de los últimos símbolos, se considera infinito.** Por eso "M/M/1" significa
> tiempos entre llegadas exponenciales, servicio exponencial, 1 servidor, capacidad infinita y
> población infinita.
>
> - **M** viene de *markoviano* (o *memoryless*): la exponencial no tiene memoria.
> - **GI** = *general independent* para los arribos; **G** = *general* para el servicio.
> - Un GI/G/s genérico es cualquier sistema con $s$ servidores en paralelo, una cola FIFO, $A_i$ IID, $S_i$ IID e independientes entre sí.

### 8.4 Medidas de rendimiento

| Símbolo | Definición |
|---|---|
| $\lambda$ | Número promedio de **llegadas** por unidad de tiempo (tasa de llegada) |
| $\mu$ | Número promedio de **clientes atendidos** por unidad de tiempo en una estación (tasa de servicio) |
| $1/\mu$ | Tiempo promedio de servicio |
| $D_i$ | Tiempo que el cliente $i$ pasó **en cola** |
| $W_i = D_i + S_i$ | Tiempo de espera **en el sistema** del cliente $i$ |
| $Q(t)$ | Número de clientes **en cola** en el tiempo $t$ |
| $L(t)$ | Número de clientes **en el sistema** en $t$ = $Q(t)$ + clientes en servicio |
| $W_q$ (o $d$) | Tiempo promedio de espera **en cola** en estado estacionario |
| $W$ (o $w$) | Tiempo promedio **en el sistema** en estado estacionario |
| $L_q$ (o $Q$) | Longitud media de la cola (número promedio de clientes **en cola**) |
| $L$ | Número medio de clientes **en el sistema** |
| $P_w$ | Probabilidad de bloqueo — probabilidad de que un cliente que llega **tenga que esperar** |
| $U$ | Utilización del servidor — fracción de tiempo, en promedio, que está ocupado |
| $P_n$ | Probabilidad de que haya $n$ clientes en el sistema (distribución de estado) |
| $P_d$ | Probabilidad de **negación de servicio** — que un cliente que llega no pueda entrar porque la cola está llena |

En el límite:

$$d = \lim_{n\to\infty}\frac{\sum_{i=1}^n D_i}{n} \qquad w = \lim_{n\to\infty}\frac{\sum_{i=1}^n W_i}{n} \qquad Q = \lim_{T\to\infty}\frac{\int_0^T Q(t)dt}{T} \qquad L = \lim_{T\to\infty}\frac{\int_0^T L(t)dt}{T}$$

### 8.5 Ecuaciones de conservación (Little)

> **Las tres relaciones que se toman una y otra vez** (parcial 2021-10 P7, 2023 P4, 2024 P4, globalizador 2023 P8, final 2021 P5). Fijate que las consignas piden la relación **con palabras y con símbolos**.

$$\boxed{L = \lambda\,W} \qquad \boxed{L_q = \lambda\,W_q} \qquad \boxed{W = W_q + \frac{1}{\mu}}$$

**Cómo se enuncian en palabras** (así lo piden en el parcial):

- $L = \lambda W$: *el número promedio de clientes **en el sistema** es igual a la **tasa de llegada** multiplicada por el **tiempo promedio en el sistema**.*
- $L_q = \lambda W_q$: *el número promedio de clientes **en cola** es igual a la **tasa de llegada** multiplicada por el **tiempo promedio de espera en cola**.*
- $W = W_q + 1/\mu$: *el tiempo promedio **en el sistema** es el tiempo promedio de espera **en cola** más el tiempo promedio de **servicio**.* ($\mu$ = tasa de servicio, $1/\mu$ = tiempo promedio de servicio por cliente.)

> Notá cuál piden: en 2023 P4 y globalizador P8 piden la relación **con la tasa de servicio** ($W = W_q + 1/\mu$); en 2024 P4 piden la relación **con la tasa de llegada** y las medidas **de cola** ($L_q = \lambda W_q$); en 2023 P4 con la tasa de llegada y las medidas **del sistema** ($L = \lambda W$). Leé bien cuál te piden.

### 8.6 Factor de utilización / intensidad de tráfico

Para cualquier GI/G/s:

$$\rho = \frac{\lambda}{s\,\omega} \qquad \text{y para un solo servidor} \qquad \rho = \frac{\lambda}{\mu}$$

donde $s\omega$ es la tasa de servicio del sistema cuando **todos** los servidores están ocupados. Mide qué tan intensamente se utilizan los recursos del sistema.

> **Cuanto más cerca de 1 esté $\rho$, más cargado está el sistema** (colas largas, cuello de botella).
> $\rho$ bajo → exceso de capacidad y recursos ociosos.

### 8.7 Modelo M/M/1

> Pregunta directa en 2021-10 P9, 2021-12 P4, final 2020-08.

**Condiciones (las cuatro que hay que enunciar):**

1. **Población de clientes infinita.**
2. Proceso de llegada en el que los clientes se presentan de acuerdo con un **proceso de Poisson** con tasa promedio $\lambda$ clientes por unidad de tiempo (equivalentemente: tiempos entre arribos exponenciales).
3. Proceso de colas con **una sola línea de espera de capacidad infinita**, con disciplina **FIFO (PEPS)**.
4. Proceso de servicio de **un solo servidor** que atiende de acuerdo con una **distribución exponencial** con un promedio de $\mu$ clientes por unidad de tiempo.

**Condición de estado estable**: $\mu > \lambda$, es decir $\rho < 1$.

> **Por qué** (pregunta 2021-12 P9): si $\lambda \ge \mu$, siempre llegarían más clientes de los que se
> puede atender, la cola crecería indefinidamente y el sistema **nunca alcanzaría un estado estable**.
>
> ⚠️ **El resumen que vas a usar dice "Población de clientes finita" para M/M/1 — es un error.** Es
> **infinita**. El error viene del propio libro de Weitz: en la pág. 723 del apunte de cátedra está
> impreso "1. Una población de clientes finita", y **alguien lo corrigió a mano** intercalando un "in"
> para que diga "infinita". La versión correcta figura en todos los parciales resueltos, en el final
> 2020-08 y en el resumen mismo dos líneas más abajo cuando describe el M/M/c.

**Fórmulas de estado estacionario:**

| Medida | Fórmula |
|---|---|
| Intensidad de tráfico / utilización | $\rho = \dfrac{\lambda}{\mu}$ ,  $U = \rho$ |
| Probabilidad de sistema vacío | $P_0 = 1 - \rho$ |
| Probabilidad de que un cliente que llega tenga que esperar | $P_w = 1 - P_0 = \rho$ |
| Probabilidad de $n$ clientes en el sistema | $P_n = \rho^n P_0 = \rho^n(1-\rho)$ |
| Número promedio en la cola | $L_q = \dfrac{\rho^2}{1-\rho}$ |
| Número promedio en el sistema | $L = \dfrac{\rho}{1-\rho} = \lambda W$ |
| Tiempo promedio de espera en cola | $W_q = \dfrac{L_q}{\lambda}$ |
| Tiempo promedio en el sistema | $W = W_q + \dfrac{1}{\mu}$ |

> **Orden de cálculo recomendado**: $\rho \to P_0 \to L_q \to W_q \to W \to L$. Y verificás con $L = \lambda W$.

**Qué se quiere predecir analíticamente** (del final 2020-08 resuelto): (1) el número promedio esperado en cola / la probabilidad de varios números de clientes en cola; (2) el tiempo esperado que pasará un cliente en las instalaciones del servicio; (3) la probabilidad de que las instalaciones estén ociosas (factor de utilización).

#### Ejercicio resuelto tipo — la estación de pesado (ejemplo canónico de Weitz)

> Ejemplo 13.1 del apunte de cátedra. Es **el** ejemplo de M/M/1 de la materia — vale la pena tenerlo
> hecho porque muestra el orden de cálculo y, sobre todo, **cómo se interpreta cada número**.

**Planteo**: la Ohio Turnpike Commission (OTC) tiene una estación de pesado de camiones. Llegan
$\lambda = 60$ camiones por hora y la báscula pesa $\mu = 66$ camiones por hora.

| Paso | Medida | Cálculo | Resultado | Interpretación |
|---|---|---|---|---|
| 0 | Intensidad de tráfico | $\rho = \lambda/\mu = 60/66$ | **0,9091** | Sistema muy cargado (cerca de 1) |
| 1 | $P_0$ | $1 - \rho = 1 - 0{,}9091$ | **0,0909** | El 9% del tiempo un camión que llega **no** espera (báscula vacía) |
| 2 | $L_q$ | $\dfrac{\rho^2}{1-\rho} = \dfrac{0{,}9091^2}{0{,}0909}$ | **9,0909** | En estado estable hay ~9 camiones esperando (sin contar el que se está pesando) |
| 3 | $W_q$ | $L_q/\lambda = 9{,}0909/60$ | **0,1515 h** | ~9 minutos de espera en la fila |
| 4 | $W$ | $W_q + 1/\mu = 0{,}1515 + 1/66$ | **0,1667 h** | ~10 minutos desde que llega hasta que sale |
| 5 | $L$ | $\lambda W = 60 \times 0{,}1667$ | **10** | 10 camiones en total en la estación (en báscula + esperando) |
| 6 | $p_w$ | $1 - P_0 = \rho$ | **0,9091** | El 91% del tiempo un camión que llega tiene que esperar |
| 7 | $P_n$ | $\rho^n P_0$ | $P_0=0{,}0909$; $P_1=0{,}0826$; $P_2=0{,}0751$; $P_3=0{,}0683$ | $P(\text{no más de 3}) = 0{,}3169$ (suma de las cuatro) |
| 8 | $U$ | $\rho$ | **0,9091** | La báscula está en uso el 91% del tiempo; ociosa el 9% |

> **La conexión con denegación de servicio** (§8.9): la rampa de salida tiene capacidad para 15
> camiones. La gerencia quiere saber con qué probabilidad la cola llega hasta la autopista, o sea que
> haya **17 o más camiones en el sistema** (1 en la báscula + 16 o más esperando). Se calcula
> $\sum_{n\ge 17} P_n = 0{,}20$: el **20% del tiempo** los camiones sobrepasan la rampa. Como no es
> aceptable, ahí se plantea el M/M/2 (agregar una segunda báscula).

### 8.8 Modelo M/M/c

> Según la clase pre-examen: **entra el entendimiento general, NO las fórmulas.**

**Condiciones:**

1. **Población de clientes infinita.**
2. Los clientes llegan según un **proceso de Poisson** con tasa promedio $\lambda$.
3. Proceso de colas con **una sola línea** con disciplina **FIFO**.
4. **$c$ servidores idénticos**, cada uno atendiendo con distribución exponencial con promedio $\mu$ clientes por unidad de tiempo.

**Condición de estado estable**: $c\,\mu > \lambda$, es decir $\dfrac{\lambda}{c\,\mu} < 1$.

> **La diferencia con M/M/1 que hay que entender**: en M/M/1 la capacidad de servicio del sistema es
> $\mu$; en M/M/c es $c\mu$ cuando todos los servidores están ocupados. Por eso la condición de estado
> estable pasa de $\lambda < \mu$ a $\lambda < c\mu$. Con una **sola cola** que alimenta a los $c$
> servidores, el sistema rinde mejor que $c$ colas M/M/1 independientes con $\lambda/c$ cada una —
> porque ningún servidor queda ocioso mientras haya alguien esperando.
>
> ⚠️ **Ojo con $\rho$ en M/M/c**: en el apunte de Weitz, $\rho = \lambda/\mu$ **sin dividir por $c$**
> (por eso en el ejemplo de OTC con $c=2$ da $\rho = 1{,}75 > 1$ y el sistema igual es estable). La
> condición se escribe entonces $\rho < c$. En el resumen y en Law, en cambio, $\rho = \lambda/(c\mu)$
> y la condición es $\rho < 1$. **Son la misma cosa escrita distinto** — fijate qué convención usa el
> enunciado antes de reemplazar en las fórmulas.

**Fórmulas** (tabla 13.2 de Weitz). Según la clase pre-examen **no hay que saberlas de memoria**, pero conviene reconocerlas:

| Medida | Fórmula |
|---|---|
| $P_0$ | $\dfrac{1}{\left(\sum_{n=0}^{c-1}\dfrac{\rho^n}{n!}\right) + \dfrac{\rho^c}{c!}\cdot\dfrac{c}{c-\rho}}$ |
| $L_q$ | $\dfrac{\rho^{c+1}}{(c-1)!\,(c-\rho)^2}\,P_0$ |
| $p_w$ | $\dfrac{\rho^c}{c!}\cdot\dfrac{c}{c-\rho}\cdot P_0$ |
| $P_n$ | $\dfrac{\rho^n}{n!}P_0$ si $n \le c$ ; $\dfrac{\rho^n}{c!\,c^{\,n-c}}P_0$ si $n > c$ |
| $U$ | $1 - \left[P_0 + \frac{c-1}{c}P_1 + \frac{c-2}{c}P_2 + \dots + \frac{1}{c}P_{c-1}\right]$ |

$W_q$, $W$ y $L$ salen igual que en M/M/1, con las relaciones de Little: $W_q = L_q/\lambda$, $W = W_q + 1/\mu$, $L = \lambda W$.

### 8.9 Denegación de servicio (cola finita)

> Pregunta textual en 2021-10 P15 y final 2021 P9. **No está en el resumen.**

**Consigna**: dada una cola finita de tamaño $n$ en un sistema de una cola y un servidor, ¿cómo se calcula la probabilidad de que un cliente no pueda entrar a la cola?

Para un sistema con **cola de tamaño finito $n-1$** y **un servidor**, la capacidad máxima del sistema es $n$, contando al cliente en servicio. Por lo tanto, la probabilidad de denegación de servicio $P_d$ es la suma de las probabilidades de que haya **más de $n$** clientes en el sistema:

$$P_d = P_{n+1} + P_{n+2} + P_{n+3} + \cdots$$

O, equivalentemente y más práctico:

$$\boxed{P_d = 1 - \left(P_0 + P_1 + P_2 + \cdots + P_n\right)}$$

Con $P_i = \rho^i P_0$ del M/M/1, queda una suma geométrica finita.

### 8.9-bis M/G/c y otros modelos que se resuelven con software (Weitz 13.6)

- **13.6.1 Población finita** (M/M/c/K, con K como tamaño de la población): la tasa de llegadas baja a medida que hay más clientes adentro.
- **13.6.2 Capacidad de espera limitada** (M/M/c/K, con K como capacidad): los que llegan con el sistema lleno se pierden, y aparece la probabilidad de negación de servicio.
- **13.6.3 M/G/c**: el servicio tiene una distribución **general**, no exponencial.
  - Además de $\lambda$, hay que estimar la **media** y el **desvío estándar** del tiempo de servicio. Un desvío de 0 corresponde a un servicio **determinístico**, como una línea con ciclo fijo.
  - En el libro se resuelve con el software STORM. Ejemplo: la oficina de registro de vehículos de Texas, con $\lambda = 46$/h, servicio de 5 ± 2 min y $\mu = 12$/h por servidor.
    - Con 4 ventanillas, $W_q \approx 0{,}26$ h (16 min).
    - Con 5 ventanillas, $W_q \approx 0{,}02$ h.
    - Como el objetivo era menos de 10 min, se eligen 5.
  - **No se piden fórmulas.**

### 8.10 Análisis económico de los sistemas de colas

> Pregunta en 2023 P5 ("desarrolle brevemente algún aspecto"). La clase pre-examen lo marca dos veces
> como tema que entra.

La idea es que hay un **trade-off**: más servidores cuestan plata, pero menos servidores hacen esperar
a los clientes, y esa espera también cuesta plata. El óptimo es el $c$ que minimiza el costo total.

**Datos que se necesitan:**

- $c_s$ = costo por servidor por unidad de tiempo
- $c_w$ = costo por unidad de tiempo por cliente esperando en el sistema
- $L$ = número promedio de clientes en el sistema
- $c$ = número de servidores

**Costo total en un M/M/c:**

$$\text{Costo total} = \underbrace{c_s \cdot c}_{\text{costo de servidores}} + \underbrace{c_w \cdot L}_{\text{costo de espera}}$$

**Costo total en un M/M/c/K** (con capacidad de espera limitada) — se agrega un tercer término, porque los clientes que no pueden entrar se pierden:

$$\text{Costo total} = \underbrace{c_s \cdot c}_{\text{servidores}} + \underbrace{c_w \cdot L}_{\text{espera}} + \underbrace{c_d \cdot \lambda \cdot P_d}_{\text{negación de servicio}}$$

donde $c_d$ es el costo por negación (asociado a la **pérdida de un cliente**), $\lambda$ el número de llegadas y $P_d$ la probabilidad de negación.

> **Cómo se usa**: se calcula el costo total para $c = 1, 2, 3, \dots$ y se elige el $c$ que lo minimiza.
> A medida que $c$ crece, el primer término crece linealmente y el segundo (y el tercero) decrecen —
> la curva de costo total tiene forma de U.

#### Ejercicio resuelto tipo — American Weavers (ejemplo 13.2 de Weitz)

**Planteo**: una planta textil tiene muchas máquinas tejedoras que se atascan. Las repara **uno de
siete** operarios, con disciplina FIFO. La gerente observa que hay entre 10 y 12 máquinas paradas en
cualquier momento y quiere saber **cuántos reparadores más contratar**.

**Modelado**: los "clientes" son las máquinas que se atascan. Como hay muchas, la población se supone
**infinita**. Siete servidores independientes e idénticos, una sola fila → **M/M/7** con
$\lambda = 25$ atascos/hora y $\mu = 4$ máquinas/hora por reparador (15 min de reparación promedio).

**Resultados con distinto tamaño de personal** (tabla 13.3):

| | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|
| Utilización (%) | 89,29 | 78,13 | 69,44 | 62,50 | 56,82 |
| $L_q$ (esperando) | 5,847 | 1,494 | 0,536 | 0,209 | 0,083 |
| $L$ (en el sistema) | **12,097** | 7,744 | 6,786 | 6,459 | 6,333 |
| $p_w$ | 0,702 | 0,418 | 0,236 | 0,126 | 0,063 |
| $W_q$ (horas) | 0,234 | 0,060 | 0,022 | 0,008 | 0,003 |
| $W$ (horas) | **0,484** | 0,310 | 0,272 | 0,258 | 0,253 |

> La estimación de la gerente ("10 a 12 máquinas paradas") era buena: el modelo da $L = 12{,}10$. Y
> cada máquina está parada $W = 0{,}484$ h ≈ 29 minutos.

**Análisis de costos**: se identifican dos componentes por hora —

$$\text{Costo total} = \underbrace{c_s \cdot c}_{\substack{\text{costo por hora de cada}\\ \text{reparador} \times \text{nº de reparadores}}} + \underbrace{c_w \cdot L}_{\substack{\text{costo por hora de cada máquina}\\ \text{parada} \times \text{nº promedio de máquinas paradas}}}$$

Se evalúa para $c = 7, 8, 9, 10, 11$ y se elige el mínimo. En el ejemplo del libro el óptimo son
**9 reparadores**, con un costo total de **$1.128,63 por hora**.

> **El razonamiento a reproducir en el parcial**: pasar de 7 a 8 reparadores baja $L$ de 12,10 a 7,74
> — una mejora enorme. De 9 a 10 baja de 6,79 a 6,46 — casi nada, y encima cuesta un sueldo más. La
> curva de costo total tiene forma de U y el mínimo está donde el ahorro marginal por espera se iguala
> al costo marginal del servidor.

### Fuentes

- `fuentes/Resumen Simulación.pdf` — Apéndice 1B de Law (componentes, notación, medidas, Little) y Weitz cap. 13 (13.1, 13.2, 13.5)
- `fuentes/apuntes-catedra/Apunte Weitz con hojas rotadas y acotado.pdf` — cap. 13 completo
- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — sección 6
- `fuentes/examenes/parciales/2021/2021-10-23.pdf` — preguntas 7, 9, 15

---

## Unidad 9 — Análisis de los datos de salida

> ⚠️ **Este bloque tampoco está en el resumen.** La clase pre-examen lo marca explícito: *"Cap 9 (en
> inglés) que es de análisis de salidas sí. Pag 76 sí. Precisión absoluta/relativa."* Sale en el
> parcial 2019-Leale (ejercicio 3 completo), en el globalizador 2023 (P10) y en los finales 2016,
> 2017 y 2019.

### 9.1 El problema de fondo

**Una corrida de simulación es UNA SOLA muestra.** Por más iteraciones internas que tenga, produce un
único valor de cada medida de rendimiento — un punto, no una distribución. Para decir algo con base
estadística hacen falta **$n$ réplicas independientes**, cada una arrancando con una **semilla
distinta**.

> Frase que aparece en la clase pre-examen: *"Para saber qué tan bien funciona un escenario se necesita
> un **intervalo de confianza**, no basta con un promedio. Solo así se garantiza que una simulación
> represente a la realidad."*

### 9.2 Estado transitorio y estado estacionario

Sean $Y_1, Y_2, \dots$ los procesos estocásticos de salida, y

$$F_i(y|I) = P(Y_i \le y \mid I)$$

donde $I$ representa las **condiciones iniciales** al tiempo 0. $F_i(y|I)$ es la **distribución de
estado transitorio** del proceso al paso $i$, para esas condiciones iniciales.

Si $F_i(y|I) \to F(y)$ cuando $i \to \infty$, **para toda $y$ y para cualquier condición inicial $I$**,
entonces $F(y)$ es la **distribución de estado estacionario** del proceso.

> **Lectura práctica**: la simulación recorre un período **transiente** en el que todavía se nota de
> dónde arrancó, hasta que llega a un estado **estable** en el que la distribución de la salida ya no
> depende ni del paso ni de las condiciones iniciales.
>
> ⚠️ **Ojo con una pregunta trampa del final 2016** (P4b): *"Todos los sistemas se estabilizan cuando
> transcurre una gran cantidad de tiempo. ¿Es correcta esa afirmación?"* → **No.** Un sistema de colas
> con $\lambda \ge \mu$ nunca alcanza estado estacionario: la cola crece sin límite. La existencia de
> estado estacionario **es una propiedad del sistema, no una garantía del paso del tiempo**.
>
> ⚠️ Y otra (final 2016 P2): *"En el estado estacionario la longitud media de la cola es constante, por
> lo que las demoras individuales también son constantes. ¿Es correcto?"* → **No.** Lo que se
> estabiliza es la **distribución** de la longitud de cola (y por lo tanto su media), no cada
> realización. Las demoras individuales $D_i$ siguen siendo variables aleatorias con dispersión; lo
> que converge es $E[D_i]$, no $D_i$.

### 9.3 Simulación terminal vs. no terminal

> Pregunta explícita del parcial 2019-Leale (ejercicio 3c): *"¿Qué diferencia hay entre un estudio de
> simulación terminal y uno no terminal? Ejemplifique para cada caso."*

| | **Terminal** | **No terminal** |
|---|---|---|
| **Definición** | Existe un **evento natural $E$** que especifica la duración de cada corrida (réplica) | **No hay** un evento natural que especifique la duración |
| **El evento $E$** | Ocurre en un tiempo más allá del cual no se obtiene información útil, o en un tiempo en que el sistema es "limpiado". Se especifica **antes** de cualquier corrida, y su tiempo de ocurrencia es una **variable aleatoria** | — |
| **Condiciones iniciales** | **Afectan** las medidas de desempeño → deben ser **representativas** de las del sistema real | Se busca eliminar su efecto con un período de calentamiento |
| **Qué se estima** | El comportamiento **durante** ese período acotado | **Parámetros de estado estacionario** |
| **Ejemplos** | Un banco que abre a las 9 y cierra a las 15 (el evento $E$ es el cierre); un call center que atiende un turno; una jornada de un consultorio; el hospital del final 2017 (guardia de 22 a 7 hs) | Una fábrica que funciona 24/7; un servidor web; un sistema de manufactura continua |

En las no terminales hay varios tipos de parámetro:

- **Parámetro de estado estacionario**: es característica de la **distribución de estado estacionario** de algún proceso de salida.
- **Parámetro de ciclo de estado estacionario**: se usa cuando el proceso **no tiene** distribución de estado estacionario porque hay ciclos (ej: la carga varía por hora del día). Se divide el eje de tiempo en **ciclos** de igual duración, se define una variable $Y_c$ en el ciclo $c$, y el parámetro es característica de $Y_c$ cuando $c\to\infty$.

### 9.4 Estimación de la media — procedimiento de tamaño fijo

Se hacen $n$ **réplicas independientes** de la simulación, obteniendo $X_1, X_2, \dots, X_n$ variables aleatorias IID. Se quiere estimar $\mu = E[X]$.

**Punto estimador** (insesgado):

$$\bar{X}(n) = \frac{\sum_{i=1}^{n} X_i}{n}$$

**Varianza muestral**:

$$S^2(n) = \frac{\sum_{i=1}^{n}\left[X_i - \bar{X}(n)\right]^2}{n-1}$$

**Intervalo de confianza del $100(1-\alpha)\%$ para $\mu$**:

$$\boxed{\bar{X}(n) \ \pm\ t_{n-1,\,1-\alpha/2}\sqrt{\frac{S^2(n)}{n}}}$$

A esto se lo llama **procedimiento de tamaño fijo**. La **semi-amplitud** (mitad del intervalo) se nota:

$$\delta(n,\alpha) = t_{n-1,\,1-\alpha/2}\sqrt{\frac{S^2(n)}{n}}$$

> **Desventaja del procedimiento de tamaño fijo**: el analista **no tiene control sobre la
> semi-amplitud**. Para $n$ fijo, la semi-amplitud depende de la varianza poblacional de los $X_j$, que
> no se conoce de antemano. Por eso vienen los procedimientos de precisión especificada.

### 9.5 Precisión absoluta y relativa

> *"Pag 76 sí. Precisión absoluta/relativa"* — clase pre-examen. Parcial 2019-Weitz: *"Procedimientos
> de precisión relativa y absoluta. **Las dos fórmulas.**"*

| | **Error absoluto** | **Error relativo** |
|---|---|---|
| Definición | $\left|\bar{X}-\mu\right| = \beta$ con probabilidad $1-\alpha$ | $\dfrac{\left|\bar{X}-\mu\right|}{|\mu|} = \gamma$ con probabilidad $1-\alpha$ |
| Cuándo usarlo | Cuando importa la magnitud del error en las unidades del problema (± 2 minutos de espera) | Cuando importa el error como porcentaje (± 5% del valor) |
| Réplicas necesarias | $n_a^*(\beta) = \min\left\{ i \ge n : t_{i-1,\,1-\alpha/2}\sqrt{\dfrac{S^2(n)}{i}} \le \beta \right\}$ | $n_r^*(\gamma) = \min\left\{ i \ge n : \dfrac{t_{i-1,\,1-\alpha/2}\sqrt{S^2(n)/i}}{\left|\bar{X}(n)\right|} \le \dfrac{\gamma}{1+\gamma} \right\}$ |

En ambos casos se **asume que el estimador de la varianza poblacional (y de la media, en el relativo)
no cambiará al aumentar el número de réplicas**, y se busca el mínimo $i$ que hace caer la
semi-amplitud por debajo del error pedido.

> **De dónde sale el $\gamma/(1+\gamma)$**: el error relativo se define contra $\mu$ (desconocido) pero
> se estima contra $\bar{X}$. La corrección $\gamma/(1+\gamma)$ compensa ese sesgo.

**Problema de usar las fórmulas directamente**: $\bar{X}(n)$ y $S^2(n)$ pueden **no ser estimadores precisos** de sus parámetros poblacionales.
- Si $n_r^*(\gamma)$ resulta **más grande** que las réplicas realmente necesarias → se producen réplicas innecesarias, desperdiciando recursos computacionales.
- Si resulta **muy chico** → el estimador de $\mu$ basado en $n_r^*(\gamma)$ réplicas puede no ser preciso.

### 9.6 Procedimiento secuencial

Por lo anterior, se usa un procedimiento **secuencial**: se agregan réplicas **de a una** y se toman solo tantas como hagan falta.

```
1. Hacer n₀ ≥ 2 réplicas de la simulación y fijar n = n₀
2. Computar X̄(n) y δ(n,α) a partir de X₁, X₂, …, Xₙ
3. Si  δ(n,α) / |X̄(n)|  ≤  γ/(1+γ)
        → usar X̄(n) como punto de estimación de μ y PARAR
   Si no
        → reemplazar n por n+1, hacer una réplica adicional y volver al paso 2
```

> **Este es el procedimiento que se pide en el globalizador 2023 P10** ("Explique el procedimiento para
> determinar cuándo detener las corridas de simulación con el objetivo de obtener un desvío estándar
> determinado") y en el parcial 2019-Leale ejercicio 3b ("dado un número fijo $n$ de repeticiones,
> desarrolle el procedimiento para calcular la cantidad extra de repeticiones de tal forma de obtener
> un error relativo máximo de $\gamma\%$").

**Cuándo usar cada procedimiento** (recomendaciones de Law, §9.4.1):

| Situación | Qué usar |
|---|---|
| Experimento **exploratorio**, donde la precisión del intervalo no es determinante | **Tamaño fijo** |
| Se quiere un error relativo **chico** ($\gamma \le 0{,}15$) | **Secuencial**, con $n_0 \ge 10$ |
| Se quiere un error relativo **mayor** a 0,15, o un error absoluto $\beta$ | **Aplicaciones sucesivas del de tamaño fijo**: estimar $n_r^*(\gamma)$, tomar $[n_r^*(\gamma)-n]/2$ réplicas más, reconstruir el intervalo, y repetir si todavía no alcanza |

> ⚠️ **La regla de oro, textual de Law**: sin importar el costo por réplica, se recomienda hacer
> **siempre al menos tres a cinco réplicas** de una simulación estocástica para evaluar la variabilidad
> de los $X_j$. Si eso no es posible por tiempo o costo, **el estudio de simulación probablemente no
> debería hacerse en absoluto**.
>
> Y una advertencia: si los $X_j$ son **muy no-normales** y $n$ es muy chico, la cobertura real del
> intervalo puede ser bastante menor a la deseada.

### 9.5-bis Estimar otras medidas además de la media

> Sección 9.4.2 de Law. **Comparar sistemas solo por la media puede llevar a conclusiones erróneas.**

**El ejemplo del banco** (Law 9.20) — se comparan dos políticas con $\rho = 0{,}8$: **una cola por
cajero** (con jockeying, es decir con clientes que se cambian de fila) versus **una sola cola que
alimenta a todos los cajeros**.

| Medida | Cinco colas | Una cola |
|---|---|---|
| Tiempo de operación esperado (horas) | 8,14 | 8,14 |
| **Demora promedio esperada (minutos)** | **5,57** | **5,57** |
| **Número promedio en cola** | **5,52** | **5,52** |

Por el promedio, **las dos políticas parecen equivalentes**. Pero no lo son: con múltiples colas los
clientes no se atienden en orden de llegada, así que la **variabilidad** de la demora es mayor.
Mirando las proporciones:

| Demora (min) | Cinco colas | Una cola |
|---|---|---|
| [0, 5) | 0,626 | 0,597 |
| [5, 10) | 0,182 | 0,188 |
| [10, 15) | 0,076 | 0,107 |
| [15, 20) | 0,047 | 0,095 |
| [20, 25) | 0,031 | 0,013 |
| [25, 30) | 0,020 | 0 |
| [30, 35) | 0,015 | 0 |
| [35, 40) | 0,003 | 0 |

> Con 480 clientes por día, **33** tendrían demoras de 20 minutos o más con cinco colas, contra **6**
> con una sola cola. Eso —más la mayor equidad de la cola única— es la razón por la que bancos y
> aerolíneas adoptaron la fila única. **Las medias son idénticas; las colas de la distribución no.**

**Estimar una probabilidad**: para $p = P(X \in B)$, se hacen $n$ réplicas y se cuenta $S$ = cuántos $X_j$ caen en $B$. Como $S \sim Bi(n,p)$, el estimador insesgado es

$$\hat{p} = \frac{S}{n}$$

*Ejemplo*: $p = P(X \le 15)$ con $X = \max_{0\le t\le T} Q(t)$. Con 100 réplicas se obtuvo $\hat{p} = 0{,}77$ → en ~77 de cada 100 días la cola máxima del día no supera los 15 clientes.

**Estimar un cuantil**: si $X_{(1)}, \dots, X_{(n)}$ son los estadísticos de orden,

$$\hat{x}_q = \begin{cases} X_{(nq)} & \text{si } nq \text{ es entero} \\ X_{(\lfloor nq \rfloor + 1)} & \text{si no} \end{cases}$$

*Ejemplo*: para dimensionar el hall del banco se busca $x_{0{,}95}$ del máximo de cola. Con 100 réplicas, $\hat{x}_{0{,}95} = X_{(95)} = 20$ → un hall para 20 personas alcanza ~95 de cada 100 días. ($\hat{x}_{0{,}99} = 23$.)

> **Es un buen argumento para el TPI**: además del test de medias, mostrar proporciones o cuantiles
> refuerza mucho las conclusiones — y es exactamente el tipo de cosa que diferencia un análisis
> hecho de uno hecho a las apuradas.

### 9.7 Elección de condiciones iniciales

Las medidas de rendimiento de una **simulación terminal** dependen explícitamente del estado del
sistema en el tiempo 0, así que hay que **elegir con cuidado las condiciones iniciales** para que sean
representativas del sistema real.

**El ejemplo de Law (§9.4.3)**: se quiere estimar la demora promedio de los clientes que llegan y
completan su demora **entre las 12 y la 1 del mediodía** (el período más congestionado) en un banco.
Como a las 12 el banco ya está congestionado, arrancar la simulación en ese momento **sin clientes**
(las condiciones iniciales habituales de una simulación de colas) haría que la estimación de la demora
promedio quede **sesgada hacia abajo**.

Hay **dos enfoques heurísticos**:

| Enfoque | Cómo | Ventaja / desventaja |
|---|---|---|
| **1. Período de calentamiento** (el más usado) | El banco abre a las 9 sin clientes. Se arranca la simulación a las 9, se corre 4 horas simuladas, y **solo se usan las demoras de los clientes que llegan y completan su demora entre las 12 y la 1**. La evolución entre las 9 y las 12 (el *warm-up*) determina por sí sola las condiciones apropiadas al mediodía | 3 horas de tiempo simulado no se usan directamente en la estimación. Se puede acortar (arrancar a las 11), pero **no hay garantía** de que las condiciones a las 12 sean representativas |
| **2. Muestrear las condiciones iniciales** | Se recolectan datos reales de cuántos clientes hay en el banco a las 12 durante varios días. Sea $\hat{p}_i$ la proporción de esos días con $i$ clientes presentes. Se simula de 12 a 1 con el número inicial de clientes **sorteado de la distribución $\{\hat{p}_i\}$** | Más fiel, pero exige datos reales. Se asume que los clientes en servicio a las 12 recién empiezan su servicio — es una aproximación, despreciable en una corrida de 1 hora |

> **Detalle importante del enfoque 2**: si se quiere más de una corrida, se **sortea una muestra
> distinta de $\{\hat{p}_i\}$ para cada corrida**. Los $X_j$ resultantes siguen siendo IID, porque las
> condiciones iniciales de cada corrida se eligen **independientemente de la misma distribución**.

En una simulación **no terminal** el problema se resuelve al revés: se descarta un **período de
calentamiento** al principio de la corrida para eliminar el efecto de las condiciones iniciales, y solo
se hace estadística sobre lo que viene después.

### 9.8 Medidas múltiples de rendimiento — desigualdad de Bonferroni

Si $I_s$ es un intervalo de confianza del $100(1-\alpha_s)\%$ para la medida $\mu_s$, con $s = 1,\dots,k$, entonces la probabilidad de que **todos** los intervalos contengan simultáneamente sus respectivas medias satisface:

$$P(\mu_s \in I_s \ \forall s = 1,\dots,k) \ \ge\ 1 - \sum_{s=1}^{k}\alpha_s$$

**El problema**: si construís 10 intervalos al 90% ($\alpha_s = 0{,}1$ para cada uno), la cota queda
$1 - 10 \times 0{,}1 = 0$ — es decir, **la garantía conjunta es cero** y no podés concluir nada.

**La solución**: si querés que los $k$ intervalos tengan **en conjunto** al menos $100(1-\alpha)\%$ de confianza, elegí los $\alpha_s$ tales que $\sum_{s=1}^{k}\alpha_s = \alpha$. Se recomienda que **$k$ no sea mayor que 10**.

> Ejemplo: para 5 medidas con 90% de confianza conjunta, cada intervalo individual debe hacerse al
> $100(1 - 0{,}10/5)\% = 98\%$.

### 9.9 Método de media de lotes (batch means)

Se usa para el análisis de simulaciones **no terminales**. La idea es sacar varias "réplicas" de **una
sola corrida larga**, en vez de hacer muchas corridas cortas (que cargarían con el período transiente
cada una).

```
1. Correr la simulación el tiempo suficiente como para remover cualquier efecto transiente
   y proveer una cantidad de datos representativos del estado estacionario.
2. Dividir la duración restante de la corrida en sub-intervalos de tiempo → "lotes" (batches).
3. Computar las medidas de rendimiento promedio para cada lote, y usar las técnicas clásicas
   (media, S², intervalo de confianza t) tratando las medias de lotes como réplicas independientes.
```

**Problema**: los lotes sucesivos poseen cierta **auto-correlación** (el estado al final de un lote es
el estado inicial del siguiente). Una manera de reducirla es **eliminar ciertos lotes** (por ejemplo,
los pares o los impares), aunque eso reduce el número de observaciones independientes → intervalos de
confianza **más débiles**.

> **El trade-off**: lotes más largos → menos auto-correlación pero menos lotes (menos grados de
> libertad). Lotes más cortos → más lotes pero más correlacionados. No hay respuesta única.

### Fuentes

- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — secciones 7, 8 y 10. **Es la fuente principal de esta unidad.**
- `fuentes/apuntes-catedra/Apunte Weitz con hojas rotadas y acotado.pdf` — cap. 9 (en inglés)
- `fuentes/clase-preexamen/Información clase pre-examen 1.txt` y `2.txt`
- `fuentes/examenes/parciales/2019/2019 - Parcial 2 - Leale.jpg` — ejercicio 3
- `fuentes/examenes/globalizador/2023-03-16.jpg` — pregunta 10

---

## Unidad 10 — Comparación de sistemas alternativos

> El otro bloque que no está en el resumen. Clase pre-examen: *"Cap 10 (comparando sistemas
> alternativos) sí. Pag 86 sí, 10.2.2 no."* Sale en el parcial 2019-Weitz (P1), el final 2019 (P1) y
> es la **pregunta frecuente #1** ("¿cómo se comparan dos simulaciones?"). Además, **es lo que exige
> el TPI**: el test de medias entre escenarios.

### 10.1 El planteo

Para $i = 1, 2$, sean $X_{i1}, X_{i2}, \dots, X_{in_i}$ observaciones IID del sistema $i$, y sea
$\mu_i = E(X_{ij})$ el valor de interés. Se quiere construir un intervalo de confianza para

$$\xi = \mu_1 - \mu_2$$

> **La lógica de la decisión**: si el intervalo de confianza para $\xi$ **contiene al 0**, no hay
> evidencia de diferencia significativa entre los sistemas. Si está enteramente **por encima** de 0,
> el sistema 1 es mayor; si está enteramente **por debajo**, el sistema 2 es mayor.
>
> Esto es exactamente lo que pide el TPI: *"no hay diferencia significativa" es un resultado válido si
> está bien fundamentado*.

**Por qué intervalo de confianza y no test de hipótesis** (Law §10.2, vale citarlo en el TPI): un test
da solamente un "rechazo" o "no rechazo". Un intervalo de confianza da **esa misma información**
—según el intervalo contenga o no al cero— **y además cuantifica cuánto difieren** las medidas, si es
que difieren.

> **Un punto que se presta a error**: los $X_{ij}$ son variables aleatorias definidas sobre una
> **réplica entera** — por ejemplo, el promedio de las 100 demoras de la $j$-ésima réplica. **No** son
> la demora de un cliente individual.

⚠️ **Alcance según la clase pre-examen**: *"Cap 10 (comparando sistemas alternativos) sí. Pag 86 sí,
10.2.2 no."* La página 86 del apunte corresponde a **10.2 + 10.2.1 (paired-t)**, y la 87 a **10.2.2
(Welch)**. Es decir: **entra el paired-t, no entra Welch**. Igual dejo Welch acá porque está en el
resumen de Pagliaro, porque los criterios cambian de año a año, y sobre todo porque **para el TPI vas
a necesitar saber cuál de los dos aplica** a tus corridas.

### 10.2 Intervalo de confianza t-apareado (paired-t)

> Es el **"método de muestras apareadas"** de la pregunta frecuente #1. Es el que conviene usar en el TPI.

**No requiere que $X_{1j}$ y $X_{2j}$ sean independientes** — de hecho, conviene que estén
correlacionadas positivamente (ver números aleatorios comunes, §10.5).

Requiere $n_1 = n_2 = n$. Se aparean $X_{1j}$ con $X_{2j}$ y se define:

$$Z_j = X_{1j} - X_{2j}, \quad j = 1,2,\dots,n$$

Los $Z_j$ son variables aleatorias IID con $E[Z_j] = \xi$. Entonces:

$$\bar{Z}(n) = \frac{\sum_{j=1}^{n} Z_j}{n} \qquad \widehat{\mathrm{Var}}\left[\bar{Z}(n)\right] = \frac{\sum_{j=1}^{n}\left[Z_j - \bar{Z}(n)\right]^2}{n\,(n-1)}$$

$$\boxed{\bar{Z}(n) \ \pm\ t_{n-1,\,1-\alpha/2}\sqrt{\widehat{\mathrm{Var}}\left[\bar{Z}(n)\right]}}$$

> **Por qué funciona**: al restar de a pares, cualquier fuente de variabilidad **común** a las dos
> corridas se cancela. Queda solo la diferencia que le interesa al analista, con menos varianza →
> intervalo más angosto → más chance de detectar una diferencia real.
>
> **Qué NO hay que asumir** (esto es lo que lo hace tan robusto): no hace falta que $X_{1j}$ y
> $X_{2j}$ sean independientes, **ni que tengan la misma varianza**. Si los $Z_j$ son normales el
> intervalo es **exacto**; si no, el TCL garantiza que la cobertura sea cercana a $1-\alpha$ para $n$
> grande.
>
> Además: como el paired-$t$ reduce el problema de dos sistemas a **una sola muestra** (los $Z_j$),
> se le pueden aplicar directamente **los procedimientos secuenciales de la Unidad 9** para acotar el
> error del intervalo.

#### Ejercicio resuelto tipo — comparar dos políticas de inventario (Law, ejemplo 10.3)

> Cierra el círculo con la Unidad 4: es el modelo de inventario de §1.5 evaluado con el test de medias.

**Planteo**: comparar dos políticas $(s,S)$ por su efecto sobre el **costo total promedio por mes** en
los primeros 120 meses, con $I(0) = 60$. Política 1: $(20, 40)$. Política 2: $(20, 80)$. Se hicieron
$n = 5$ réplicas independientes de cada una. $X_{ij}$ = costo total promedio por mes de la política
$i$ en la réplica $j$.

| $j$ | $X_{1j}$ | $X_{2j}$ | $Z_j = X_{1j} - X_{2j}$ |
|---|---|---|---|
| 1 | 126,97 | 118,21 | 8,76 |
| 2 | 124,31 | 120,22 | 4,09 |
| 3 | 126,68 | 122,45 | 4,23 |
| 4 | 122,66 | 122,68 | −0,02 |
| 5 | 127,23 | 119,40 | 7,83 |

**Con paired-$t$**: $\bar{Z}(5) = 4{,}98$ y $\widehat{\mathrm{Var}}[\bar{Z}(5)] = 2{,}44$, de donde el
intervalo de confianza al 90% es **[1,65 ; 8,31]**.

**Conclusión**: como el intervalo **no contiene al 0**, con ~90% de confianza $\mu_1 \ne \mu_2$, y
**la política 2 es superior** porque tiene menor costo operativo — entre 1,65 y 8,31 unidades menos.
Ese "entre 1,65 y 8,31" es justamente lo que **un test de hipótesis no habría dado**.

> **Con Welch, sobre los mismos datos**: $\bar{X}_1(5) = 125{,}57$, $\bar{X}_2(5) = 120{,}59$,
> $S_1^2 = 4{,}00$, $S_2^2 = 3{,}76$, $\hat{f} = 7{,}99$, $t_{7{,}99;\,0{,}95} = 1{,}860$ (interpolando
> en la tabla) → intervalo **[2,66 ; 7,30]**. Misma conclusión, intervalo distinto.
>
> Se puede aplicar Welch acá **solo porque las corridas de las dos políticas se hicieron
> independientemente** y con $n_1 = n_2$.
>
> **Ojo con el "aproximado"**: con $n = 5$ no está garantizado que el TCL haya hecho efecto, así que
> el nivel de confianza del 90% es aproximado, no exacto.

### 10.3 Intervalo de confianza de Welch

**No aparea** las observaciones. **Requiere que $X_{1j}$ sea independiente de $X_{2j}$**, pero permite
que $n_1 \ne n_2$.

Para $i = 1,2$:

$$\bar{X}_i(n_i) = \frac{\sum_{j=1}^{n_i} X_{ij}}{n_i} \qquad S_i^2(n_i) = \frac{\sum_{j=1}^{n_i}\left[X_{ij}-\bar{X}_i(n_i)\right]^2}{n_i - 1}$$

$$\boxed{\bar{X}_1(n_1) - \bar{X}_2(n_2) \ \pm\ t_{\hat{f},\,1-\alpha/2}\sqrt{\frac{S_1^2(n_1)}{n_1} + \frac{S_2^2(n_2)}{n_2}}}$$

donde $\hat{f} = g(S_1, S_2, n_1, n_2)$ son los **grados de libertad de Welch**:

$$\hat{f} = \frac{\left(\dfrac{S_1^2}{n_1} + \dfrac{S_2^2}{n_2}\right)^2}{\dfrac{(S_1^2/n_1)^2}{n_1-1} + \dfrac{(S_2^2/n_2)^2}{n_2-1}}$$

> **Por qué Welch y no el "two-sample-$t$ clásico"**: el clásico **exige** que
> $\mathrm{Var}(X_{1j}) = \mathrm{Var}(X_{2j})$, y si las varianzas no son iguales su cobertura se
> degrada seriamente. Como la igualdad de varianzas **no es un supuesto seguro** al simular sistemas
> reales, Law **recomienda no usar el two-sample-$t$ clásico** y usar en su lugar la solución
> aproximada de Welch (1938) al llamado *problema de Behrens-Fisher*. (Si $n_1 = n_2$, el clásico es
> bastante seguro incluso con varianzas distintas.)
>
> **Otro uso de Welch**: sirve también para **validar** un modelo de simulación contra un sistema real
> — "sistema 1" son los datos recolectados físicamente y "sistema 2" la salida del modelo. En ese caso
> es normal que $n_1 \ll n_2$, y por eso hace falta un método que no exija aparear.

| | **t-apareado** | **Welch** |
|---|---|---|
| Independencia entre sistemas | **No** la requiere (y conviene que haya correlación positiva) | **Sí** la requiere |
| Igualdad de varianzas | **No** la requiere | **No** la requiere (a diferencia del two-sample-$t$ clásico) |
| $n_1 = n_2$ | **Sí**, obligatorio (o descartar observaciones del que tenga más) | No, pueden diferir |
| Varianza del estimador | Menor si hay correlación positiva | Mayor |
| Grados de libertad | $n-1$ | $\hat{f}$ (no entero → hay que interpolar en la tabla $t$) |
| Procedimiento secuencial | Se le puede aplicar el de la Unidad 9 | Existe uno propio (Robbins, Simons y Starr) |
| Cuándo usarlo | Podés controlar las semillas → **usalo** | No podés aparear: distinto nº de réplicas, corridas independientes, o validación contra datos reales |
| ¿Entra al parcial? | **Sí** (pág. 86 del apunte) | **No** según la clase pre-examen (§10.2.2) |

### 10.4 Más de dos sistemas — ranking y selección

> *"Analisis de resultados MAS DE DOS SISTEMAS. Formulas"* — parcial 2019-Weitz P1.

**Objetivo**: seleccionar, entre $k$ sistemas, el que tenga el $\mu_i$ **más chico** (o más grande).

Sea $X_{ij}$ la variable de interés de la réplica $j$ del sistema $i$, $\mu_i = E(X_{ij})$, y sea
$\mu_{i_\ell}$ el $\ell$-ésimo más chico, de modo que $\mu_{i_1} \le \mu_{i_2} \le \dots \le \mu_{i_k}$.

Sea $CS$ el evento **"selección correcta"**. Se quiere $P(CS) \ge P^*$, siempre que
$\mu_{i_2} - \mu_{i_1} \ge d^*$, donde:

- $P^*$ = probabilidad mínima de selección correcta, con $P^* > 1/k$
- $d^*$ = **cantidad de indiferencia** ($d^* > 0$): diferencias menores a $d^*$ nos dan igual

**Procedimiento en dos etapas:**

**Etapa 1** — hacer $n_0 \ge 2$ réplicas de cada uno de los $k$ sistemas y computar, para $i=1,\dots,k$:

$$\bar{X}_i^{(1)}(n_0) = \frac{\sum_{j=1}^{n_0} X_{ij}}{n_0} \qquad S_i^2(n_0) = \frac{\sum_{j=1}^{n_0}\left[X_{ij}-\bar{X}_i^{(1)}(n_0)\right]^2}{n_0 - 1}$$

**Etapa 2** — computar el tamaño de muestra total $N_i$ para cada sistema:

$$N_i = \max\left\{n_0 + 1,\ \left\lceil \frac{h_1^2\,S_i^2(n_0)}{(d^*)^2} \right\rceil \right\}$$

donde $h_1$ es una constante que **se obtiene por tabla** (depende de $k$, $P^*$ y $n_0$). Después se
hacen las $N_i - n_0$ réplicas adicionales de cada sistema y se selecciona el de menor media global.

> **La idea**: los sistemas con más varianza necesitan más réplicas. La fórmula asigna réplicas
> proporcionalmente a $S_i^2$.

### 10.5 Números aleatorios comunes (common random numbers)

> Parcial 2019-Weitz P2: *"Definir en no más de 10 renglones: Números Aleatorios Comunes"*.

**Idea**: si el objetivo es determinar diferencias en la respuesta de un sistema debido al cambio de
algún parámetro, es intuitivamente razonable **comparar la respuesta del sistema bajo las mismas
circunstancias**. Eso implica usar **los mismos números aleatorios** para generar los tiempos de arribo
y de partida en las corridas a comparar.

**Por qué funciona, formalmente**: si $m_1$ y $m_2$ son las respuestas de las dos configuraciones,

$$\mathrm{Var}(m_1 - m_2) = \mathrm{Var}(m_1) + \mathrm{Var}(m_2) - 2\,\mathrm{Cov}(m_1, m_2)$$

Si se usan números aleatorios comunes, habrá **correlación positiva** entre las dos respuestas, o sea
$\mathrm{Cov}(m_1,m_2) > 0$, y **la varianza de la diferencia se reduce**.

> **Consecuencia práctica**: intervalo de confianza para $\xi$ más angosto con la misma cantidad de
> réplicas → se detectan diferencias más chicas. Es una **técnica de reducción de varianza**.
>
> **Requisito**: el generador tiene que ser **reproducible** (propiedad 3 de la Unidad 7). Por eso los
> pseudoaleatorios le ganan a los verdaderos aleatorios para esto.
>
> **Cómo se combina con lo anterior**: números aleatorios comunes + intervalo **t-apareado** es la
> receta estándar. El apareamiento aprovecha la correlación que los números comunes inducen.

### 10.6 Análisis de sensibilidad con intervalos de confianza (versión Weitz)

En el paso 9 de Weitz, la comparación de escenarios se plantea así:

1. Comparar estadísticamente los mejores escenarios.
2. Analizar la **intersección de los intervalos de confianza**.
3. Si hay **traslape**, realizar más réplicas o incrementar el tiempo de simulación.
4. El objetivo es **acortar los intervalos** hasta poder diferenciar las soluciones.

> **Ojo con el matiz**: mirar si los intervalos individuales se solapan es un criterio **conservador y
> no del todo correcto** — dos intervalos pueden solaparse y aun así la diferencia ser
> significativa. Lo riguroso es construir el intervalo **de la diferencia** (§10.2 / §10.3) y ver si
> contiene al 0. Weitz plantea la versión intuitiva; para el TPI conviene hacer el test de medias
> formal, que es lo que pide el enunciado.

### Fuentes

- `fuentes/apuntes-catedra/Apunte Weitz con hojas rotadas y acotado.pdf`, cap. 10 (Law & Kelton) — transcripción en `fuentes/txt/apuntes-catedra__Weitz__p71-79.md`. **Fuente principal.**
- `fuentes/resumenes/Resumen 1.pdf` (Pagliaro) — secciones 9 y 11
- `fuentes/clase-preexamen/Preguntas frecuentes.docx` — pregunta 1
- `fuentes/examenes/parciales/2019/2019 - Parcial 2 - Weitz.txt`

## AnyLogic y modelado por procesos (bibliografía de práctica)

> Fuentes: `fuentes/classroom-2026/practica/anylogic_in_3_days.pdf` y `The Art of Process-Centric Modeling.pdf` (dentro de `the-art-of-process-centric-modeling-with-anylogic.zip`).
> Las dos entran en el parcial 1 de 2026. El resumen con dibujos está en `estudio/resumen-parcial1.md` §10.

**Los tres métodos (paradigmas).** AnyLogic es **multimétodo**. Cada método sirve para un rango de niveles de abstracción:

- **Dinámica de sistemas (SD).**
  - Abstracción **alta**: modelos estratégicos y agregados, donde los ítems no se distinguen.
  - Elementos: **stocks** (acumulaciones, "la memoria del sistema"), **flujos** (tasas) y lazos de **realimentación**.
  - La creó Jay Forrester en el MIT en los años 50.
  - Modelo del libro: **SEIR** (una epidemia), con experimentos de variación de parámetros y de calibración.
- **Eventos discretos (DES).**
  - Abstracción **media y media-baja**. El sistema se ve como un **proceso**: entidades que pasan por operaciones y compiten por recursos limitados, así que casi siempre hay colas.
  - Se modela con un diagrama de flujo que empieza en un **Source** y termina en un **Sink**.
  - El primer software fue **GPSS (Geoffrey Gordon, IBM, 1961)**.
  - Salidas típicas: utilización, tiempo en el sistema, esperas, largo de colas, *throughput* y cuellos de botella.
  - Modelo del libro: **Job Shop**.
- **Basado en agentes (ABM).**
  - Sirve para **cualquier** nivel de abstracción.
  - Se modela el comportamiento de cada individuo, a menudo con **statecharts**, y el comportamiento global **emerge**.
  - **Los agentes no tienen por qué ser personas**: pueden ser vehículos, máquinas, ideas o empresas. Tampoco son autómatas celulares.
  - Modelo del libro: **Mercado** (publicidad y boca en boca).
- **Peatones** (modelo *Airport*), Road Traffic, Rail, Fluid y Material Handling son **bibliotecas**, no paradigmas. **GIS** es un espacio de mapas **multicapa**.

**Lo que se entregó en "Tutoriales AnyLogic"**:

- SEIR, Job Shop y Airport, de *AnyLogic in 3 Days*;
- Supply Chain GIS, Subway Entrance Hall e Intersection, de la ayuda de AnyLogic.

**M/M/1 con la Process Modeling Library** (*Process-Centric Modeling*, cap. 2):

- Bloques: **Source** con `exponential(λ)` → Queue → **Seize** (toma el recurso) → **Delay** con `exponential(μ)` → **Release** (lo libera) → **Sink**.
- Un **ResourcePool** define la capacidad, y **TimeMeasureStart/End** miden el tiempo en el sistema.
- Las fórmulas analíticas se usan para **comparar** con lo simulado.
- El servicio exponencial se elige por **conveniencia matemática**, no por realismo.
- El cap. 2 también trata:
  - simulaciones terminales y no terminales;
  - el período de calentamiento;
  - la ley de Little en tres versiones;
  - M/M/c.

**Ventajas de simular, según *AnyLogic in 3 Days***:

- resuelve donde fallan los métodos analíticos;
- elegido el nivel de abstracción, suele ser más fácil de construir que un modelo analítico;
- la estructura del modelo refleja la del sistema;
- se puede medir cualquier cosa en cualquier momento;
- la animación sirve para demostrar, verificar y depurar;
- convence más que una planilla.

## TPs de práctica (1.1 a 3)

> Grupo Brizio, Casermeiro, De la Rosa, Messina (el TP 3 ya sin De la Rosa). Informes entregados y código en
> `entregables/TP1.1` … `entregables/TP3`. Consignas de la cátedra (J. I. Torres, 2026) en `fuentes/tps-2026/`
> (las del 1.1 al 2.2 en PDF, transcriptas en `fuentes/txt/tps-2026__*`; la del 3 en markdown).
> Repaso para la exposición, con resumen en criollo, consigna, números, gráficas, errores de los informes y
> preguntas probables: **`estudio/repaso-tps.md`** (+ `.pdf`).
> Versión visual para la defensa (bandas por bloque, tablas, gráficas, "lo que nos pueden marcar" y preguntas con
> respuesta): **`estudio/defensa-tps/defensa-tps.pdf`** (fuente `defensa-tps.html`).

| TP | Tema | Qué se demostró | Unidades de la wiki |
|---|---|---|---|
| 1.1 | Ruleta europea (Python) | LGN dentro de cada corrida y TCL entre las 30 medias finales | 6 (6.7) |
| 1.2 | Martingala, D'Alembert, Fibonacci y Winograd con capital ∞ y finito | E = −a/37 por apuesta, sin importar la estrategia; quiebras: Martingala 66,7 %, D'Alembert 56,7 %, Winograd 33,3 %, Fibonacci 16,7 % | 6 (6.5) |
| 2.1 | GCL, cuadrados medios y `random` de Python; 6 tests | GCL y Python pasan todo; cuadrados medios (semilla 5731) cae en el ciclo 6100→2100→4100→8100 al paso 71 y falla media, varianza, χ² y KS | 7 (7.3–7.5) |
| 2.2 | 9 distribuciones desde U(0,1) | Inversa, suma de exponenciales, Box-Muller, Bernoulli, multiplicativo; todas pasan KS o χ² | 7 (7.6–7.7) |
| 3 | M/M/1, M/M/1/K e inventario (s, S), Python + AnyLogic | Teoría ≈ Python ≈ AnyLogic; con ρ > 1 Pb no baja de 1 − 1/ρ aunque crezca K; política óptima (30, 60) con costo ≈ 119,4 | 3, 4, 8, 9 |

**Lo que cada consigna pedía y el informe no muestra:**

- **1.1:** la gráfica del desvío contra n (hay 9 gráficas y se pedían 8, pero esa falta).
- **1.2:** la barra de "frecuencia relativa de obtener la apuesta favorable" (el informe grafica la ganancia por tirada); la estrategia propia va con `-s w` en vez de `-s o`; no hay tabla de pagos por tipo de apuesta.
- **2.1:** nada; se hizo más de lo pedido.
- **2.2:** el método de rechazo para la uniforme, la exponencial y la normal (se explica en general, pero no se aplica).
- **3:** Wq en las tablas (sale por Little: Lq/λ); la probabilidad de n clientes en **cola** (se grafica la de n en el **sistema**); la evolución en el tiempo de cada medida (solo están L y el costo total).

---

## TPI — Trabajo Práctico Integrador

> Fuente: `fuentes/TPI Simulación - Enunciado.md`. Modalidad grupal, software **AnyLogic**.

### Conceptos clave

- **Objeto**: estudio de simulación completo sobre un **caso real**, partiendo de un problema de decisión concreto. Se modela el sistema, se experimenta y se emite una **recomendación fundada en evidencia estadística**.
- **Mínimo estructural**: un escenario **base** (sistema tal como está hoy) + al menos **un escenario alternativo** (hipótesis de mejora). Comparación por **corridas múltiples + test de medias**.
- "No hay diferencia significativa" **es un resultado válido** si está bien fundamentado. No hay que forzar que la mejora dé positiva.
- El informe se estructura sobre los **10 pasos de un estudio de simulación** (los 10 deben quedar referenciados, el orden es flexible):
  1. Formulación del problema y planificación del estudio
  2. Recolección de datos y definición del modelo
  3. Validación del modelo conceptual
  4. Construcción y verificación del programa
  5. Ejecuciones piloto
  6. Validación del modelo programado
  7. Diseño de experimentos
  8. Corridas de producción
  9. Análisis de los datos de salida
  10. Documentación, presentación y uso de resultados

### Entrega final — consigna vigente (aviso del docente, 2026-10-28)

> **Reemplaza a la del enunciado donde se contradicen.** El aviso dice "4 partes" pero enumera cinco.

1. **`.alp` de AnyLogic**.
2. **Informe PDF tipo paper**. Secciones indispensables: **abstract, objetivos, metodología, resultados y
   conclusiones**. Los 10 pasos del estudio van **implícitos**, no como capítulos ni con referencia explícita
   (el enunciado pedía lo contrario). Sigue valiendo hacerlo en LaTeX, con el test de medias y sin Wikipedia.
3. **Planilla de cálculo** con los resultados de las corridas.
4. **Link del modelo en AnyLogic Cloud**, con nombres y correos de los autores y, si hace falta, instrucciones
   de uso.
5. **Video breve** (link de YouTube) que explique el problema y la solución y muestre el modelo en uso.

**Defensa presencial: 10 y 11 de noviembre**, en el horario habitual de clase. Va el grupo (no hace falta que
estén todos) y muestra en vivo el escenario principal y, si se puede, los alternativos.

Se evalúan: **objetivos, uso de datos reales, análisis y desarrollo del modelo en AnyLogic**.

### Entregables según el enunciado original (ambos al Classroom, o no se considera entregado)

**1. Informe PDF**
- Hecho en **LaTeX** (mismas pautas que las entregas parciales).
- Portada, índice, introducción, desarrollo, conclusiones y recomendaciones, bibliografía.
- Referencia explícita a los 10 pasos.
- Explicación de los escenarios (≥2).
- Test de medias entre escenarios: **fórmulas empleadas + comentario de resultados**.
- Citas de todas las fuentes externas. **Wikipedia prohibida**.
- Se sube el archivo, no un link.

**2. Video de exposición**
- Criterio de exposición en vivo: caso → escenarios y variables medidas → análisis → conclusión.
- Debe mostrar un extracto de **AnyLogic corriendo**.
- **Todos los integrantes en cámara** (OBS o grabación de Zoom).
- Slides en Google Slides como apoyo.
- **Máx. 3 minutos, pauta estricta**. **Sin editar**.
- YouTube en visibilidad "Oculto", no marcar "contenido para niños". Se entrega el link.

### Causales automáticas de recuperatorio (checklist antes de entregar)

- [ ] Menos de dos escenarios
- [ ] Una sola corrida en alguno de los escenarios
- [ ] Falta el test de medias
- [ ] Video > 3 minutos
- [ ] Informe fuera de LaTeX
- [ ] Wikipedia como referencia
- [ ] Falta alguno de los dos entregables

### Criterios de selección del tema

Un tema sirve si cumple las cuatro:
1. **Aleatoriedad relevante** — hay fenómenos estocásticos que justifican simular (si no hay varianza, no hay TP).
2. **Datos disponibles o estimables** — hay datos de entrada, o una forma *defendible* de estimarlos.
3. **Hipótesis de mejora concreta** — existe al menos una modificación evaluable como escenario alternativo.
4. **Alcance acotable** — abordable en el cuatrimestre.

Casos de años anteriores: transporte y logística, salud y emergencias, producción industrial, organización de eventos masivos.

Se evalúa: claridad del problema, rigor de modelado e implementación, calidad del análisis y las conclusiones, efectividad de la exposición, **originalidad y aplicabilidad del caso**.

### Mapa de los TPI

| TPI | Integrantes | Caso | Carpeta |
|---|---|---|---|
| **Bonadeo y Estevez** | Juan Cruz Bonadeo · Matias Estevez | Molinetes de Constitución, Línea C | [`entregables/TPI/subte/`](entregables/TPI/subte/) |
| **Casermeiro** | Gonzalo y su grupo | Campañas del horno de cementación y temple | [`entregables/TPI/caser/`](entregables/TPI/caser/) |

Las consignas y los entregables generales de la cátedra aplican a ambos. El estado, los datos, los archivos y
los pendientes de cada trabajo se documentan por separado en las secciones siguientes.

### Primera actividad — elección del tema

Formulario con integrantes (nombre y legajo) + **tres temas candidatos**, cada uno con:
- **Tema**: una oración en formato libre.
- **Observaciones**: comentario breve (motivo de la elección, acceso previsto a la información).

Prioridad **por fecha de entrega del formulario** (conviene mandarlo temprano). El docente confirma viabilidad o pide reformulación; **no arrancar el modelado antes de esa confirmación**.

### TPI Casermeiro — campañas del horno

Grupo distinto al de Bonadeo + Estevez. Caso real: fábrica de tornillos de la familia (Alvear, Santa Fe), con
acceso directo al ABM y a las planillas. El profe rechazó un tema tipo "Mi Bici Tu Bici" y pidió algo con
información real y utilidad concreta. Todo el material está en [`entregables/TPI/caser/`](entregables/TPI/caser/):

- `01-contexto-empresa.md` — datos confirmados, proceso productivo, supuestos, pendientes y preguntas.
- `02-opciones-de-estudio.md` — cuatro problemas de decisión posibles (stock vs. contra pedido, fabricar vs. importar, regla de carga del horno, agrupar setups), con escenarios, salidas, datos a buscar y ejemplo de AnyLogic de referencia para cada uno. Recomendación: 1 principal, 2 como extensión, 3 como tercer tema.
- `03-pedido-de-datos.md` — pedido de exportaciones del ABM (base común + específico por opción) y guion de entrevista.
- `04-formulario-eleccion-tema.md` — propuesta de tema con tres candidatos, alcance, medidas de salida, validación y supuestos.
- `05-respuestas-al-docente.md` — respuestas a las cinco preguntas del docente sobre el Tema 1 (bloques y statechart del horno en AnyLogic, datos y ajuste de distribuciones, regla actual y escenarios, validación con tolerancias, diseño de experimentos con semillas comunes y paired-t). Termina con la lista de puntos a confirmar con la empresa antes de enviarla.
- `06-articulos-seleccionados.md` — los 15 artículos representativos para la Etapa 2.
- `07-modelo-anylogic.md` — guía del modelo (`modelo/CaserHorno.alp`): protocolo con el IDE, verificación, estados del horno, entradas, experimentos E0-E3 y checklist de la primera sesión en el IDE. En `modelo/` están también el generador, el verificador (`verificar_modelo.py`) y el test de medias (`analizar_corridas.py`).

**Tema principal propuesto**: régimen de campañas del horno de cementación y temple, con la política de stock
acoplada. El horno tiene ~36 h de calentamiento y ~48 h de enfriamiento y se enciende recién con 70-80 ULI
acumuladas y carga ~17 ULI por día en 3 turnos: son ~84 h de preparación (calentar + enfriar) por campaña.
Con la planta subutilizada, la espera para juntar el lote puede ser de semanas, y es esa espera la que fija
el lead time y, por lo tanto, cuánto stock hace falta y cuánto capital queda inmovilizado. El horno está
aguas arriba de todo lo demás.

Descartado explícitamente del alcance: flujo de caja y tiempo de supervivencia de la empresa. La caja dada
una política es aritmética, no simulación; las salidas del modelo (compras, inventario, campañas, ventas por
período) alimentan una proyección externa en planilla. Queda como trabajo futuro.

**Estado (2026-10-28): Etapa 1 corrida en AnyLogic, segunda validación con 4 de 6 métricas OK y costos en
pesos incorporados. Sin trabajo desde el 09/10.** La Etapa 1 modela el horno solo, con llegadas exógenas de
ULI lavadas.
- 07/10: compiló en AnyLogic 8.9 PLE, el caso M/M/1 dio bien y las 120 corridas de `CorridasE0E3` coincidieron
  campo por campo con el verificador.
- Respuestas del encargado incorporadas: umbral 79, carga mientras haya cola, 48 h caliente sin carga,
  `pPrioridad` 0,0054 y regresión de energía sin registros erróneos.
- Segunda validación (`08-validacion-etapa1.md`), confirmada en AnyLogic el 07/11 (las 120 corridas
  del IDE son idénticas byte a byte a las del verificador): t/mes, duración de campaña, espera media y kWh/mes dentro de tolerancia. Quedan afuera campañas/mes
  (+15 %) y ULI por campaña (+22 %, n = 11, no significativa).
- 08-09/10: GLP (≈130 kg por día caliente, compras 2024-2026) y costo en pesos: luz marginal 102 $/kWh, GLP
  2.250 $/kg y capital inmovilizado a 4.467 $/kg al 2 % mensual. Corridos en el IDE el 07/11.

**Avance del 07/11** (la Etapa 2 queda como trabajo futuro, acordado con el grupo):
- **Resultados** (120 corridas del verificador, que reproduce a AnyLogic): **E3, apagar apenas se vacía la cola,
  ahorra 18,0 ± 1,8 M$/año (−21,5 %)** a cambio de +1,1 días de espera media. E1 (umbral 45) y E2 (espera máxima
  15 d) bajan la espera pero cuestan 4,8 y 2,9 M$/año más. La plata está en el horno caliente y vacío: en E0 está
  a temperatura el 38,7 % del año y procesa el 29 %.
- **Sensibilidad de costos** (`modelo/sensibilidad_costos.py`, exacta sin volver a simular porque los precios no
  tocan la dinámica): E3 ahorra entre 15,6 y 33,5 M$ en todos los casos. Para anular el ahorro, el desgaste por
  encendido tendría que costar 14,2 M$.
- **Pilotos** (`09-pilotos.md`, `modelo/pilotos.py`): con Welch, el transitorio dura 1 mes (la primera campaña),
  así que los 90 días alcanzan. Con 30 réplicas, los nueve intervalos primarios excluyen el 0, y el costo E3 − E0
  queda con 9,9 % de precisión relativa.
- Primarias: costo relevante, espera media y kg en cola, con Bonferroni (antes el script usaba costo, energía y
  capital, una familia redundante).
- **Paper** LaTeX en `informe/tpi-caser.tex` (+ PDF, 10 páginas). Compila con tectonic
  (`C:\Users\gonza\tools\tectonic`) y con pdfLaTeX + BibTeX en Overleaf. **Planilla**:
  `TPI_Caser_Resultados_Corridas.xlsx` (fórmulas vivas, verificada contra el script). **Guía explicativa para el
  grupo**: [`estudio/tpi-caser/guia-tpi-caser.pdf`](estudio/tpi-caser/guia-tpi-caser.pdf).

**Estado de la entrega (09/11): completa.** Modelo `modelo/CaserHorno.alp` (animación de defensa con escenarios y
velocidad en vivo), paper `informe/tpi-caser.pdf` sin marcas pendientes, planilla `TPI_Caser_Resultados_Corridas.xlsx`,
AnyLogic Cloud https://cloud.anylogic.com/model/e73c3e20-deaf-4a33-b342-e99cd97e57a6 (público, sin código fuente) y
video https://youtu.be/gL6IQnE1T7s. Guion del video y deck en `video/`; guías en `estudio/tpi-caser/`.

Historial: el docente aprobó la propuesta el 27/09 y la especificación (entrega previa) se entregó ese día.
La propuesta se envió el 16/09, el docente respondió con cinco preguntas de fondo (cómo se
modela el horno en AnyLogic, qué datos hay, cuál es la regla actual y las alternativas, cómo se valida, cómo se
diseña el experimento), quedaron respondidas en `05-respuestas-al-docente.md`, y la mayoría de los
`[confirmar]` con la empresa se cerraron el 27/09 en una entrevista con el encargado (son 3 turnos de 8 h,
no uno). Esa entrevista dejó anotado que las ULI que llegan con el horno prendido esperan la próxima
campaña; el registro lo contradecía y el 07/10 el encargado lo corrigió: se cargan igual. El horno no tuvo
una reactivación puntual en 01/2026: opera intermitente desde antes. Los datos del ABM (ventas, presupuestado
contra facturado, lista de precios, seguimiento de ULI, facturas de energía) ya están recibidos y perfilados;
falta el GLP.

### TPI Bonadeo y Estevez — molinetes de Constitución

| | Definición |
|---|---|
| **Integrantes** | Juan Cruz Bonadeo (53533) · Matias Estevez (53528) |
| **Comisión** | 401 |
| **Tema** | Molinetes del vestíbulo Principal de Constitución, Línea C |
| **Estado** | Aprobado por Guillermo Leale el 2026-09-20 |
| **Próximo hito** | Miércoles 2026-09-23: caso definido y modelo inicial en AnyLogic |

El docente pidió definir la línea, la franja horaria, los días y las medidas de rendimiento, y editar el
último envío del formulario con el tema del subte. El caso y el modelo inicial ya están preparados. Como
los integrantes residen en Rosario, no pueden realizar un relevamiento presencial propio en Constitución.
Los parámetros no publicados se propondrán como factores de un análisis de sensibilidad, apoyados en
horarios oficiales del Roca y solicitudes de datos, sujeto a la conformidad del docente. Con la información
actual puede validarse el caudal agregado, pero no la espera ni la cola real.

**Archivos de trabajo:**

- Formulario v2: [`entregables/TPI/subte/formulario-eleccion-tema.md`](entregables/TPI/subte/entregas/2026-09-22-propuesta-tema/formulario-eleccion-tema.md)
- Definición del caso: [`entregables/TPI/subte/docs/01-definicion-del-caso.md`](entregables/TPI/subte/docs/01-definicion-del-caso.md)
- Modelo inicial: [`entregables/TPI/subte/SubteConstitucion.alp`](entregables/TPI/subte/SubteConstitucion.alp)
- Guía del modelo: [`entregables/TPI/subte/docs/02-modelo-anylogic.md`](entregables/TPI/subte/docs/02-modelo-anylogic.md)
- Informe técnico en construcción: [`entregables/TPI/subte/docs/03-informe-tpi.md`](entregables/TPI/subte/docs/03-informe-tpi.md)
- Ficha para la reunión: [`entregables/TPI/subte/entregas/2026-09-23-definicion-caso/TPI_Subte_Definicion_y_Modelo_Inicial.docx`](entregables/TPI/subte/entregas/2026-09-23-definicion-caso/TPI_Subte_Definicion_y_Modelo_Inicial.docx)
- Versión PDF: [`entregables/TPI/subte/entregas/2026-09-23-definicion-caso/TPI_Subte_Definicion_y_Modelo_Inicial.pdf`](entregables/TPI/subte/entregas/2026-09-23-definicion-caso/TPI_Subte_Definicion_y_Modelo_Inicial.pdf)

#### Skills disponibles para trabajar con AnyLogic

Las tres skills están instaladas para Codex en `~/.codex/skills/` y también se conservan las copias
originales de Claude Code. Se verificaron localmente contra AnyLogic 8.9.9 PLE.

| Skill | Uso en el TPI | Instalación local de Codex | Descarga / origen |
|---|---|---|---|
| `anylogic` | Detectar la instalación, inspeccionar y modificar de forma controlada modelos `.alp`/`.alpx`, y comprobar las superficies locales de ejecución o exportación | `~/.codex/skills/anylogic/` | [`jander99/skills`, carpeta `skills/anylogic`](https://github.com/jander99/skills/tree/main/skills/anylogic) |
| `anylogic-help` | Consultar offline la ayuda conceptual y la API Java de AnyLogic; sirve para verificar bloques, propiedades, callbacks y clases de la Pedestrian Library | `~/.codex/skills/anylogic-help/` | [`Jamlet-T/anylogic-help-skill`](https://github.com/Jamlet-T/anylogic-help-skill). El repositorio no incluye la documentación propietaria: hay que copiarla desde la instalación local de AnyLogic y construir los índices |
| `model-reader` | Convertir el XML de un proyecto descomprimido en Markdown semántico, eliminando ruido de IDs y coordenadas | `~/.codex/skills/model-reader/` | [`Jamlet-T/model-reader-skill`](https://github.com/Jamlet-T/model-reader-skill). Actualmente exige la estructura `_alp/Agents/AOC.*.xml`; no interpreta directamente nuestro `SubteConstitucion.alp` monolítico |

En el estado actual del proyecto, `anylogic` y `anylogic-help` son operativas. `model-reader` está instalada
y su ejecutable funciona, pero requiere adaptar el parser o exportar/descomprimir el modelo antes de aplicarla
al TPI.

#### Caso y evidencia

**Línea C, estación Constitución, vestíbulo Principal, días hábiles, franja 07:00–09:30** (pico 08:15–08:45).

| Dataset | Origen | Estado |
|---|---|---|
| Subte — Viajes Molinetes 2026 (ene-jun), **por molinete individual** y ventana de 15 min | [BA Data](https://data.buenosaires.gob.ar/dataset/subte-viajes-molinetes) | ✅ Descargado (45 MB zip → 548 MB CSV) y perfilado, 117 días hábiles |
| Tiempo de servicio del molinete | no existe en ningún dataset | ⏳ medición en campo |
| Estructura de las tandas (arribos del Roca) | el agregado de 15 min la borra | ⏳ medición en campo, o GTFS de Trenes Argentinos |

Perfilado reproducible con [`scripts/sim/sbase-perfil.py`](../../scripts/sim/sbase-perfil.py). Los CSV no se commitean.

**El hallazgo que sostiene el caso**: en el pico cada molinete recibe un pasajero cada 8,5 s contra un tiempo
de validación de 2-3 s, o sea ρ ≈ 0,3. Un modelo analítico M/M/c concluiría que **no hay cola**, y sin embargo
la hay: Constitución es la terminal del Roca y los pasajeros llegan **en tandas**, no distribuidos. Es
congestión transitoria por arribos en lote sobre un sistema subutilizado en promedio — justo donde la fórmula
falla y la simulación es la herramienta correcta. Es el argumento central del trabajo.

Evidencia del perfilado (ene-jun 2026, vestíbulo Principal, n = 117 días hábiles depurados):

| | valor |
|---|---|
| Ventanas de 15 min más cargadas de todo el subte | las **14 primeras** son de Constitución |
| Pico 08:30 | 2.066 pax/15 min (CV 0,24) |
| Franja 07:00–09:30 | 17.482 pax/día hábil |
| Molinetes: instalados / con tráfico real / activos promedio | 28 / 21 / 19,5 |
| Desbalance entre molinetes | Turn14 = 1.485 pax/día vs Turn23 = 129 → factor 11 |
| Vestíbulos | Principal 84,7 % · Plaza 15,3 % |
| Día más cargado | miércoles (2.510 en la ventana 08:30) vs lunes (1.976) |

**Escenarios**: E0 base (~19,5 molinetes) · E1 abrir los 28 · E2 redistribuir al vestíbulo Plaza · E3
validación contactless EMV/QR (la estación ya tiene un molinete así).

**Medidas de rendimiento**: espera en cola (media y **percentil 90**), **proporción con espera > 30 s**,
**tiempo de disipación de la tanda**; secundarias Lq, utilización por molinete y throughput.

**Archivos de trabajo**: [`03-informe-tpi.md`](entregables/TPI/subte/docs/03-informe-tpi.md) contiene el borrador
del informe y [`04-resultados-corridas.xlsx`](entregables/TPI/subte/analisis/04-resultados-corridas.xlsx) registra los
30 pares E0-E1 y calcula el análisis apareado. La planilla está deliberadamente vacía hasta contar con
corridas calibradas. [`05-guion-video.md`](entregables/TPI/subte/entregas/2026-11-11-defensa/05-guion-video.md) organiza una exposición
de 2 min 45 s, con participación de ambos integrantes y un tramo en vivo de AnyLogic.
[`06-checklist-cierre.md`](entregables/TPI/subte/docs/06-checklist-cierre.md) separa lo terminado de los bloqueos
externos y documenta el orden exacto de la salida `CSV_PEATONAL`. La presentación editable
[`TPI_Subte_Presentacion.pptx`](entregables/TPI/subte/entregas/2026-11-11-defensa/TPI_Subte_Presentacion.pptx) sigue el guion en seis
diapositivas y deja explícitos los resultados que todavía no pueden completarse.

**Trampas del dataset, ya detectadas**: el campo de hora cambia de formato según el mes (03 y 04/2026 usan
`HH:MM`, el resto `HH:MM:SS`) y agregar sin normalizar parte cada hora en dos, en silencio; los feriados se
detectan solos por caída del flujo diario bajo el 50 % de la mediana (11 días de 128, todos feriados reales);
`Turn07` registra 3 pasajeros en seis meses y se excluye.

#### Temas descartados por Bonadeo y Estevez

| # | Tema | Por qué se cayó |
|---|---|---|
| 1 | **Ecobici** — rebalanceo Constitución/Retiro–Catalinas/Puerto Madero ([BA Data](https://data.buenosaires.gob.ar/dataset/bicicletas-publicas), 3.559.284 viajes 2024 + GBFS) | Lo tomó otro grupo primero. Estaba descargado y perfilado |
| 2 | **Despacho de emergencias** (San Francisco), [DataSF `nuek-vuh3`](https://data.sfgov.org/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3) | Reserva; no se usó |

Hallazgo de Ecobici que quedó documentado por si sirve: el desbalance **no es anual sino intradiario y se
revierte**. En días hábiles, Constitución pierde ~19,7 bicicletas netas entre 7 y 10 h (sobre 54 anclajes) y
recupera ~15,1 entre 17 y 20 h; Madero Office hace el espejo. Mismo patrón commuter que sostiene el tema del
subte, y sobre la misma estación.

#### Antecedentes: papers leídos (2026-10-05)

Detalle en `entregables/TPI/subte/docs/10-antecedentes.md`. Originales en `fuentes/papers-tpi-subte/`.

| Supuesto | Modelo | Literatura | Fuente |
|---|---|---|---|
| Tiempo de validación | Triangular (1,8; 2,4; 3,5) s, media 2,57 | 2 s (Valparaíso); 2,9-3,5 s (Pekín, NFC < QR); U(3; 5) s (norma china) | Seriani et al. 2025; Wang et al. 2024; Tian et al. 2026 |
| Velocidad | U(1,1; 1,5) m/s | Rango de la literatura 1,1-1,5; calibrado 1,37 m/s | Li et al. 2024 (*Sensors*) |
| Elección de molinete | Desvío más asignados × servicio | Sesgo fuerte por cercanía: 88,2 % al grupo más cercano; un molinete lejano se usa el 0,4 % | Tian 2026; Seriani 2025 |
| Validación | Caudal por ventana contra SBASE | % de uso por molinete, simulado contra observado (±4 %) | Seriani 2025 |

Conclusiones:
- El escenario intermedio está dentro de lo observado y el pesimista cubre servicios de ~3 s.
- La cercanía domina la elección, así que dónde se ubican los molinetes extra de E1 pesa tanto como su cantidad.
- Ningún estudio informa el diámetro del peatón: hay que citarlo aparte o declararlo.
- El antecedente de Nueva York (Zhen et al., WSC 2024) usa arribos Poisson sin oleadas: modelar las oleadas
  del Roca es un aporte del TP.

#### Estado final para la entrega (2026-12-09)

Entrega final: formulario «Presentación final 2026», que vence el 09/12 a las 23:59. Lleva un video de 3:00 como
máximo, sin editar, en Meet, con los dos en cámara y sobre Google Slides, más las diapositivas y el informe en PDF.
Consigna y checklist:
[`entregas/2026-12-09-final/checklist-entrega-final.md`](entregables/TPI/subte/entregas/2026-12-09-final/checklist-entrega-final.md).

- **Modelo de tres accesos.** Con dos bajadas, la gente se trababa en las escaleras y la oleada no llegaba a los
  molinetes: había unas 1000 personas en camino a las 08:15 y casi ninguna en la cola, con un P90 de tránsito de
  766 s. Se agregaron las escaleras fijas del bloque central como tercera bajada de 5,2 m y una elección de boca
  por tiempo estimado. Además, la plaza y el pasillo pasaron a ser un solo espacio, con un pasillo de 8 m
  (supuesto). Resultado: el P90 de tránsito bajó a unos 428 s, el sesgo del caudal pasó de −6,8 % a −3,3 % y cada
  corrida tarda 1 o 2 minutos en vez de unos 10.
- **Producción:** 120 corridas (4 escenarios × 30 días hábiles, semillas 20260923-20260952), en serie, repartidas
  entre la Mac de Juan y el Windows de Matías con cuatro experimentos del mismo modelo. En paralelo no terminaban,
  porque competían por los 4 GB de memoria. Se juntan con `analisis/juntar_corridas.py`.
- **Resultados** (Bonferroni k = 9). Los nueve intervalos quedan enteros bajo cero, y el orden es E13 < E1 < E3.

  | | P90 espera | Espera > 30 s | P90 pico |
  |---|---|---|---|
  | E0 | 25,7 s | 7,9 % | 34,5 s |
  | E1 (22 molinetes) | 14,1 s | 2,1 % | 17,6 s |
  | E3 (validación rápida) | 15,5 s | 3,6 % | 21,9 s |
  | E13 (las dos) | 9,5 s | 0,7 % | 11,4 s |

- **Recomendación:** habilitar ya los 22 molinetes, que no requiere instalar nada y supera a la validación rápida
  sola. Las dos medidas juntas dan el mejor resultado.
- **Entregables:** diapositivas en
  [`TPI_Subte_Final.pptx`](entregables/TPI/subte/entregas/2026-12-09-final/TPI_Subte_Final.pptx), generadas con
  `scripts/sim/subte-final-pptx.js`, y guion de 2:35 en
  [`17-guion-final.md`](entregables/TPI/subte/entregas/2026-12-09-final/17-guion-final.md).

#### Pendientes del TPI de subte

- **Parámetros no observados**: acordar con el docente si se acepta tratarlos mediante rangos y análisis de
  sensibilidad. El grupo reside en Rosario y no puede hacer un relevamiento presencial propio en Constitución.
- **Modelo AnyLogic**: compilación y arranque de `E0` en modo demo verificados en AnyLogic 8.9.9 el
  2026-09-23. La capa espacial de `MainPeatonal` ahora recorre `PedSource → PedService → PedGoTo → PedSink`,
  con salida física, 28 posiciones de molinete y experimentos comparables `PeatonalE0` (20 habilitadas) y
  `PeatonalE1` (28 habilitadas), además de tandas repetidas, P90, proporción sobre 30 s, cohorte pico y
  utilización por puesto. Las verificaciones XML y Java pasan; el 2026-09-24 se compiló y ejecutó la
  extensión en el IDE y ambos escenarios drenaron 480 de 480 peatones. La capa peatonal quedó preparada
  para la franja 07:00-09:30 (`modoFranjaPed`, cierre y métricas a las 09:30, drenaje, cohorte pico,
  conservación), con sus cuatro entradas de campo en `-1` para que no corra sin calibrar. Los 30 pares se
  lanzan con `PeatonalCorridasApareadas` y `cargar_corridas.py` transfiere `corridas_peatonales.csv` a la
  planilla con validaciones. Falta incorporar los rangos aprobados, reemplazar la geometría provisoria por
  el plano y ejecutar en el IDE el piloto `PeatonalCorridasDemo`. Mientras tanto la vista usa un **plano
  hipotético** (vestíbulo 70 × 34 m, 28 molinetes lineales en dos bancos, una cola por molinete). La
  demanda de la franja ya usa el **horario oficial del Roca** (47 trenes hábiles 07:00-09:30; corregido el 05/10, había 4 trenes fantasma de la lanzadera Cañuelas→Ezeiza) y el perfil
  SBASE; quedan pendientes la proporción Roca/calle, la demora de acceso, la duración de descarga y el
  tiempo de servicio.
  E2 cuenta el desvío pero todavía no simula la cola de Plaza.
- ~~**Formulario**: editar el último envío con el tema del subte.~~ Hecho el 2026-09-22: `formulario-eleccion-tema.md`
  reescrito v2 y `TPI_Simulacion_Propuesta_de_Tema.docx` regenerado con ese contenido
  (`scripts/sim/build-tpi-formulario-docx.py`). Falta reenviarlo en el envío real (Classroom/mail al docente).
- Conseguir los horarios oficiales de arribo del Roca a Constitución y solicitar a SBASE/Emova y Trenes
  Argentinos datos de mayor granularidad sobre servicio y arribos.
- **Solicitudes de datos**: correos enviados el 2026-09-23 a SBASE, Emova y Trenes Argentinos. Al 05/10 solo
  respondió Trenes Argentinos (25/09), pidiendo que el pedido entre por TAD. Los dos trámites formales (TAD y
  Ley 104 a SBASE, con los planos primero, como pidió la cátedra) tienen texto listo en
  `entregables/TPI/subte/docs/09-pedidos-de-datos.md`. **Ingresados el 05/10**: Ley 104 n.º 01084412/26 y TAD
  EX-2026-96962531- -APN-DNPAIP#AAIP (SOFSE). Vencen ≈ 27/10; seguimiento en el mail y en el buzón de TAD.
- La validación remota puede contrastar caudales agregados contra SBASE, pero no la espera ni el largo de cola
  reales. No presentar resultados condicionales como mediciones del sistema actual.
- Fechas de entrega y presentación: se publican en Classroom (no están en el enunciado).
- Confirmar si hay que consignar los profesores de la cátedra en la carátula.
- Confirmar si la plantilla LaTeX de las entregas parciales se reutiliza tal cual.
- Los archivos de datos (548 MB) no van al repo — se regeneran con el script y el link del portal.

### Fuentes

- `fuentes/TPI Simulación - Enunciado.md`
- Perfilado de datos propio (2026-07-29), ver anexo de `entregables/TPI/subte/entregas/2026-09-22-propuesta-tema/formulario-eleccion-tema.md`

---


---

## Dudas / pendientes

**Para confirmar con la cátedra:**

- [ ] **Formato del parcial de este año**: ¿a desarrollar (como 2019-2024) o multiple choice (como 2025)? Cambia bastante cómo conviene estudiar.
- [ ] Si el formato es el de 2025, ¿entra material de **AnyLogic** (paradigmas, GIS) y de **LaTeX**? En 2025 sí.
- [ ] **Alcance exacto**: la lista de "qué no entra" de esta wiki sale de una clase pre-examen de un año anterior. Puede haber cambiado.
- [ ] **Protocolo del ejercicio numérico de inventario**: cuántos meses hay que simular y en qué orden se consumen los números aleatorios provistos (ver Unidad 4).
- [ ] ¿Sigue vigente el **régimen de cursado** de 2022 (75% de TPs, 60% de parciales, TP integrador grupal de máximo 3)?

**Huecos del material ingerido:**

- Del apunte de Weitz quedaron **sin transcribir las páginas 1-20, 31-40 y 61-70** del PDF: la transcripción por visión falla sistemáticamente en esos bloques por un filtro del proveedor de la API. **No es una pérdida real de contenido**: p1-20 y p31-40 son el cap. 1 de Law (simulación básica, cola simple, inventario), que el resumen del parcial cubre íntegramente, y p61-70 es el arranque del cap. 9, que cubre `Resumen 1.pdf` de Pagliaro. Si en algún momento hace falta el original textual de esas páginas, se pueden leer directo del PDF.
- `fuentes/teoria-flamini/TeoriaSimulacion_Flamini_PARTE2_2022.pdf` son apuntes manuscritos de probabilidad con muy mala calidad de escaneo; no se transcribieron. El contenido está cubierto por la Unidad 6.
- Los modelos de **AnyLogic** (`fuentes/practica/anylogic/*.alp`) y **Mathematica** (`fuentes/practica/mathematica/*.nb`) están copiados pero **no analizados**. Si el parcial toma AnyLogic, hay que abrirlos.

**Dudas de contenido:**

- La notación $c_i$ en la línea de tiempo de eventos aparece definida en el resumen como $c_i = t_i + D_i + S_i$ (instante en que el cliente $i$ completa su servicio). Confirmado contra el resumen; consistente con el apunte de Flamini, que lo escribe $S_i = C_i - t_i - D_i$.
- El resumen dice que M/M/1 tiene población **finita** — es un error heredado del libro de Weitz (ver Unidad 8). Ya está anotado, pero vale reconfirmarlo si aparece en un multiple choice.

---
---

## Log

- **2026-12-09**: TPI subte, entrega final. El modelo pasa a tener tres accesos al subsuelo y un pasillo de 8 m. Se produjeron 120 corridas (30 días × 4 escenarios) y el análisis final da que las tres alternativas mejoran, con E13 < E1 < E3. Diapositivas y guion finales listos; el informe se actualiza.
- **2026-11-30** (2): TPI subte, carpeta reorganizada. En la raíz queda sólo el modelo y lo que AnyLogic resuelve relativo al `.alp` (`3d/`, `datos/`, el `.dxf` y los `corridas_peatonales*.csv`); el resto pasa a `docs/` (documentación de trabajo), `analisis/` (scripts y planilla), `verificacion/` (verificador), `corridas-descartadas/` y `entregas/<fecha-hito>/`. Índice en `entregables/TPI/subte/README.md`. Rutas corregidas en los scripts, en `scripts/sim/` y en los enlaces; el log anterior conserva las rutas viejas.
- **2026-11-30**: TPI subte, avance del 30/11 (formulario con video ≤ 4 min, caras de los dos). El docente pidió un mínimo de 30 réplicas: hoy hay 6 días × 4 escenarios, así que los resultados pasan a preliminares y faltan 96 corridas (~16 h). Armados el guion `14-guion-avance-30-11.md` (3:07 de texto, ~3:30 con pausas: hecho, falta, consultas), las 8 diapositivas `TPI_Subte_Avance_2026-11-30.pptx` (`scripts/sim/subte-avance-pptx.js`), el documento `TPI_Subte_Avance_2026-11-30.docx` (`scripts/sim/build-tpi-subte-avance-30-11-docx.py`, suma plan y consultas) y los textos del formulario (`15-formulario-avance-30-11.md`).
- **2026-11-11**: TPI subte, documento de estado para el docente (`TPI_Subte_Estado_2026-11-11.docx`, generado con `scripts/sim/build-tpi-subte-estado-docx.py`): foto completa del trabajo (problema, datos, modelo, diseño, verificación, validación, resultados de 6 días, limitaciones y estado de los entregables).
- **2026-11-09**: TPI Caser listo para entregar: paper con encabezado institucional, links de Cloud y YouTube; animación pulida (escenarios en vivo sin reiniciar contadores, montos en miles, PML en escalera); video grabado; guion y deck con logos y fotos del horno.
- **2026-11-09**: TPI subte, guion del video reescrito al modelo actual (E0/E1/E3/E13, E1 = 22, día real, Bonferroni k = 9; 2:32 sin los corchetes). Pendiente para grabar: repetir el piloto con los accesos nuevos, correr las 40 corridas y cargar resultados; la presentación sigue vieja.
- **2026-11-07**: TPI Caser, cierre de la Etapa 1. Pilotos (Welch: transitorio de 1 mes, los 90 días alcanzan;
  30 réplicas alcanzan para decidir), sensibilidad de costos, primarias alineadas (costo, espera y kg en cola),
  planilla de corridas, gráficos, paper LaTeX con los 10 pasos implícitos (borrador completo, faltan correos,
  Cloud y video) y guía explicativa a color para el grupo (`estudio/tpi-caser/`). Resultado: E3 (apagar apenas
  se vacía la cola) ahorra 18 M$/año (−21,5 %) con +1,1 días de espera. Nuevo `scripts/html-to-pdf.js`.
- **2026-11-04**: TPI subte — réplicas con día hábil real (SBASE + llegadas reales del Roca, 75 días), carga Poisson por tren, escenarios E3/E13 (validación EMV/QR), planilla con Bonferroni k = 9 y script de validación; proporción del Roca no identificable con los datos.
- **2026-11-04**: TPs 1.1 a 3, guía visual de defensa en `estudio/defensa-tps/` (html + pdf, mismo formato que la defensa del TPI de IO), armada desde `estudio/repaso-tps.md`.

- **2026-11-03** (2): TPI subte. Revisión del estado antes de la reunión con el docente del 04/11 y guion de demo de 10 min en `entregables/TPI/subte/11-guion-demo-avance.md`. Hallazgos: la planilla de resultados es del 05/10 (demora 106 s) y el modelo cambió el 02/11, así que hay que re-correr; los pasos 7-10 del informe siguen vacíos; E1 figura como 22 en el checklist y como 28 en el guion de video y esta wiki; el aviso del 28/10 pide informe tipo paper y link de AnyLogic Cloud.
- **2026-11-03**: reorganización. `fuentes/Tutoriales/` pasó a `entregables/tutoriales-anylogic/` (era la entrega propia, no material de cátedra); el formulario y la propuesta de tema del TPI, a `entregables/TPI/subte/`; los scripts de SIM, a `scripts/sim/`. Rutas actualizadas.
- **2026-11-03**: limpieza de `fuentes/`: se borraron duplicados exactos (`resumenes/viejos/Resumen Simulación 4.pdf` = `Resumen 4.pdf`; `Resumen Simulación (para rendir).pdf` = `Resumen 2.pdf`, con sus `.md` espejo en `txt/`), `Simulación clase 2 2025.pdf` (igual a la de 2026 salvo el año), el PDF suelto de *The Art of Process-Centric Modeling* (está dentro del `.zip`), el `.md` de `2024-sfm-calibration-yolov5` (era el XML sin convertir) y 5 conversiones vacías en `txt/` (Weitz, Naylor cap. 4 y Flamini parte 1 siguen en sus versiones por páginas; Gordon y Plantilla Inventario quedan sin conversión).
- **2026-11-02**: material del Classroom en `fuentes/classroom-2026/`: diapositivas de teoría, Ross (en castellano y en inglés), *AnyLogic in 3 Days*, *Process-Centric Modeling* y Naylor. Se sumaron:
  - en el Mapa, el alcance oficial del 31/10;
  - en la Unidad 2, los elementos de la simulación;
  - en la Unidad 4, la salida y discusión de Law (§1.5.6);
  - en la Unidad 8, M/G/c y los otros modelos de 13.6;
  - la sección nueva de AnyLogic.

  `estudio/resumen-parcial1.md` se reescribió completo, con 15 figuras generadas por `scripts/sim/sim-figs-parcial1.py`.
- **2026-11-02**: ingerido `fuentes/resumenes/Resumen Simulación 2025 (con preguntas de parcial).docx`, el resumen de alumnos
  2025 con todo lo que entró. Unidad 7: RANDU, Mersenne Twister y los dos tipos de pruebas. Banco: 7 preguntas de
  parcial que no estaban en la foto, y la clave del resumen coincide con la corrección del banco. Resumen del parcial:
  números aleatorios y AnyLogic pasan a "entra".
- **2026-11-02**: parcial 1 en formato multiple choice. Se revisó el parcial 2025 contra las fotos y se armó
  `estudio/banco-preguntas.md` con la clave corregida y justificada: las marcas del alumno fallan en 14 de 32, y la 1.10,
  la 1.13, la 2.11 y la 2.13 son discutibles. El ejercicio 3 queda con dos supuestos explícitos, porque con 5 números no
  cierra. Se sumaron 25 preguntas de práctica del alcance 2026 y el resumen único `estudio/resumen-parcial1.md`. El
  Drive no trajo nada nuevo de SIM.
- **2026-10-28**: TPI, consigna de la entrega final (aviso del docente). Ahora son cinco partes: `.alp`, paper
  con abstract, objetivos, metodología, resultados y conclusiones y los 10 pasos implícitos, planilla de
  corridas, link de AnyLogic Cloud con autores y video. Defensa presencial el 10 y 11/11. Va en una sección
  nueva, delante de la del enunciado original. TPI Caser: estado corregido (seguía en el 07/10, cuando el modelo
  ya se había corrido en el IDE y el GLP y los costos estaban cargados) y lista de pendientes para la entrega.
- **2026-11-02**: TPI subte, paso A del plano: DWG de Trenes Argentinos georreferenciado con OSM
  (`datos/georref_plano_sofse.py`, 13 paragolpes, escala 1,009, residuo rms 0,8 m). OSM muestra que la boca del hall
  baja a un pasillo subterráneo de ~60 m hasta el extremo sur de los andenes de la Línea C: el vestíbulo no está bajo
  el hall y el recorrido desde los paragolpes es de 156-179 m, no 85 m (demora intermedia 181-205 s en vez de 106 s).
  Sostiene el acceso único del Roca y el acceso separado de la calle. Figura `figs/tpi-subte-plano-acceso.png`,
  incorporada al paso 6 del informe; nota en la tabla de parámetros del paso 2. El modelo no se tocó (paso B).
- **2026-10-27** (2): TPI subte, informe LaTeX — capítulos 1 a 7 redactados (introducción y pasos 1 a 6) en
  `entregables/TPI/subte/informe/capitulos/`, con los datos vigentes (E1 = 22, perfil mar-jun de 18.532, escenario
  intermedio) y no los del borrador `03-informe-tpi.md`, que quedó viejo. Nuevos: figura `figs/tpi-subte-perfil-demanda.png`
  (perfil SBASE con los 47 arribos), diagrama conceptual en TikZ, cinco papers, OSM y la nota de SOFSE en
  `referencias.bib`, y la macro `\pendiente{}` en rojo para lo que falta cerrar (respuesta de la cátedra, fecha de
  entrega, caudal por ventana del escenario intermedio, respuesta de SBASE). La validación (paso 6) ya usa la respuesta de
  Trenes Argentinos. Compila con tectonic usando un stub de citas (el biber local no es compatible con el biblatex
  de tectonic); la compilación real sigue siendo Overleaf. Se corrigió `verificar_modelo.py`, que fallaba desde el
  09/10 porque esperaba valores de prueba en `PeatonalFranjaVisualE0/E1`; ahora pasa completo.
- **2026-10-27**: TPI subte, respuesta de Trenes Argentinos al pedido TAD (llegó el 26/10 por correo). Los
  originales están en `entregables/TPI/subte/datos/solicitudes/sofse-2026-10-26/`. Trae el plano DWG de la
  estación (SIENA, sin los accesos de la Línea C), las llegadas reales de cada tren de 07:00 a 09:30 entre marzo
  y junio (76 días hábiles, ≈ 49 trenes por día, atraso con mediana +4 min y p90 +11 min contra el horario) y la
  matriz origen-destino, con la que se estiman ≈ 36.000 pasajeros por día hábil hacia Constitución de 07:00 a
  10:00. No hay estudios de trasbordo. SBASE pidió prórroga (respuesta ≈ 10/11). Primera lectura y propuesta de
  uso en `09-pedidos-de-datos.md`. Todavía no se tocó el modelo.

- **2026-10-20** (2): ingeridas las consignas de los TPs 1.1, 1.2, 2.1 y 2.2 (PDF en `fuentes/tps-2026/`) y la del
  TP 3 (texto pasado por el alumno, `fuentes/tps-2026/SIMULACIÓN_2026_TP3 - consigna.md`). Sección "TPs de
  práctica": lista de lo que cada consigna pedía y el informe no muestra. `estudio/repaso-tps.md` + pdf: resumen
  en criollo y consigna al principio de cada TP, "Ojo (consigna)" con las faltas y la pregunta 13 (Wq por Little).
- **2026-10-20**: TPs de práctica 1.1, 1.2, 2.1, 2.2 y 3 traídos al brain desde `D:\Utn\4° Año\Simulacion`
  (informes entregados + código en `entregables/TP*`; `entregables/TP_Colas` pasó a `entregables/TP3`, con el
  `.alp` final y la bitácora de AnyLogic marcada como superada). Nueva sección "TPs de práctica" y repaso para la
  exposición en `estudio/repaso-tps.md` + pdf. Detectado: el informe del TP 3 dice error < 5 % pero Lq con ρ = 0,75
  da 6,1 %; el +472 de Martingala con capital ∞ es asimetría de la distribución, no esperanza positiva.
- **2026-10-09** (2): TPI, grupo 2 (Casermeiro). Costo en pesos en el modelo (`modelo/agregar_costos.py`):
  luz marginal 102 $/kWh (el promedio de 290 incluía el cargo fijo de potencia, hundido), GLP 130 kg por día
  caliente a 2.250 $/kg, capital al 2 % mensual sobre 4.467 $/kg de producto. Corregido el precio por pieza del
  granel en la lista de precios: se divide por mil (se factura por millar), no por las piezas de la caja; afectaba
  385 códigos. Resultado (motor mínimo, falta confirmar en AnyLogic): E0 cuesta ~84 M$/año, casi todo energía
  (79 M$) y poco capital (4,8 M$). E1 (+4,8 M$) y E2 (+2,9 M$) cuestan más; **E3, apagar enseguida, ahorra
  ~18 M$/año** a cambio de +1,1 días de espera media. El capital parado pesa poco frente a tener el horno caliente.
- **2026-10-09**: TPI, grupo 2 (Casermeiro). Estadística anual de compra de GLP (05/2024-04/2025, litros por mes)
  completa el año sin facturas. Serie 01/2024-08/2026: ≈ 130 kg de GLP por día de horno caliente (± 12, R² 0,92
  trimestral); no hace falta buscar las facturas faltantes.
- **2026-10-09**: TPI subte, reproducción de la producción en Windows (Matías). `PeatonalCorridasApareadas` dio
  60 filas válidas con la misma demanda en las 60 corridas, pero ninguna fila idéntica bit a bit: la capa
  peatonal no es determinística entre máquinas. Las primarias quedan iguales a menos de 0,2 s (P90: D = -9,80
  contra -9,78; P90 pico: -11,17 contra -11,05) y la conclusión no cambia. El CSV quedó en
  `entregables/TPI/subte/verificacion/` y la comparación en `02-modelo-anylogic.md`. Ojo: los experimentos
  `PeatonalFranjaVisualE0`/`E1` siguen con los valores de prueba (servicio 3 s, demora 60 s, descarga 120 s),
  no con el intermedio.
- **2026-10-08**: TPI, grupo 2 (Casermeiro). Recibidas las facturas de GLP (58 cargas, 12/2023-09/2026):
  ≈ 100 kg de propano por día de horno caliente desde 03/2025 (R² 0,86), unos 200.000 $ por día, 25-30 % del costo
  eléctrico de ese día. Faltan facturas de 04-10/2024 y 12/2024-02/2025 (incompatibles con la capacidad de los
  tanques). Residencia en el horno: 30 min, una sola ULI a la vez en la cinta. Corregida la selección de artículos
  (`06-`): códigos de venta llevados a código de fabricación (arandela C6x1 → C6x0, color C110/C130 → C100 y
  C121/C131 → C111) y demanda en millares (estuches convertidos). Entran C1003516 y C1003538 (4.º y 7.º en
  ventas); los 15 cubren el 52 % de los millares. Los artículos con revenido entregan el 27 % de lo pedido, contra
  69 % los de horno solo.
- **2026-10-07** (6): TPI, grupo 2 (Casermeiro). Respuestas del encargado y de la empresa incorporadas al
  modelo de la Etapa 1. Umbral 79 = promedio real de la cola al encender: el "90-100" de las planillas estaba
  inflado por producto retenido sin demanda (el 8 % de las ULI espera más de 30 días a propósito). Los días con
  1-2 ULI cementadas son error de planilla: excluidos, lo que tira la regla "un encendido por prioridad trata
  solo urgentes" (los encendidos cortos reales tratan toda la cola) y baja `pPrioridad` a 0,0054. Regresión de
  energía rehecha sin esos días: 2.303 kWh por encendido, 2.402 por día caliente, R² 0,90. El horno se mantiene
  prendido si se sabe que entra más (48 h); E3 pasa a ser "apagar enseguida". El lavado se apura antes de encender
  por riesgo de oxidación: las llegadas no son del todo exógenas (limitación declarada). Costo del capital 2 %
  mensual y plazo prometido 60 días (para la Etapa 2). Segunda validación: 4 de 6 métricas dentro de tolerancia
  (antes 2), incluida la espera; queda alta la frecuencia de campañas (+15 %). Presentación para el video
  (planta 2D, statechart, gráficos con DataSet propio). Pendientes: GLP, ULI en la cinta a la vez.
- **2026-10-07** (5): TPI, grupo 2 (Casermeiro). Primera validación de la Etapa 1
  (`entregables/TPI/caser/08-validacion-etapa1.md`, script `modelo/validar_etapa1.py`): E0 contra el registro
  del mismo período que las entradas (15 campañas, 1.749 ULI, 9 facturas). Dentro de tolerancia: toneladas
  por mes (−3 %) y duración de campaña (−2 %). Fuera: campañas por mes (+18 %), ULI por campaña (+20 %),
  espera media (−19 %; 7,3 contra 9,0 días) y kWh por mes (−16 %). Causa más probable: el umbral real es más
  alto que el relevado (las campañas largas arrancan con ~99 en cola, ~85-90 descontando el calentamiento).
  No se calibra: se pregunta al encargado. También hay que preguntar por la cola larga de la espera (4,6 %
  de las ULI esperan más de 30 días) y por los encendidos de 1-2 ULI.
- **2026-10-07** (4): TPI, grupo 2 (Casermeiro). **Etapa 1 corrida en AnyLogic.** Primer intento sin
  llegadas: los eventos estaban en modo `occuresOnce` y el motor pisaba el `restart(0)` del inicio; pasados a
  `userControls` (el verificador ahora lo controla). `VerificacionMM1` en el IDE: Lq 1,6146, L 2,3131,
  W 3,3027 h, Wq 2,3053 h, ρ 0,6985 contra 1,6333 / 2,3333 / 3,3333 / 2,3333 / 0,7 de la teoría (≤ 1,2 %),
  iguales al verificador. `CorridasE0E3` (120 corridas) produjo un `corridas_horno.csv` **idéntico byte a
  byte** al del motor mínimo: el IDE ejecuta exactamente la lógica verificada. Primer test apareado (no
  validado todavía): las tres alternativas bajan la espera y el producto en cola y suben el kWh/kg, todas
  significativas. E1 (umbral 45): espera −2,7 días (7,3 → 4,5), kWh/kg +9 %. E2 (espera máx. 15 d):
  −1,0 día, +6 %. E3 (96 h en vacío): −1,7 días, +34 %. Falta ponerle precio a la espera para comparar.
- **2026-10-07** (3): TPI, grupo 2 (Casermeiro). **Etapa 1 del modelo en AnyLogic, construida y verificada
  fuera del IDE** (`entregables/TPI/caser/modelo/`, guía en `07-modelo-anylogic.md`). `CaserHorno.alp`
  (formato 8.9.9): `source → colaHorno (Wait) → horno (Delay, capacidad 1) → sink`, con la lógica del horno
  en funciones Java de `Main` (estados Apagado → Acumulando → Calentando → Procesando → Enfriando) y
  experimentos `Visual`, `VerificacionMM1` y `CorridasE0E3` (4 escenarios × 30 semillas comunes, CSV).
  Decisiones del día, tomadas con Gonzalo: tiempo en vacío de 48 h (el registro muestra huecos de 1-2 días
  dentro de campañas, imposibles si se apagara y recalentara), un encendido por prioridad trata solo las
  urgentes (campañas chicas: encienden con 39 en cola y tratan 5), ciclo de 85 min (lo medido en fines de
  semana, 99 min, queda como sensibilidad) y llegadas de los últimos 12 meses. **El encargado confirmó la
  regla de fin de campaña** ("las cargamos igual"): el horno carga mientras haya cola; cerrado el punto 10
  de `05-` y corregidos §1.2, §3.1, §3.2 de `05-` y §11, §15, §18 de la especificación (PDF regenerado).
  E3 se redefinió como 96 h en vacío, porque la base ya mantiene 48. Llegadas: bootstrap de 52 semanas reales
  de ULI lavadas (lunes a viernes; el 49 % de los días hábiles sin lavado y picos de 10-20 ULI), con
  `pPrioridad` = 17/1.794. `verificar_modelo.py` compila las funciones contra la API instalada y las corre
  en un motor de eventos mínimo: trazas exactas, cupo, prioridad, espera máxima, conservación, números
  aleatorios comunes, FIFO = LIFO y el **M/M/1 degenerado dentro del 0,1 %** (Lq, L, W, Wq, ρ).
  `analizar_corridas.py` hace el t apareado con Bonferroni y compara el CSV de AnyLogic con el del motor
  mínimo, que deben coincidir campo por campo. Primera comparación informal con el registro: espera media
  ≈ 7 días contra 10,2, y ULI por campaña ≈ 100 contra 164; hay que comparar contra el mismo período antes de
  validar. Limitación nueva: el lavado se concentra en días con el horno prendido (68 % de las ULI en el
  58 % de los días hábiles), así que las llegadas no son del todo exógenas.

- **2026-10-07** (2): TPI, grupo 2 (Casermeiro). Segunda pasada antes de arrancar en AnyLogic, con tres
  correcciones a lo que estaba escrito. (1) **El lavado es previo al horno**, no posterior: en el 99,1 % de
  las 11.461 ULI con ambas fechas el lavado es del mismo día o anterior al cementado; el orden real es
  Prensa → Laminado → Lavado → Horno → [Revenido] → Zincado → Fraccionado. Corregidos el diagrama (Fig. 1),
  la especificación, `01-` y `05-`. (2) **Revenido**: lo llevan el 14,7 % de las ULI, casi binario por
  artículo (24 artículos base, todos CASER-Drill, 77-100 %), y esos artículos tienen fill rate de 33 %
  contra 66 % los de horno solo (co-ocurrencia dentro de una familia, no prueba de causa). La propuesta de
  artículos del 27/09 tenía errores en "pasa horno" y "revenido" (se medía solo la hoja 2026 de `Termico`);
  reescrito `06-articulos-seleccionados.md` con el seguimiento como fuente. El revenido pasa de demora
  constante a demora aleatoria con distribución empírica (mediana 5 d, media 11,7, p90 31). (3) **Campañas**
  (39 desde 2024): cola al encender de mediana 77 ULI (confirma el umbral de 70-80), pero las campañas de 7
  días o más tratan una mediana de 186 ULI y apagan con la cola casi vacía, y 17 de 39 son encendidos chicos
  (mediana 5 ULI). Eso respalda la contradicción que ya se había anotado: las ULI que llegan con el horno
  prendido sí se cargan mientras haya cola; el `Hold` con cupo queda en revisión hasta confirmarlo con el
  encargado (punto 10 de `05-`). Corregida la utilización: 31 t/mes en 2024-2025 (42 %) y 20 t/mes en 2026
  (26 %), no 17-25 %. Medidos también los tiempos entre etapas (espera del horno: mediana 4 d, media 10,2,
  p90 26). Actualizados `01-` a `06-`, `EspecificacionModelo_GRUPO_XX.md/.pdf` y la figura.
- **2026-10-07**: TPI, grupo 2 (Casermeiro). Puesta al día antes de arrancar en AnyLogic. Corregido el
  tiempo de ciclo por ULI: 32 min salía de "15 por turno" y daba ~45 ULI/día con 3 turnos; con ~17 ULI/día
  es 1440/17 ≈ 85 min (el registro `Termico 2026` da mediana 18 y media 16 ULI/día en los días intermedios
  de campaña). Aplicados también en `05-` la regla de fin de campaña (`horasEnVacio = 0` + prioridad, en
  lugar de "fin del turno"), un cupo por campaña en el `Hold` (las ULI que llegan con el horno prendido
  esperan la próxima), la baja del E4 y de s/Q en la tabla de artículos; en `01-`, el supuesto de turnos.
  Regenerado el PDF de la especificación. **Contradicción abierta**: las campañas largas del registro
  tratan 118-312 ULI (ene: 312 en 24 días; mar 118, abr 152, jun 194, jul-ago 143), no 70-80, lo que choca
  con "las ULI que llegan durante la campaña no se suman". Además hay 6 encendidos de 1-2 días con 1-12 ULI
  (¿prioridad?). Hay que aclararlo con el encargado antes de programar el `Hold`.
- **2026-10-05** (7): TPI subte, primera producción completa.
  - Corridas: 30 pares E0-E1 con el escenario intermedio, 60 filas válidas, ~7 s por corrida.
  - Arreglos que hicieron falta antes: la cabina y los cierres pasaron a paredes abiertas, porque un peatón
    empujado quedaba encerrado y cortaba el experimento. Las corridas previas quedaron en `corridas-descartadas/`.
  - Resultados de E1 contra E0, con IC Bonferroni (k = 3) lejos de 0:
    - P90 de espera: de 28,3 s a 18,5 s;
    - proporción con espera mayor a 30 s: de 8,5 % a 2,1 %;
    - P90 de la cohorte pico: de 36,7 s a 25,6 s;
    - n* entre 4 y 6.
  - Limitación: las réplicas comparten el perfil medio, así que los IC no reflejan la variación entre días.
  - Planilla cargada; `analisis_corridas.py` nuevo.
- **2026-10-05** (6): TPI subte, ingesta de 5 papers de acceso abierto (`fuentes/papers-tpi-subte/` y su
  texto en `fuentes/txt/papers-tpi-subte/`): Seriani et al. 2025 (molinetes, Valparaíso), Wang et al. 2024
  (PLOS ONE, Pekín), Tian et al. 2026 (Scientific Reports, trasbordo desde ferrocarril), Li et al. 2024
  (Sensors, calibración de fuerza social) y Zhen et al. 2024 (WSC, Nueva York). Escrito
  `10-antecedentes.md` con los aportes, el contraste con los supuestos del modelo y las referencias APA; tabla
  resumen en la sección del TPI.
- **2026-10-05** (5): TPI subte, calibración del escenario intermedio (T3.4). La demora del andén al
  vestíbulo se midió en OpenStreetMap (`datos/medir_acceso_osm.py`): D = 85 m, mediana entre 14 vías (rango
  69-112 m), h = 5 m [SUP], demora intermedia 106 s. Se corrigió la descarga de la §5, que medía solo el
  flujo por puertas y tenía los extremos invertidos para la congestión. Ahora es la caminata por el andén:
  145 s en el intermedio, 110 s en el pesimista y 220 s en el optimista. `PeatonalCorridasApareadas` queda
  con servicio triangular (1,8; 2,4; 3,5) s, descarga de 145 s, demora de 106 s y proporción Roca 0,8.
- **2026-10-05** (4): TPI subte, primer piloto completo que drena. Se encontró la causa del atasco: la
  elección de cola se evaluaba antes de sortear el servicio del pasajero (`eleccionesSinServicio`
  = 100 %), así que la fila no pesaba y todos iban al molinete alineado con la entrada. Corregido con un
  contador propio de asignados por molinete y el servicio de referencia. Resultado de E0 con valores de
  prueba en la franja completa: drena 18.545 de 18.545, espera media 31 s, P90 71 s, los 20 molinetes
  entre 17 % y 52 %, caudal por ventana cercano a SBASE y 4,6 min de cómputo por corrida. Próximo paso:
  calibrar el escenario intermedio (T3.4).
- **2026-10-05**: TPI, grupo 2 (Casermeiro). La empresa aclaró lo de las facturas de electricidad: hasta
  abril/2026 había dos servicios, "Fábrica" (máquinas, luminarias, oficinas) y uno **exclusivo del horno**;
  desde el 01/05/2026 se unificaron. La hipótesis del 28/09 (que el medidor "Horno" alimentaba más equipos)
  era incorrecta, y el argumento de que "no cierra contra la actividad" subestimaba el tiempo caliente del
  horno. Validado contra los registros de producción, 28 meses: kWh del horno ≈ 2.013 + 1.384 × campañas +
  2.445 × días activos, R² = 0,89 → **P_mant ≈ 102 kW** (≈70 % de los 145 kW instalados). El costo por
  encendido (1.384 ± 1.288 kWh) es impreciso pero ~3 errores estándar por debajo del techo teórico de
  5.220 kWh: caso base la estimación, sensibilidad de 0 a 5.220. Campañas contadas con hueco > 3 días: 41
  entre ene/2024 y ago/2026, mediana 10 días, máximo 77. Costo todo incluido 290 $/kWh en mar/2025 contra
  277,7 de la planilla de costos. **Corrección de unidades**: los costos por minuto de esa planilla están
  en USD (145 kW × 0,184151 USD/kWh ÷ 60 = 0,44503 exacto), no en pesos. Actualizados `03-`, `05-` y
  `EspecificacionModelo_GRUPO_XX.md/.pdf`. Pendiente solo el GLP.
- **2026-10-05** (3): TPI subte, auditoría del modelo contra el ejemplo oficial y revisión en paralelo
  (demanda, métricas, experimentos). Corregido y commiteado por partes:
  - la orientación de las colas, que el IDE había pisado en el commit anterior;
  - 4 trenes fantasma del Roca: la lanzadera Cañuelas→Ezeiza 46xx; quedan 47 trenes;
  - el efecto manada en la elección de cola: ahora cuenta a los que van en camino;
  - la espera de quien pasa directo, que incluía ~32 s de caminata (ahora 0);
  - el campo 12, renombrado "tiempo de drenaje final" porque no era la disipación por tanda;
  - la velocidad con generador propio y las semillas mezcladas por flujo, para los números comunes E0/E1;
  - el fin a 17.900 s, por el tope de 5 h de PLE;
  - un CSV propio para `PeatonalFranjaPrueba`;
  - la demora con tope de 1800 s;
  - la cola máxima cortada a las 09:30;
  - el cargador, que rechaza una cohorte pico vacía en producción.

  Nada de esto se corrió todavía en el IDE.
- **2026-10-05** (2): TPI subte, colas de los molinetes. Juan detectó en el IDE que las colas estaban
  giradas. Comparado con el ejemplo oficial *Subway Entrance Hall*: en AnyLogic la cabeza de la cola es el
  **último punto** (flecha hacia el servicio, a 2 m), no el primero. La inversión del 24/09 era incorrecta.
  Las 28 colas usan ahora la geometría del ejemplo (6 m, cabeza a 2 m del molinete), corregidos el
  verificador y `02-modelo-anylogic.md`. La causa del atasco del primer piloto sigue abierta; falta el
  piloto animado `PeatonalFranjaVisualE0` y `PeatonalFranjaPrueba`.
- **2026-10-05**: TPI subte, pedidos de datos. Revisada la bandeja: SBASE y Emova no respondieron los
  correos del 23/09; Trenes Argentinos contestó el 25/09 que el pedido tiene que ir por TAD (id=1001). La
  cátedra aprobó la Pedestrian Library y pidió solicitar los planos. Escrito `09-pedidos-de-datos.md` con el
  estado de cada pedido, el texto para TAD (Trenes Argentinos) y el texto para la Ley 104 vía BA Colaborativa
  (SBASE, que absorbe la parte de Emova). Corrige el "28 identificadores del Principal" del correo: son 22.
  Ingresados ese día: Ley 104 n.º 01084412/26 (área Ministerio de Infraestructura) y TAD
  EX-2026-96962531- -APN-DNPAIP#AAIP (dependencia SOFSE); vencen ≈ 27/10.
- **2026-09-28** (3): TPI, grupo 2 (Casermeiro). Recibidos y aplicados los 5 precios de artículos de alto
  volumen que faltaban en la Lista CASER (agregados a `maestro_lista_caser.csv` con costo índice ×0,335).
  Recibidas y procesadas 64 facturas de electricidad (2024-2026, dos medidores por mes hasta abril/2026,
  combinado después). **Hallazgo a confirmar antes de usarlo**: el medidor "Horno" consume en promedio el
  doble que el de "Fábrica" de forma sostenida durante 29 meses — no cierra contra la actividad real del
  horno relevada en `Termico 2026`. Hipótesis: ese medidor alimentaba más equipos que solo el horno, y la
  caída a "sin uso" en mayo/junio 2026 coincide con la unificación de los dos suministros eléctricos que
  mencionaba el brief original de la familia. No se usa para calibrar el modelo energético hasta aclararlo.
  GLP sigue pendiente (llega 29/09). Actualizados `03-pedido-de-datos.md` y
  `EspecificacionModelo_GRUPO_XX.md/.pdf`.

- **2026-09-28** (2): TPI, grupo 2 (Casermeiro). El grupo tiene 5 integrantes, no solo Gonzalo: Brizio
  Augusto (52479), Casermeiro Gonzalo (52674), Constantini Jeremias, Messina Tiziano, Navos Juan Ignacio
  (los tres últimos sin legajo todavía). Actualizada la carátula de `EspecificacionModelo_GRUPO_XX.md/.pdf`.
  Agregada una aclaración de que la herramienta prevista para la Etapa 2/2 es AnyLogic 8 (Process Modeling
  Library) — no se detalló antes a propósito, para mantener la especificación independiente de la
  herramienta; se aclaró solo a título informativo tras una duda del grupo. Limpiados los marcadores
  internos (✅/🟡) del documento de avance, siguiendo la edición que hizo el grupo en Google Docs; el `.docx`
  no se regeneró para no pisar esa copia, que sigue siendo la de trabajo colaborativo.

- **2026-09-28**: TPI, grupo 2 (Casermeiro). Resuelto el kg por ULI: la empresa confirmó que "Cant. x
  U.L.I." y "P. Pieza" en `Seguimiento TR ulis` están en **millares**, no en piezas sueltas — kg/ULI =
  Cant. x U.L.I. × P. Pieza directo. Sobre 310 artículos: media 143 kg/ULI (mediana 136, rango 5,9-362,5).
  Con el umbral de 75 ULI, una campaña mueve ≈10 t, que reconcilia bien contra los "60-90 t/mes" de
  capacidad instalada del brief inicial (≈17-25% de utilización, consistente con planta subutilizada).
  Actualizados `05-respuestas-al-docente.md` y `EspecificacionModelo_GRUPO_XX.md/.pdf/.docx`.

- **2026-09-27** (4): TPI, grupo 2 (Casermeiro). Aclaradas varias dudas sobre los pendientes: stock
  valorizado y tasa de capital explicados en criollo; corregido el registro ISO del horno a una sola
  pregunta puntual (¿anotan consumo real o lectura de medidor?, ya que "planilla vs. papel" estaba resuelto
  hace rato — es `Termico 2026.xlsx`). Encontrado un problema real al calcular kg por ULI: "Cant. x U.L.I."
  × "P. Pieza" da 0,1-0,2 kg/ULI, que no cierra contra los 60-90 t/mes de capacidad instalada del brief
  inicial — pendiente confirmar si "P. Pieza" está en gramos. **Hallazgo importante para la selección de
  artículos**: los códigos de venta de mayor volumen son mayormente variantes de estuche, y el seguimiento
  de producción está anotado contra el código granel — corregido el cruce (por prefijo de código), de 14 a
  205 de 310 artículos con producción rastreada. Escrito `06-articulos-seleccionados.md` con una propuesta
  de 15 artículos representativos (7 familias, mezcla de volumen y fill rate, un caso sin horno). Pendiente
  de confirmar con la empresa si el nombre de fantasía debe ser distinto de "Caser" (que ya es la marca
  pública) para no exponer la razón social real junto al concurso preventivo.
- **2026-09-27** (3): TPI, grupo 2 (Casermeiro). Entrega previa (Etapa 1/2): armado
  `entregables/TPI/caser/EspecificacionModelo_GRUPO_XX.md` + `.pdf`, cubriendo las 17 secciones de la
  consigna (sistema, problema, límites, entidades, recursos, procesos, colas, variables, parámetros,
  eventos, estados, relaciones, datos de entrada, indicadores, supuestos, preguntas de simulación,
  diagrama) más autoevaluación contra el criterio central de la consigna (interpretado: si el documento
  alcanza para construir el modelo sin preguntar nada más). Empresa presentada con nombre ficticio
  ("Fijamet SRL") por primera vez en un entregable formal. Creados dos diagramas SVG propios (`figs/`):
  flujo del sistema y estados del horno con la corrección de prioridad del 27/09. De paso, arreglado
  `scripts/monografia-pdf.js`, que tenía la ruta de Chrome hardcodeada a macOS y no corría en Windows —
  ahora detecta Chrome/Edge por SO o toma `CHROME_PATH`; y restaurado `node_modules/` con `npm install`
  (faltaba `marked`, aunque estaba en `package.json`).

- **2026-09-27** (2): TPI, grupo 2 (Casermeiro). **El docente aprobó la propuesta** — habilita empezar a
  modelar. Entrevista con el encargado del horno cerró casi todos los `[confirmar]` pendientes, con dos
  correcciones reales al diseño (no solo confirmaciones): (1) las ULI que llegan con el horno prendido
  **no** se suman a la campaña en curso por defecto — se guardan para la próxima, salvo prioridad por
  entrega comprometida (antes se asumía lo contrario); (2) son **3 turnos de 8 h (24 h), ~17 ULI/día**, no
  "15 por turno con un turno diario" — esto además reconcilia el "~1 semana" de campaña completa del brief
  original (4,4 días de proceso + 36h + 48h ≈ 7,9 días). También se corrigió que el horno **no tuvo una
  reactivación puntual en 01/2026** — opera intermitente desde antes; contadas 12 agrupaciones de campañas
  en `Termico 2026` directamente (varias de un solo día, consistente con encendidos por prioridad). Motivo
  de la venta perdida: stock y plazo, confirmado. Se cae el escenario E4 (turno adicional — ya no aplica,
  son 3 turnos). Actualizados `01-`, `02-` y `05-respuestas-al-docente.md`. Pendiente: doc de avance a
  entregar hoy (formato por confirmar), y los 5 precios de artículos de alto volumen sin precio en la Lista
  CASER (aún no llegaron).

- **2026-09-27**: TPI, grupo 2 (Casermeiro). Decisión de alcance: el universo de artículos para elegir los
  10-30 representativos del Tema 1 se restringe a los que tienen precio en la Lista CASER. De los 253
  códigos técnicos sin precio, 224 no vendieron nada en 12 meses (descartados); de los 29 restantes, 5 con
  volumen relevante (778-1.135 u./año) quedan pendientes de precio — el resto (24, volumen chico) se
  descarta también. Actualizado `03-pedido-de-datos.md`.

- **2026-09-25** (2): TPI, grupo 2 (Casermeiro). **Resuelto el pendiente más grande de todos**: listado
  transaccional de ventas (`REPORTE_0000001611.XLS`, "Facturas De Venta", todos los productos, 12 meses).
  Formato de ancho fijo empaquetado en una celda, parseado con regex y filtrado a los 750 artículos CASER
  (`datos-locales/_perfil/facturas_caser_transaccional.csv`): 6.027 facturas, 15.991 líneas CASER, 1.009
  clientes. Validado exacto contra la Estadística Anual (`1603`): mismo código y mes, mismo total, al
  decimal. Con esto se puede calibrar tiempo entre pedidos y tamaño de pedido por artículo — ya no hace
  falta el supuesto de demanda mensual agregada. Actualizados `03-pedido-de-datos.md` y
  `05-respuestas-al-docente.md` §2.1.

- **2026-09-25**: TPI, grupo 2 (Casermeiro). Dos confirmaciones de la empresa que simplifican el diseño del
  Tema 1: (1) **no hay política de stock (s, Q)** — es todo contra pedido por decantación, salvo excepciones
  puntuales a identificar; se cae la rama `SelectOutput`/`Queue pendientes` del modelo, el pedido dispara
  producción directo, y el tiempo de entrega pasa a ser el lead time de punta a punta (consistente con el
  fill rate bajo medido el 24/09). (2) **Unidad de venta aclarada**: código granel = por millar, código de
  estuche = por unidad de estuche — ya codificado en `Tipo de Envase` de la Lista CASER. Se agregó
  `PrecioPorPieza` al cruce (`datos-locales/_perfil/maestro_lista_caser.csv`), comparable entre artículos, y
  se corrigió el índice de costo para calcularse sobre esa base y no sobre el precio de envase crudo.
  Actualizados `01-`, `03-` y `05-respuestas-al-docente.md` (§1.5, §2.1, supuestos, notas internas).

- **2026-09-24** (3): TPI, grupo 2 (Casermeiro). Recibidos y procesados cuatro archivos más del ABM: **Lista
  CASER** (lista de precios con familia comercial real — CASER-Fix/Wall/Drill/Max/Plast/Maq/Rosc — y precio;
  cruzada contra `Codigos y Planos.xlsm`, 286 de 539 códigos matchean, 253 quedan sin precio a confirmar) y
  dos reportes de **presupuestado vs. facturado** (por cliente y por artículo, 12 meses). Hallazgo mayor:
  **fill rate histórico 49-51%**, con ~20% de artículos en entrega cero — resuelve el punto más importante
  que quedaba abierto (demanda no atendida, antes solo salida especulada del modelo, ahora dato real de
  validación). Limitación declarada: no distingue motivo de la pérdida ni corrige censura de fin de período.
  Actualizados `03-pedido-de-datos.md` y `05-respuestas-al-docente.md` (§2.1 y §4.1).
- **2026-09-23**: TPI, grupo Bonadeo + Estevez. Enviados los pedidos de datos por correo a SBASE, Emova y
  Trenes Argentinos. Registrados como pendientes los formularios web oficiales, los comprobantes de trámite
  y el seguimiento de respuestas antes de calibrar el modelo.
- **2026-09-23** (2): TPI, grupo Bonadeo + Estevez. Verificados en AnyLogic 8.9.9 la compilación completa y
  el arranque del escenario E0 en modo demo. El tablero actual queda documentado como interfaz técnica
  provisoria; el siguiente desarrollo es la representación espacial con la Pedestrian Library.
- **2026-09-23** (3): TPI, grupo Bonadeo + Estevez. Agregados al mismo `.alp` una raíz `MainPeatonal`, el
  agente `Pasajero` y el experimento separado `PeatonalDemo`, sin alterar E0-E3. La primera geometría es
  deliberadamente esquemática y usa cuatro servicios visuales. Se incorporaron seis tandas sintéticas,
  cola espacial y métricas de espera media/máxima, cola máxima, Lq y disipación de la última tanda. La
  arquitectura, parámetros, limitaciones y extensiones quedaron documentados en `02-modelo-anylogic.md`;
  las verificaciones XML y Java pasan y resta recompilar esta última extensión en el IDE.
- **2026-09-23** (4): TPI, grupo Bonadeo + Estevez. Extendida la capa peatonal con `PedGoTo` y una línea de
  salida física posterior a los molinetes. La geometría sintética contiene 28 `ServicePoint`; el experimento
  `PeatonalE0` suspende los últimos ocho y `PeatonalE1` habilita los 28, con igual semilla, demanda y tiempo
  de servicio para aislar el efecto de capacidad. Actualizados el verificador y la documentación del futuro
  informe. Validaciones XML y Java aprobadas; resta Build/Run de ambos experimentos en AnyLogic.
- **2026-09-23** (5): TPI, grupo Bonadeo + Estevez. Reorganizadas las vistas `Main` y `MainPeatonal`: los
  elementos técnicos se movieron a columnas fuera del área operativa y se excluyeron de la animación, para
  que no tapen el tablero ni el vestíbulo. También se separaron y abreviaron las etiquetas de molinetes y
  salida. El verificador controla desde ahora esta separación visual.
- **2026-09-23** (6): documentadas e instaladas para Codex las skills `anylogic`, `anylogic-help` y
  `model-reader`, con sus repositorios de origen, rutas locales, usos y restricciones. Las dos primeras se
  probaron contra AnyLogic 8.9.9 PLE; `model-reader` ejecuta correctamente pero requiere proyectos
  descomprimidos `_alp/` y todavía no procesa el `.alp` monolítico del TPI.
- **2026-09-23** (7): completadas en la capa peatonal las medidas P90, proporción con espera mayor a 30 s,
  cohorte 08:15-08:45 y utilización por cada molinete, con callbacks de comienzo y fin de servicio y pruebas
  Java/XML reproducibles. Creado `03-informe-tpi.md`, borrador estructurado por los diez pasos exigidos, sin
  presentar la demo sintética como resultado real. Queda pendiente recargar el modelo abierto en AnyLogic,
  compilar y ejecutar PeatonalE0/E1; la recarga se postergó para no descartar posibles cambios del IDE.
- **2026-09-24**: creada `04-resultados-corridas.xlsx`, plantilla reproducible para los 30 pares E0-E1 con
  semillas comunes. Registra las medidas de cada escenario, calcula `E1 - E0`, medias, desvíos, errores
  estándar e intervalos t; aplica Bonferroni a throughput con drenaje, P90 y proporción sobre 30 s. Se
  verificó el recálculo con datos transitorios y se restituyeron todas las entradas a vacío para no publicar
  resultados sintéticos como evidencia.
- **2026-09-24** (2): creado `05-guion-video.md`, guion de toma única para 2 min 45 s que cubre problema,
  evidencia, modelo, escenarios, ejecución en AnyLogic, resultados y conclusión. Los números y la
  recomendación permanecen como campos pendientes hasta completar las corridas calibradas.
- **2026-09-24** (3): recompilados y ejecutados en AnyLogic 8.9.9 `PeatonalE0` y `PeatonalE1`. La prueba
  detectó que el corte a 600 s dejaba peatones dentro del circuito; se extendió el cierre técnico a 900 s
  y se separaron las métricas al corte del total después del drenaje. Ambos escenarios finalizaron con 480
  generados, 480 procesados y cola cero. El modelo emite además una fila `CSV_PEATONAL` con escenario,
  semilla y métricas para transferir las corridas sin transcripción manual. Los valores de espera siguen
  siendo solo de verificación sintética.
- **2026-09-24** (4): reparada la estructura gráfica de `Main`: el `CurrentLevel` ahora referencia un nivel
  real que contiene el tablero. El modelo vuelve a recargar y compilar sin el error interno `null argument`
  del editor. Se alineó también la salida `CSV_PEATONAL` con las columnas de la planilla, incluido el cero
  explícito de pasajeros desviados en E0-E1.
- **2026-09-24** (5): creado `06-checklist-cierre.md` con la matriz de estado, el circuito de trabajo al
  recibir datos, los controles de cada par de corridas y el mapeo de los 17 campos `CSV_PEATONAL` a la
  planilla. Los pendientes administrativos y los bloqueos de calibración quedan separados del prototipo ya
  verificado.
- **2026-09-24** (6): creada y validada `TPI_Subte_Presentacion.pptx`, presentación editable de seis
  diapositivas alineada con el guion de 2 min 45 s. Incluye el perfil observado, el modelo conceptual, E0-E1,
  marcadores para las corridas calibradas y la regla de conclusión sin anticipar resultados.
- **2026-09-24** (7): TPI subte, capa peatonal preparada para producción. `MainPeatonal` suma un modo
  franja 07:00-09:30 parametrizado (tamaño, intervalo, desfase y servicio en `-1`, bloqueados hasta
  calibrar), corte de métricas a las 09:30, drenaje con cierre automático, control de conservación y
  semilla efectiva `semillaPed`. Las filas se separan en `CSV_PEATONAL`, `CSV_PEATONAL_DEMO` e
  `INCOMPLETO`. Nuevos experimentos `PeatonalCorridasApareadas` (60 corridas = 30 pares, archivo CSV) y
  `PeatonalCorridasDemo`; nuevo `cargar_corridas.py` que valida pares, demanda común y encabezados antes de
  escribir `04-resultados-corridas.xlsx`, cuya dispersión ahora se muestra en %. Build del IDE correcto;
  verificador ampliado. Queda pendiente el piloto demo de la cadena en el IDE.
- **2026-09-24** (8): TPI subte, plano hipotético del vestíbulo. La geometría anterior tenía los 28 puestos
  apilados cada 0,8 m, orientados contra el flujo y con una sola cola. Se reemplazó por un vestíbulo
  inventado de 70 × 34 m con paredes, acceso desde el Roca, boletería, columnas, dos bancos de 14 molinetes
  lineales de 1 m que se atraviesan hacia la zona paga, una cola por molinete y escaleras a andenes. Regla
  de elección de cola (desvío + espera estimada, nunca un molinete suspendido) y espera medida desde la
  entrada a la cola. Aviso visible de plano no oficial. El IDE (actualizado a 8.9.10) carga el modelo sin
  errores; falta Build y piloto visual.
- **2026-09-24** (9): TPI subte, demanda realista de la franja. Descargados los horarios oficiales del
  Roca (vigentes 03/08/2026) a `datos/roca/` y extraídos con script los 50 arribos hábiles a Constitución
  entre 07:00 y 09:30. Cada tren reparte la parte Roca del perfil SBASE de su ventana y su pasaje ingresa
  escalonado (ya no aparecen todos de golpe); se agregó un acceso desde la calle con llegadas Poisson,
  servicio triangular opcional, generadores propios para números aleatorios comunes, control de caudal por
  ventana y el experimento `PeatonalFranjaPrueba` (un par con valores de prueba, filas demo). Se descartó
  la Rail Library: no agrega medidas y obliga a inventar la terminal. Plaza (E2) sigue fuera del alcance.
- **2026-09-24** (10): TPI subte, primer piloto de la franja completa con valores de prueba. E0 generó 17.430
  peatones pero no drenó en 5 h (23 % de utilización con 497 en cola): las colas estaban orientadas al revés
  y el desborde crecía hacia los molinetes. Invertidas las 28 colas; `PeatonalFranjaPrueba` reducida a
  07:00-07:30. Una corrida completa tardó ~43 min: riesgo de cómputo para las 60 corridas de producción.
- **2026-09-24**: TPI, grupo 2 (Casermeiro). Recibidos dos reportes del ABM (estadística anual por artículo/mes
  y estadística de venta por cliente/artículo, grupo 94-96, 12-13 meses) — útiles para ABC y estacionalidad,
  pero **no** son el listado transaccional que necesita el modelo (sin fecha de operación ni precio); sigue
  pendiente pedirlo aparte. La empresa contestó que código/familia/precio salen de una "Lista CASER" separada
  (todavía no enviada) y dio la fórmula de costo estándar: precio de lista × 0,335. Actualizado
  `03-pedido-de-datos.md` con el estado de cada pedido.
- **2026-09-24** (2): TPI, grupo 2 (Casermeiro). Confirmado que el grupo 94-96 es todo el catálogo CASER,
  solo fabricados — no incluye importados (no se tratan térmicamente, quedan fuera del Tema 1 de cualquier
  forma). `1603`/`1604` son entonces el universo completo de artículos relevantes para este tema.
- **2026-09-22** (3): TPI, grupo 2 (Casermeiro). Perfiladas a fondo las 9 planillas reales de producción que
  mandó la oficina técnica (locales, no versionadas — el repo es público — en
  `entregables/TPI/caser/datos-locales/`, gitignoreada). Confirmado con datos que hay **dos hornos
  distintos**: cementación + temple en uno grande (145 kW, con generador endotérmico), revenido aparte en
  uno chico (15 kW), que además no se aplica a todo el catálogo (192 registros completos contra 1032 de
  cementación en 2026). Decisión de alcance: el revenido queda fuera de la cola/lote simulada, tratado como
  demora fija donde aplica. Actualizados `01-`, `02-`, `04-` y `05-respuestas-al-docente.md` con esto. De
  paso, costo energético del horno con cifra real (Master Plan, hoja "Costo de Energía": 0,665 USD/min a plena potencia, 145 kW
  instalados) en vez de estimado, y confirmado el plazo del zincado tercerizado con dos fuentes cruzables
  (`Seguimiento TR ulis` y `ENVASADO 2022`/LATAS).
- **2026-09-22**: TPI, grupo 1 (Bonadeo + Estevez). Regenerado el formulario de propuesta de tema:
  `entregables/TPI/subte/formulario-eleccion-tema.md` v2 (tema del subte) y su `.docx` correspondiente
  (`TPI_Simulacion_Propuesta_de_Tema.docx`), con script nuevo `scripts/sim/build-tpi-formulario-docx.py`
  (mismo estilo que la ficha de reunión de `subte/`). Falta reenviar el formulario en el canal real
  (Classroom/mail).
- **2026-09-22** (2): TPI, grupo Bonadeo + Estevez. Corregida la estrategia de datos para el avance del 23/09:
  el grupo reside en Rosario y no puede realizar la medición de campo prevista en Constitución. Actualizadas
  la definición del caso, la guía del modelo y la ficha Word para declarar la limitación, proponer horarios
  oficiales del Roca y solicitudes de información como fuentes remotas, y tratar tiempos de servicio y tamaños
  de tanda como factores de sensibilidad sujetos a aprobación docente. La espera real no puede validarse con
  el dataset SBASE; solo el caudal agregado.
- **2026-09-20**: TPI, grupo 1 (Bonadeo + Estevez). **Tema aprobado por el docente: molinetes de subte.** Ecobici se cayó porque lo tomó otro grupo. Descargado y perfilado el dataset de SBASE 2026 (ene-jun, por molinete individual cada 15 min): Constitución Línea C se lleva las 14 ventanas más cargadas del sistema, pico de 2.066 pax/15 min a las 08:30 sobre 19,5 molinetes activos de 28 instalados, y 17.482 pax en la franja 07:00-09:30 por día hábil. Hallazgo central: ρ ≈ 0,3 por molinete, o sea que M/M/c diría que no hay cola — la cola existe porque los arribos vienen en tandas desde la terminal del Roca, que es el argumento de por qué el caso necesita simulación. Escrito `entregables/TPI/subte/01-definicion-del-caso.md`, armado el modelo inicial `SubteConstitucion.alp`, creado el Word breve para la reunión del 23/09 y reorganizada la sección TPI para separar este trabajo del caso Casermeiro. Pendiente: medición en campo del tiempo de servicio y de la estructura de tandas, ejecución completa del modelo en el IDE y edición del formulario enviado.
- **2026-09-16** (2): TPI, grupo 2 (Casermeiro). La empresa confirmó que entrega ventas, maestro, OF, compras, stock valorizado, cargas de horno, rechazos, trazabilidad, energía y demanda no atendida (exportación prevista 2026-09-17) y preguntó si se puede estudiar el umbral óptimo de ULI. Datos nuevos del horno: cinta continua, generador de gases endotérmicos, desgaste por encendido, y que con mucha producción convenía dejarlo encendido. Actualizados `01-contexto-empresa.md` (horno), `03-pedido-de-datos.md` (pedido para el Tema 1: datos faltantes, entrevista al encargado, formato de las exportaciones) y `05-respuestas-al-docente.md` (gas y desgaste como costo fijo por encendido y costo por hora caliente).
- **2026-09-16**: TPI, grupo 2 (Casermeiro). El docente respondió la propuesta con cinco preguntas sobre el Tema 1 (horno). Escrito `entregables/TPI/caser/05-respuestas-al-docente.md`: diseño del horno como servidor con preparación y política de encendido por umbral (statechart Apagado → Acumulando → Calentando → Procesando → Enfriando; Queue + Hold + Seize/Delay/Release; disparo por condición al entrar a la cola, espera máxima por timeout), construcción en dos etapas (arribos exógenos → demanda y stock), tabla de datos y método de ajuste, estimación de P_cal/P_mant por regresión sobre facturas, escenarios E0-E3 parametrizados, medida de decisión (costo relevante por kg sujeto a nivel de servicio), validación con tolerancias + Welch + juicio del encargado, experimento Parameters Variation con semilla como parámetro y un `Random` por fuente de aleatoriedad (verificado contra el Big Book de AnyLogic caps. 8 y 15), paired-t con Bonferroni. Sin cambios en las unidades.
- **2026-09-15**: TPI, grupo 2 (Casermeiro). Relevamiento nuevo de la empresa (horno con números: 27 resistencias, 36 h de calentamiento, 48 h de enfriamiento, 70-80 ULI por campaña, 15 ULI por turno; tres proveedores de alambre con precio, plazo y condición de pago; estructura consulta → PV → NV). Se reordenaron las opciones: el horno pasa de tercer tema a tema principal, acoplado a la política de stock. Escrito `entregables/TPI/caser/04-formulario-eleccion-tema.md` con tres temas candidatos, alcance, medidas de salida, validación y supuestos. Descartados del alcance el flujo de caja y el tiempo de supervivencia.
- **2026-09-13**: TPI, grupo 2 (Casermeiro). Creada `entregables/TPI/caser/` con contexto de la empresa, cuatro opciones de estudio mapeadas a bloques y ejemplos oficiales de AnyLogic (verificados en AnyLogic Cloud: Job Shop, Supply Chain, Flexible Manufacturing Supply Chain, Maintenance), y pedido de datos para el ABM. Agregado puntero en la sección TPI.
- **2026-08-25**: ingesta masiva de todo el material de `archivo/`. Se copiaron a `fuentes/` los tres apuntes oficiales de cátedra (Weitz, Naylor cap. 4, Números pseudoaleatorios), la teoría de Flamini, los apuntes extra, los 13 resúmenes viejos, los 6 ejercicios resueltos de práctica, los modelos de AnyLogic y Mathematica, los 5 TPs y **todos los exámenes** (7 parciales, 6 finales, 1 globalizador). Todo convertido a markdown en `fuentes/txt/`, incluyendo la transcripción por visión de los PDFs y fotos escaneados (Weitz 79 pág., Naylor 29 pág., Flamini 24 pág., 7 exámenes en imagen). Wiki **reescrita completa**: de 3 secciones a 10 unidades más un mapa del parcial. Unidades nuevas: 4 (inventarios), 5 (10 pasos, las dos listas), 6 (probabilidad), 7 (generación de números y variables aleatorias), 8 (colas analíticas), 9 (análisis de salidas), 10 (comparación de sistemas). Hallazgos: el resumen del parcial **no cubre** generación de variables aleatorias, análisis de salidas ni comparación de sistemas; las preguntas 8/9/10 se repiten casi textuales en 2022-2023-2024; y el parcial **2025 cambió a multiple choice** con preguntas de AnyLogic y LaTeX.

- **2026-07-31**: armado el entregable en Word (`entregables/TPI/subte/TPI_Simulacion_Propuesta_de_Tema.docx`) reutilizando carátula, estilos, header/footer y logo del informe de RD. Grupo actualizado a Bonadeo + Estevez (sale Casermeiro) y la propuesta reducida a 2 temas (Ecobici y emergencias); molinetes queda como reserva documentada.
- **2026-07-29**: redactado el formulario de elección de tema (`entregables/TPI/subte/formulario-eleccion-tema.md`) con los 3 candidatos: Ecobici (prioritario), despacho de emergencias SF y molinetes de subte. Perfilados y verificados los datasets: Ecobici 2024 (3.559.284 viajes, 395 estaciones) + capacidad por GBFS, y DataSF `nuek-vuh3` (7,39 M registros, muestra semanal). Detectado el desbalance intradiario reversible de Ecobici, que es el fenómeno que justifica el escenario de rebalanceo. Documentadas las limitaciones a declarar (solo viajes exitosos, 9,11% de viajes <1 min, 13,47% origen=destino).
- **2026-07-29**: ingerido el enunciado del TP Integrador (`fuentes/TPI Simulación - Enunciado.md`). Se creó la sección 3 (TPI) con consigna, entregables, causales de recuperatorio, criterios de selección de tema y primera actividad. Pendiente: elegir los 3 temas candidatos.
- **2026-07-08**: ingerido el contenido de la wiki anterior de SIM (construida a partir de `Simulación_clase_2_2026.pdf`, `Simulacion_Intro_Completa.pdf`, `Resumen_de_Simulación.pdf`). Se creó el índice (Unidades 1 y 2) y se desarrollaron ambas unidades. Falta cargar el programa completo de la materia para completar el índice (Unidades 3+).
