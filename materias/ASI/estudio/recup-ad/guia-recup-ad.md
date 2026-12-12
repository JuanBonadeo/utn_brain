# Recuperatorio de la AD — guía

## 1. Qué tomaron el 17/11 y qué esperar el miércoles

> Fuente: el enunciado de la AD del 17/11/2026 reconstruido por alumnos y subido al Drive de la facu (`fuentes/AD/2026-11-17 - Parcial AD (reconstruido por alumnos).txt`). De las preguntas 5 y 6 nadie se acordó.

**Contexto:** Bancorp. **Proyecto:** Plataforma Integral de Employee Experience (EX) y Autogestión.
**Premisa:** *"Dentro del banco ocurre una falla que demora la autenticación de firmas de los empleados. Debido a esa falla los empleados no pueden otorgar préstamos."*

| # | Consigna | Unidad | Qué evalúan de verdad |
|---|---|---|---|
| 1a | Plantear el riesgo, probabilidad, impacto y severidad, **justificando** | U2 Riesgos | Redactar el riesgo como causa → evento → consecuencia y justificar cada número con el contexto |
| 1b | **1 plan de contingencia y 1 de continuidad** | U2 Riesgos | Que no los confundas: contener el daño ≠ seguir operando mientras tanto |
| 2a | Empleado de **implementación y soporte**: 2 **requisitos técnicos** y 2 **competencias duras** | U3 Talento | Que sean del puesto y técnicas; que no metas competencias blandas |
| 2b | **Pregunta hipotética** de entrevista ante un fallo en el despliegue, y **qué analizarías** | U3 Talento | Tipos de pregunta de la entrevista y qué querés observar en el candidato |
| 3a | Si somos un emprendimiento que vende el sistema: **quién lo compra, quién lo usa** y la **propuesta de valor de cada uno** | U6 Canvas | Comprador ≠ usuario (Blank) y propuesta de valor = lo que le resuelve, no la función |
| 3b | **MVP**: qué evaluarías, cómo lo medirías y cómo se fija el **criterio de éxito** | U6 Lean | Hipótesis → métrica → umbral fijado antes → decisión |
| 3c | Antes de implementar más funcionalidades, ¿qué revisarías? ¿consultarías otras cosas? | U6 Lean | Validar antes de construir: resultados del MVP, clientes, pivotar o perseverar |
| 4 | MC: *muchos incidentes iguales → se abre gestión de problemas → se marcan los incidentes como resueltos "porque tienen el mismo objetivo"* | U2 ITIL | Incidente ≠ problema |
| 5–6 | MC (nadie se acuerda) | ? | Ver la lista de candidatos abajo |
| 7 | MC: te dan **AC, PV y EV**; calculás **SV y CV** y decidís si la afirmación es correcta | U5 Valor ganado | Leer bien el signo de SV y CV |

### El patrón

- **Todo sobre un solo proyecto de Bancorp** y una **falla concreta** que te dan hecha. El riesgo de la 1 suele ser esa falla.
- **Tres bloques de desarrollo** (riesgos, talento, emprendimiento) y **multiple choice** con afirmaciones "trampa": una mitad es verdadera y la otra falsa.
- Cambió respecto de lo anunciado en la clase de repaso: **no hubo objetivos (U1) ni adquisiciones**, y entró **valor ganado** en el multiple choice aunque el profe dijo "no necesariamente". Para el recuperatorio **no descartes U1**: en las AD de 2025 siempre estuvo.
- Respuestas **cortas y justificadas**: "una o dos hojas" para todo el examen.

### Qué esperar el miércoles

- **Mismo formato.** Lo más probable es que cambie el proyecto: **Billetera Virtual**, **Omnicanalidad** o **Copiloto IA**. También puede ser el mismo Portal del Empleado con otra falla. Llevá pensados los cuatro (ver `resumen-ad-ejemplos.pdf` y los dos simulacros de esta carpeta).
- **Candidatos para las MC 5 y 6** (lo que se repasó y no salió en desarrollo): eventos vs. incidentes; problemas vs. cambios vs. configuración; contingencia vs. continuidad vs. recuperación; riesgo inherente vs. residual; tipos de control; competencias genéricas vs. específicas; Maslow y retención; reclutamiento interno vs. externo; VAN, TIR y ROI; MVP vs. prototipo; pivot vs. iteración; get, keep y grow; meta vs. objetivo; SMART.

### Cómo repartir la hora

| Bloque | Minutos | Consejo |
|---|---|---|
| 1. Riesgo y planes | 15 | El riesgo en una oración; un renglón de justificación por número; cada plan con 3 o 4 pasos y su disparador |
| 2. Puesto y entrevista | 12 | Nombrá el puesto y el área del organigrama antes de listar |
| 3. Emprendimiento | 18 | Es el que más pesa: tres sub-puntos |
| MC | 8 | En la de valor ganado, escribí la cuenta al margen |
| Releer | 7 | Fijate que cada número tenga su "porque" |

<div style="page-break-before: always"></div>

## 2. Resolución modelo de la AD del 17/11 — Plataforma EX

> Así lo escribiría en el examen. Lo que está en *cursiva* entre corchetes es comentario para vos, no va en la hoja.

### 1a. Riesgo

**Riesgo:** por una falla en el servicio de autenticación de firma digital de la Plataforma EX (saturación o error de integración con el proveedor de certificados), la validación de las firmas de los empleados se demora o no se completa, y los oficiales de negocio y el personal de plataforma **no pueden aprobar ni otorgar préstamos**.

- **Clasificación (SEI):** 2. Fallas de sistemas y tecnología → 2.3 Sistemas → **integración** *[si la premisa dijera "pico de uso", iría en 2.1 Hardware → capacidad]*.
- **Activos involucrados:** el software (servicio de firma de la Plataforma EX), el **servicio de otorgamiento de préstamos**, la información de las solicitudes y las personas que no pueden trabajar.
- **Probabilidad = 3 (moderado).** La plataforma es **nueva** y el servicio de firma depende de una **integración** con el circuito de préstamos y con un proveedor externo de certificados: son puntos de falla que antes no existían. Además el uso tiene **picos** (fin de mes, campañas de préstamos). No le pongo más porque hay monitoreo 24×7 de Operaciones TI [04] y el cambio pasa por pruebas: la capacidad de resistencia es media.
- **Impacto = 4 (mayor).** **Pérdida primaria:** préstamos que no se otorgan en las 45 sucursales, que es **ingreso directo** de Banca Minorista que se pierde, y personal parado. **Pérdida secundaria:** clientes que se van a otro banco, reclamos y golpe a los valores de **Cercanía** y **Agilidad**. No le pongo 5 porque no detiene toda la operación del banco ni hay pérdida de datos ni de dinero: es un problema de **disponibilidad** y se puede volver atrás.
- **Severidad = 3 × 4 = 12 sobre 25 → alta.** Entra entre los primeros riesgos a tratar (Pareto) y se **mitiga**. Ejemplo de mitigación preventiva: pruebas de carga del servicio de firma antes de cada versión y un segundo proveedor de certificados.

### 1b. Plan de contingencia y plan de continuidad

**Plan de contingencia** — actuar apenas se detecta y **limitar el daño**.

- **Disparador:** el monitoreo de [04] alerta que la validación de firmas tarda más de 10 segundos, o la Mesa de Ayuda [06] recibe 3 reclamos de sucursales distintas en 15 minutos.

1. La **Mesa de Ayuda [06]** abre un **incidente mayor** con prioridad alta y avisa a las sucursales: "las firmas de préstamos están demoradas; no reintenten".
2. **[04] y [03]** aíslan la causa. Si vino de una versión nueva, se hace **rollback** a la anterior por **cambio de emergencia**, que autoriza el CIO. Si es el proveedor de certificados, se cortan los reintentos automáticos para no saturarlo más.
3. Las solicitudes de préstamo quedan en estado **"pendiente de firma"** para que no se pierdan ni se dupliquen.
4. El **Coordinador de Soporte Interno** informa el estado cada 30 minutos a la Gerencia de Banca Minorista.

**Plan de continuidad** — que el banco **siga otorgando préstamos** mientras el servicio no vuelve. Se define **antes**, no en el momento.

1. Se habilita el **circuito alternativo de firma**: formulario impreso del préstamo con **firma manuscrita** del oficial y control del **Líder de Operaciones de Sucursal** (doble control).
2. Sólo para préstamos **hasta un monto tope**. Los que lo superan quedan en cola con prioridad para cuando vuelva el servicio.
3. Cada operación se anota en una **planilla de contingencia** y se **regulariza con firma digital** dentro de las 48 h siguientes a la vuelta del servicio. Después la revisa **Auditoría y Cumplimiento**.
4. El circuito alternativo se cierra cuando [04] confirma que el servicio volvió.

*[No lo piden, pero suma una línea: la **recuperación** es volver a operar normalmente y **mejor que antes**. Gestión de problemas busca la causa raíz y propone el cambio que lo evita.]*

### 2a. Requisitos técnicos y competencias duras

**Puesto:** Especialista de Implementación y Soporte de la Plataforma EX · Área [04] Operaciones de TI y Soporte de Aplicaciones · reporta al Coordinador de Sistemas Core.

| | Requisitos técnicos (lo que tiene que **tener**: se ve en el CV) |
|---|---|
| 1 | Título o estudiante avanzado de Ingeniería en Sistemas o afín, con **2 años de experiencia** implementando o dando soporte a aplicaciones web corporativas |
| 2 | **Conocimiento de SQL**, de integración por **APIs REST** e inicio de sesión único (SSO), y de **firma digital y certificados** |

| | Competencias duras (lo que tiene que **saber hacer**: se ve en una prueba técnica) |
|---|---|
| 1 | **Diagnosticar una falla** con logs y métricas de monitoreo, y aislar si la causa está en la aplicación, la base de datos o la integración |
| 2 | **Desplegar y hacer rollback** de una versión siguiendo el procedimiento de gestión de cambios, y documentar la solución en la base de conocimiento |

*[La trampa es poner "comunicación" o "trabajo en equipo": son **blandas** o genéricas. Las duras son técnicas y medibles, y en la cátedra corresponden a las competencias **específicas** del puesto.]*

### 2b. Pregunta hipotética

**Pregunta:** *"Estás desplegando la nueva versión del módulo de firma un viernes a las 19 h. A mitad del despliegue, la validación de firmas empieza a fallar en 10 sucursales y el rollback automático no responde. ¿Qué hacés, en qué orden y a quién le avisás?"*

Es una **pregunta hipotética**: plantea una situación que todavía no vivió y sirve para ver **qué sabe** y **cómo razona**. Analizaría:

1. **Si prioriza restablecer el servicio** antes que buscar la causa o al culpable. Es entender la contingencia.
2. **Si sigue el procedimiento**: plan de vuelta atrás, cambio de emergencia, no tocar producción "a mano" sin autorización.
3. **Si comunica y escala**: avisa a la Mesa de Ayuda y a su coordinador, y pide autorización al CIO si hace falta (escalado jerárquico). No se lo guarda.
4. **Si cierra el ciclo**: registra el incidente, lo documenta en la base de conocimiento y propone analizar la causa raíz.
5. **Cómo reacciona bajo presión**: si se ordena o se desespera.

**Señales de alerta:** "lo arreglo directo en la base", "lo dejo para el lunes" o no nombrar a nadie a quien avisar.

### 3a. Comprador y usuario

**Startup:** vende la plataforma de autogestión del empleado como servicio (SaaS) a otras organizaciones.

| | Quién | Propuesta de valor (qué le resuelve) |
|---|---|---|
| **Cliente que compra** (decide y paga) | **Gerencias de Capital Humano** de bancos y financieras medianas de Santa Fe y Córdoba, con 300 a 2.000 empleados y sucursales | Deja de perseguir firmas en papel y mails: recibos y licencias firmados con validez legal, **trazabilidad para auditoría**, capacitaciones normativas con registro de quién las hizo, e implementación rápida sin desarrollar nada propio |
| **Cliente que lo usa** | **Los empleados** de esas organizaciones (y sus jefes, que aprueban licencias) | Hace sus trámites desde el celular en minutos (recibo, licencia, vacaciones), sin ir a RRHH, y sabe en qué estado está cada pedido |

*[El segmento tiene que estar **acotado** ("bancos" es el mercado, no el segmento). La propuesta de valor no es "tiene firma digital": es lo que ese cliente gana o deja de sufrir. Sale del paso de **descubrimiento** de Blank: "¿quiénes son usuarios y quiénes compradores?".]*

### 3b. MVP

**Qué evaluaría:** las hipótesis más riesgosas. **De valor:** los empleados usan la autogestión y RRHH ahorra tiempo. **De negocio:** el comprador está dispuesto a pagar por empleado y por mes.

**MVP:** piloto de 60 días en una financiera, con sólo dos funciones **reales y funcionando** (no un prototipo): recibo con firma digital y pedido de licencias.

| Hipótesis | Cómo la mido | Criterio de éxito (fijado antes del piloto) |
|---|---|---|
| Los empleados la adoptan | % de empleados que firman el recibo digital en el 2º mes | ≥ 70% |
| RRHH ahorra tiempo | Días promedio para aprobar una licencia, antes y después | De 5 días a menos de 1 |
| Baja la carga de RRHH | Consultas por mail o teléfono a RRHH por mes | −40% |
| El comprador paga | Si firma el contrato pago al terminar el piloto | Sí, al precio propuesto |

**Cómo se llega al criterio de éxito:** se mide la **línea base** antes de empezar (cómo están hoy), se fija un **umbral numérico** que haga viable el modelo (por ejemplo, la adopción mínima para que el precio por empleado cubra los costos) y se acuerda con el cliente piloto. **Se decide antes de ver los resultados**, para no acomodar el número después. Si se cumple, se **persevera**; si no, se **itera** (cambio menor) o se **pivota** (cambio sustantivo: otro segmento u otra forma de cobrar).

### 3c. Antes de agregar funcionalidades

**Revisaría:**

1. **Si el MVP validó las hipótesis**: los resultados contra los criterios de éxito. Si no se validaron, agregar funciones no lo arregla.
2. **Qué se usa y qué no**: datos de uso por función y quejas de la Mesa de Ayuda del cliente.
3. **Si hay ajuste producto-mercado** o hay que pivotar.
4. **Si el modelo económico cierra**: ciclo de venta, costo de conseguir cada cliente (CAC) y precio. Es el paso de **validación** de Blank.
5. **Que la base sea estable y segura antes de crecer**. La falla de firma de la consigna 1 es justo lo que hay que resolver antes de sumar módulos.

**Consultaría:** a los **clientes**, los que compran y los que usan (volver a hablar con ellos es el **desarrollo de clientes**); al equipo técnico, para saber si hay capacidad; a los **socios clave**, como el proveedor de certificados; y a un asesor legal por la normativa laboral y la de firma digital. Las funciones nuevas se priorizan por **valor para el segmento contra costo**, no "porque se pueden hacer".

### 4. Multiple choice — incidentes y problemas

**Falso.** No tienen el mismo objetivo:

- **Gestión de incidentes** busca **restablecer el servicio lo antes posible**. Cada incidente se cierra cuando el usuario vuelve a operar, con la solución o con una **solución temporal**, y se confirma con él.
- **Gestión de problemas** busca la **causa raíz** de muchos incidentes repetidos y **propone** la solución definitiva, que pasa a gestión de cambios. **No la aplica.**

Abrir un problema **no resuelve** los incidentes: quedan **vinculados** al problema y se cierran cuando cada usuario recupera el servicio.

### 7. Multiple choice — valor ganado

| Indicador | Fórmula | Si da > 0 | Si da < 0 |
|---|---|---|---|
| **SV** | EV − PV | **Adelantado**: se hizo más de lo planificado | Atrasado |
| **CV** | EV − AC | **Eficiente**: lo hecho costó menos de lo presupuestado | Sobrecosto |
| SPI | EV / PV | > 1 adelantado | < 1 atrasado |
| CPI | EV / AC | > 1 eficiente | < 1 ineficiente |

**Ejemplo:** PV = 10.000, EV = 12.000, AC = 13.000.

- SV = 12.000 − 10.000 = **+2.000** → adelantado ✔
- CV = 12.000 − 13.000 = **−1.000** → **sobrecosto** ✘

*"Se hacen más tareas de las planificadas, por lo tanto está adelantado, y además hay un uso eficiente de los gastos"* → **falsa**: la primera mitad es cierta y la segunda no.

*[Las trampas: "más tareas que las planificadas" es EV > PV, no AC > PV. "Uso eficiente" es EV > AC. Que se haya **gastado menos que lo planificado** (AC < PV) **no** es eficiencia: puede ser porque se hizo menos.]*

<div style="page-break-before: always"></div>

## 3. Teoría mínima por bloque

### Riesgo — cómo escribirlo

- **Redacción:** *causa → evento → consecuencia.* "Por [causa], ocurre [evento], y eso provoca [consecuencia para el negocio]".
- **Escala de probabilidad:** 1 raro · 2 poco probable · 3 moderado · 4 probable · 5 casi seguro.
- **Escala de impacto:** 1 insignificante · 2 menor · 3 significativo (pérdida momentánea) · 4 mayor (retrasos que afectan objetivos) · 5 severo (puede detener la operación).
- **Severidad = P × I**, de 1 a 25. **Lo que más vale es el "porque" de cada número.**
- **Justificar la probabilidad (FAIR):** qué tan seguido la amenaza entra en contacto con el activo (cada sprint, cada pico, cada día de cobro), si hay alguien a quien le conviene actuar, y qué tan fuertes son los controles actuales.
- **Justificar el impacto:** pérdida **primaria** (plata, productividad, costo de arreglarlo) y **secundaria** (clientes, BCRA, medios). Citá un **valor de Bancorp** afectado.
- **Decí por qué no le pusiste un punto más ni uno menos.** Es lo que distingue una justificación de una opinión.

### Los tres planes

| Plan | Pregunta que responde | Ejemplo con un servidor que se incendia |
|---|---|---|
| **Contingencia** | ¿Qué hago apenas se detecta para **limitar el daño**? | Apagar el fuego con el matafuego, desenchufar el servidor |
| **Continuidad** | ¿Cómo **sigue funcionando** la empresa mientras tanto, aunque sea a mano? | Trabajar en papel, con planillas o con la notebook del gerente durante la semana que tarda la reparación |
| **Recuperación** | ¿Cómo vuelvo a operar normalmente, y **mejor que antes**? | Servidor nuevo y con medidas para que no se repita |

- **Los tres se planifican antes**, no cuando pasa.
- El **control detectivo** es el que **dispara** la contingencia; el **preventivo** baja la probabilidad antes; el **correctivo** arregla lo que pasó.
- Cada plan va con **disparador**, **pasos numerados (3 o 4)**, **responsable** con su área del organigrama y **cuándo termina**.

### Talento — puesto y entrevista

| Concepto | Qué es | Ejemplo para un puesto de soporte |
|---|---|---|
| **Requisito técnico** | Condición de entrada: estudios, conocimientos, experiencia. Se verifica en el CV. Excluyente o no excluyente | SQL, APIs REST, 2 años en soporte de aplicaciones |
| **Competencia dura** | Saber hacer técnico, medible con una prueba | Diagnosticar con logs; desplegar y hacer rollback |
| **Competencia blanda** | Rasgo de la persona | Comunicación, trabajo bajo presión, trabajo en equipo |
| **Genérica / específica** (así lo llama la cátedra) | La **genérica** es de la persona (≈ blanda); la **específica** es del puesto (≈ dura) | "Sepan identificar los dos tipos" |

**Tipos de preguntas de la entrevista** (DIAP U3):

- cerradas;
- de sondeo;
- **hipotéticas**, que sirven para indagar conocimientos ("¿qué harías si…?");
- **provocadoras**, que sirven para evaluar la reacción;
- con respuesta esperada;
- abiertas;
- intencionadas, que **no** son aconsejables.

**Qué analizar en la respuesta a una hipotética:** prioridad (restablecer primero), si respeta el procedimiento, a quién escala, si documenta, y cómo reacciona bajo presión.

### Emprendimiento — Lean

| Concepto | Qué es |
|---|---|
| **Comprador vs. usuario** | El que **decide y paga** no siempre es el que **usa**. Cada uno tiene su propia propuesta de valor. Sale del paso de descubrimiento de Blank |
| **Segmento** | Acotado a lo que podés atender: tipo, tamaño, región. "Bancos" es el mercado |
| **Propuesta de valor** | Lo que le resuelve a ese segmento (frustraciones que alivia, alegrías que crea), no la función del producto |
| **MVP** | El producto más completo que puedo sacar en poco tiempo, **que el cliente usa de verdad**. Da el máximo aprendizaje validado con el mínimo esfuerzo. **No es un prototipo** (el prototipo no funciona) |
| **Tipos de MVP** | Landing page (mide interés) · Mago de Oz (por delante parece automático y por detrás es manual) |
| **Criterio de éxito** | Hipótesis → métrica → **umbral numérico fijado antes**, sobre una línea base → decisión |
| **Pivot vs. iteración** | El pivot es un **cambio sustantivo** del modelo de negocio (segmento, propuesta, forma de cobro); la iteración es un cambio menor. Pivotar no es abandonar la visión |
| **Desarrollo de clientes** | Descubrimiento → validación → creación de clientes → desarrollo de la empresa. Entre los dos primeros se pivota hasta validar |
| **Ajuste producto-mercado** | La propuesta de valor alivia frustraciones y crea alegrías **relevantes** para el cliente |

**Ojo con las métricas de vanidad** *(conocimiento general de Lean Startup, no está en el material de la cátedra)*: descargas, visitas o registros no prueban nada. Medí uso real, retención y disposición a pagar.

### ITIL — lo que suele caer en el multiple choice

| Práctica | Qué hace | La trampa típica |
|---|---|---|
| **Incidentes** | Restablecer el servicio rápido | Que cierra el incidente al abrir un problema: falso |
| **Problemas** | Encontrar la causa raíz de muchos incidentes o eventos | Que **aplica** la solución: falso, la pasa a cambios |
| **Cambios** | Evaluar, priorizar, aprobar o rechazar | Que **implementa**: falso |
| **Configuración** | Implementar y registrar en la **CMDB** | |
| **Eventos** | Monitorear sin que nadie llame | Que lo hace la Mesa de Ayuda: falso, lo hace el SOC o el monitoreo |
| **Solicitud de servicio** | Pedido que no cambia el sistema | Que es un incidente: falso, no hay nada roto |

### U1 y U5, por si vuelven

- **Meta vs. objetivo.** La meta es el horizonte. El objetivo es medible y con plazo. Usá **SMART**: específico, medible, alcanzable, realista y en tiempo.
- **Objetivo de negocio vs. de TI.** El de negocio lo entiende un gerente que no sabe de tecnología: plata, clientes, tiempo. El de TI es técnico: disponibilidad, integración, seguridad.
- **VAN, TIR y ROI.**
  - **VAN > 0** conviene.
  - **TIR > tasa de corte** conviene.
  - El **ROI no considera el valor del dinero en el tiempo**.
