# Recuperatorio de la AD — simulacros

## Simulacro A — Billetera Virtual

> Mismo formato que la AD del 17/11. **Tiempo: 1 hora.** Resolvé sin mirar: la resolución está después del salto de página.

**Contexto: BANCORP S.A. Proyecto: Generación de Billetera Virtual Propia.**

*El día de cobro de sueldos, el servicio de validación biométrica contra RENAPER responde con demoras de varios minutos y los nuevos usuarios no pueden completar el alta en la Billetera. Muchos abandonan el registro.*

1. a) Plantear el riesgo, su probabilidad, su impacto y su severidad, justificando.<br>b) Plantear **1 plan de contingencia** y **1 plan de continuidad**.
2. a) Se busca un **Analista de Seguridad de Canales Digitales** para la Billetera. Definir **2 competencias genéricas** y **2 competencias específicas** del puesto.<br>b) ¿Qué **pregunta provocadora** le harías en la entrevista y qué querés evaluar con ella? ¿En qué se diferencia de una pregunta hipotética?
3. a) Somos un emprendimiento que vende esta billetera "llave en mano" (marca blanca). ¿Quién la compra y quién la usa? ¿Cuál es la propuesta de valor para cada uno?<br>b) Proponé un **MVP**: qué tipo de MVP, qué hipótesis valida, qué medís y cuál es el criterio de éxito.<br>c) El MVP no alcanzó el criterio de éxito. ¿Iterás o pivotás? Justificá con un ejemplo de cada uno.
4. *(V/F)* La gestión de eventos la realiza la Mesa de Ayuda cuando un usuario llama para informar que la app no funciona.
5. *(V/F)* El plan de continuidad se activa una vez que el servicio fue restablecido, para dejarlo funcionando mejor que antes.
6. *(V/F)* Entre dos proyectos, conviene siempre el de mayor ROI, porque el ROI considera el valor del dinero en el tiempo.
7. *(V/F)* Al día 30: PV = 40.000, EV = 34.000, AC = 30.000. "El proyecto está atrasado, pero lo que se hizo costó menos de lo presupuestado".

<div style="page-break-before: always"></div>

### Resolución A

**1a. Riesgo.** Por la **dependencia de un servicio externo** (RENAPER) que no soporta el pico del día de cobro, la validación biométrica se demora y los nuevos usuarios **no pueden completar el alta**: se pierden clientes justo cuando más llegan.

- **SEI:** 4. Eventos externos → 4.4 **Dependencias con servicios** *[la causa está afuera del banco; si fuera nuestra infraestructura la que se satura, sería 2.1 Hardware → capacidad]*.
- **Probabilidad = 4 (probable).** El contacto es **periódico y previsible**: cada día de cobro hay pico, y el banco no controla la capacidad de RENAPER. Los controles propios (colas, reintentos) reducen el daño pero no la ocurrencia.
- **Impacto = 3 (significativo).** **Primaria:** altas perdidas en el día de mayor captación, que es el objetivo central de la Billetera (no bancarizados y jóvenes). **Secundaria:** quejas en redes y mala primera impresión, que afectan los valores de **Inclusión y Accesibilidad** e **Innovación Financiera**. No es 4 ni 5 porque los clientes que ya tienen la cuenta operan normalmente y no hay pérdida de dinero ni de datos: es **pérdida momentánea**.
- **Severidad = 4 × 3 = 12 → alta.** Se mitiga.

**1b. Contingencia** (disparador: el monitoreo de [04] mide que la respuesta de RENAPER supera los 30 segundos, o el abandono del alta pasa del 20% en una hora).

1. [04] activa la **cola de validación**: el alta queda "en proceso" en vez de fallar, y la app muestra "te avisamos cuando tu cuenta esté lista".
2. [03] baja la frecuencia de reintentos automáticos para no empeorar la saturación.
3. La Mesa de Ayuda [06] publica un aviso en la app y deja una respuesta armada en la base de conocimiento.
4. El Coordinador de Infraestructura reclama al proveedor y registra la demora, para medir el SLA.

**Continuidad.** El alta **sigue funcionando** sin la validación biométrica en línea:

1. Se habilita un **alta provisoria** con validación de DNI por foto y prueba de vida diferida, **con límites**: puede recibir dinero y pagar con QR hasta un tope, pero no transferir ni retirar.
2. La validación contra RENAPER se completa en lote de madrugada. Si no pasa, la cuenta se bloquea y se avisa al usuario.
3. Ciberseguridad y Fraude [02] monitorea esas cuentas provisorias, porque son el blanco obvio de un fraude.
4. Se cierra cuando la respuesta de RENAPER vuelve a ser normal durante 2 horas.

**2a. Competencias** (puesto en [02] Ciberseguridad y Prevención del Fraude, reporta al CISO).

| Genéricas (de la persona) | Específicas (del puesto) |
|---|---|
| **Atención al detalle**: detectar un patrón raro en miles de transacciones | **Análisis de fraude en canales digitales**: reglas de detección, phishing, robo de cuentas |
| **Comunicación bajo presión**: explicarle un ataque en curso a alguien que no es técnico | **Autenticación y criptografía móvil**: biometría, tokens, manejo seguro de credenciales en la app |

**2b. Pregunta provocadora:** *"Si el gerente comercial te pide desactivar un control antifraude porque frena las altas el día de cobro, ¿lo hacés?"*

- **Qué evalúo:** la **reacción** y el criterio. Si cede a la presión, si confronta mal, o si propone una salida: escalar al CISO, medir el riesgo, desactivar sólo con un tope y por escrito.
- **Diferencia con la hipotética:** la **hipotética** sirve para indagar **conocimientos** ("¿qué harías si…?"); la **provocadora** sirve para evaluar la **reacción** ante una situación incómoda.

**3a. Comprador y usuario.**

| | Quién | Propuesta de valor |
|---|---|---|
| **Compra** | **Cooperativas de crédito y mutuales** del NOA y NEA con más de 10.000 asociados y sin app propia | Tener billetera con su marca **sin desarrollarla ni mantenerla**; retener a los asociados jóvenes que se van a las fintech; cumplir la normativa del BCRA con una plataforma ya auditada |
| **Usa** | **Los asociados** de esas cooperativas (jóvenes y no bancarizados) | Abrir la cuenta desde el celular en 5 minutos, sin ir a la sucursal, y pagar con QR en cualquier comercio |

**3b. MVP — Mago de Oz.** La app de alta y pago con QR funciona de verdad para los asociados de **una cooperativa**, pero la **validación de identidad la hace a mano** el equipo en horario hábil.

- **Hipótesis:** los asociados se dan de alta y la usan, y la cooperativa paga por asociado activo.
- **Medición** (con criterio de éxito fijado antes):

| Qué mido | Criterio de éxito |
|---|---|
| Altas completas sobre altas iniciadas | ≥ 60% |
| Usuarios que hacen al menos 2 pagos en el mes | ≥ 40% |
| Contrato pago con la cooperativa | Firmado al terminar el piloto |

**3c. ¿Iterar o pivotar?** Depende de **qué hipótesis falló**:

- **Iterar** (cambio menor) si los asociados se registran pero abandonan en el paso de la selfie: se simplifica ese paso y se vuelve a medir.
- **Pivotar** (cambio sustantivo del modelo) si las cooperativas no quieren pagar: por ejemplo, **cambiar de segmento** y venderle a cadenas de comercios del interior que quieren cobrar con QR. Es otro cliente y otra propuesta de valor, con la misma tecnología.

**4. Falso.** Eso es **gestión de incidentes** (alguien llama). La gestión de **eventos** es **monitoreo sin que nadie llame**: pasivo (logs) o activo (alertas), y la hace el SOC [02] o el monitoreo 24×7 de [04], no la Mesa de Ayuda.

**5. Falso.** Eso es **recuperación**. La **continuidad** actúa **mientras** el servicio no está, para que el negocio siga funcionando aunque sea a mano.

**6. Falso.** El ROI **no** considera el valor del dinero en el tiempo; el **VAN** sí. Para comparar proyectos se prefiere el de **mayor VAN**.

**7. Verdadera.** SV = 34.000 − 40.000 = **−6.000** → atrasado ✔. CV = 34.000 − 30.000 = **+4.000** → lo hecho costó menos de lo presupuestado ✔.

<div style="page-break-before: always"></div>

## Simulacro B — Copiloto Operativo con IA

**Contexto: BANCORP S.A. Proyecto: Asistente Interno con IA Generativa (Copiloto Operativo).**

*Un oficial de negocios consulta al Copiloto los requisitos de un préstamo hipotecario y el asistente responde con una circular del BCRA que ya fue reemplazada. El oficial le informa al cliente condiciones que ya no rigen.*

1. a) Plantear el riesgo, su probabilidad, su impacto y su severidad, justificando.<br>b) Plantear **1 plan de contingencia** y **1 plan de continuidad**.
2. a) Se busca un **Curador de la Base de Conocimiento del Copiloto**. Definir **2 requisitos técnicos** y **2 competencias duras**.<br>b) ¿Qué **pregunta hipotética** le harías para evaluar cómo actuaría si un usuario reporta que el Copiloto "inventó" un procedimiento? ¿Qué analizarías de la respuesta?
3. a) Somos un emprendimiento que vende este Copiloto a otras entidades. ¿Quién lo compra y quién lo usa? ¿Cuál es la propuesta de valor para cada uno?<br>b) Si se realiza un MVP, ¿qué evaluarías, cómo lo medirías y cómo se establece el criterio de éxito?<br>c) Antes de implementar más funcionalidades, ¿qué revisarías? ¿Consultarías otras cosas?
4. *(V/F)* La gestión de problemas detecta que el Copiloto responde mal por un error en la carga de documentos y aplica la corrección en producción para no demorar la solución.
5. *(V/F)* Un riesgo residual de severidad baja puede aceptarse sin ningún plan, porque después de aplicar los controles el riesgo queda en cero.
6. *(V/F)* Un MVP es un prototipo no funcional que se le muestra al cliente para validar la idea antes de construir.
7. *(V/F)* Al mes 4: PV = 25.000, EV = 27.500, AC = 22.000. "El proyecto está adelantado y además es eficiente en costos".

<div style="page-break-before: always"></div>

### Resolución B

**1a. Riesgo.** Por una **falla en el proceso de actualización** de la base de conocimiento, el Copiloto responde con normativa **derogada** y el personal informa a los clientes **condiciones que ya no rigen**.

- **SEI:** 3. Fallas de procesos internos → 3.1 Diseño y ejecución → **flujo del proceso / documentación** *[la causa no es el modelo de IA: nadie dio de baja la circular vieja. Si el modelo inventara el dato con la base correcta, sería 2.2 Software]*.
- **Probabilidad = 3 (moderado).** El BCRA emite y reemplaza comunicaciones **todo el tiempo** (contacto periódico), y la carga depende de un proceso nuevo y manual. No es 4 porque las consultas críticas tienen otros controles: el oficial verifica con el área de Créditos antes de firmar.
- **Impacto = 4 (mayor).** **Primaria:** operaciones mal asesoradas que hay que rehacer y reclamos. **Secundaria:** incumplimiento de las normas de **protección del usuario financiero** ante el BCRA, posibles sanciones, y daño a la **Confianza y Solidez** y a la **Integridad**. No es 5 porque no detiene la operación.
- **Severidad = 3 × 4 = 12 → alta.** Se mitiga.

**1b. Contingencia** (disparador: un empleado o un control de Cumplimiento detecta una respuesta con normativa vencida).

1. La Mesa de Ayuda [06] registra el incidente y [03] **retira de la base** el documento vencido de inmediato.
2. Se identifican **todas las consultas** que usaron ese documento (en los logs del Copiloto) y se avisa a esos oficiales.
3. Cumplimiento Normativo contacta a los clientes afectados con la información correcta.
4. Se agrega un aviso visible: "verificá la normativa vigente en temas de crédito hasta nuevo aviso".

**Continuidad.** Mientras se audita la base, las consultas de **normativa crediticia** se responden con el **circuito anterior**: el manual de procedimientos vigente en la intranet y la consulta al área de Gestión de Riesgos. El Copiloto sigue disponible para los temas que no son de normativa. Se cierra cuando Cumplimiento valida la base completa.

**2a.** (puesto en [03] Ingeniería de Software, en coordinación con Cumplimiento Normativo)

| Requisitos técnicos (lo que tiene) | Competencias duras (lo que sabe hacer) |
|---|---|
| Analista de sistemas o afín, con 1 año de experiencia en **gestión documental o de contenidos** | **Versionar y dar de baja documentos** de la base del Copiloto, manteniendo la trazabilidad de qué versión respondió cada consulta |
| Conocimiento de **modelos de lenguaje con búsqueda en documentos (RAG)** y de la **normativa del BCRA** | **Armar y correr pruebas de respuesta**: un set de preguntas con su respuesta correcta para validar el Copiloto después de cada actualización |

**2b. Pregunta hipotética:** *"Un oficial te escribe que el Copiloto le dio un procedimiento de prevención de fraude que no existe en ningún manual. ¿Qué hacés?"*

Analizaría si:

1. **contiene primero**: bloquea o marca esa respuesta antes de investigar;
2. **busca el origen**: un documento mal cargado o una respuesta inventada por el modelo;
3. **escala** a Ciberseguridad y Fraude [02] por el tema y a Cumplimiento;
4. **documenta** y propone que se agregue el caso a las pruebas de respuesta;
5. **comunica** al oficial que reportó.

Es **hipotética** porque sirve para indagar **conocimientos y criterio** ante algo que no pasó.

**3a.**

| | Quién | Propuesta de valor |
|---|---|---|
| **Compra** | **Gerencias de Operaciones o de Cumplimiento** de bancos regionales con más de 20 sucursales | Menos errores operativos y normativos, capacitación más corta para el personal nuevo, y **registro de qué se consultó** para auditoría |
| **Usa** | **Cajeros, oficiales y personal de plataforma** de esas sucursales | La respuesta correcta en segundos, con la fuente citada, sin llamar a Casa Central ni buscar en manuales de 200 páginas |

**3b. MVP.** Copiloto funcionando en **3 sucursales de un banco**, sólo con los **procedimientos de la Mesa de Ayuda y de cajas** (el tema con menos riesgo normativo).

| Hipótesis | Métrica | Criterio de éxito (fijado antes, sobre la línea base) |
|---|---|---|
| El personal lo usa | Consultas por empleado por semana | ≥ 5 |
| Responde bien | % de respuestas correctas en una muestra auditada | ≥ 95% |
| Ahorra trabajo | Llamadas de sucursales a Casa Central por consultas de procedimiento | −30% |
| El banco paga | Si firma el contrato por sucursal | Sí |

**3c.** Revisaría:

1. si se cumplieron los criterios, sobre todo la **precisión**: en un banco, una respuesta mal dada vale más que diez bien dadas;
2. qué temas se consultan más y cuáles no;
3. si el **proceso de actualización** de la base aguanta más documentos, que es la falla de la consigna 1;
4. si el modelo económico cierra.

Consultaría a los **usuarios** y al **comprador**, a **Cumplimiento** (si se puede sumar normativa crediticia), al equipo técnico y al proveedor del modelo de lenguaje (**socio clave**). Recién después se suma normativa crediticia.

**4. Falso.** La gestión de problemas **encuentra la causa y propone la solución, pero no la aplica**. La corrección pasa por **gestión de cambios**, que la evalúa y la aprueba, y la implementa configuración. Si es urgente, va como **cambio de emergencia**, pero igual se aprueba.

**5. Falso.** El riesgo residual **nunca llega a cero**. Aceptar un riesgo deja un residual que **igual necesita planes** de contingencia, continuidad y recuperación.

**6. Falso.** El MVP **es funcional**: es un producto que el cliente **usa de verdad**. El prototipo es el que no funciona.

**7. Verdadera.** SV = 27.500 − 25.000 = **+2.500** → adelantado ✔. CV = 27.500 − 22.000 = **+5.500** → eficiente ✔.

<div style="page-break-before: always"></div>

## Banco de multiple choice — 16 afirmaciones

> Tapá la columna de la derecha. El examen las pone como afirmaciones con una parte cierta y otra falsa: leé **toda** la oración.

| # | Afirmación | V/F y por qué |
|---|---|---|
| 1 | Una solicitud de servicio, como pedir un acceso nuevo, se trata como incidente porque el usuario no puede trabajar | **F.** No hay nada roto: es una **solicitud**, la resuelve la Mesa de Ayuda y no cambia el sistema |
| 2 | La gestión de cambios evalúa, prioriza y aprueba los cambios, pero no los implementa | **V.** Implementa **configuración**, que registra el cambio en la **CMDB** |
| 3 | El escalado jerárquico deriva el incidente a un especialista que sabe más del tema | **F.** Eso es el **funcional**. El **jerárquico** va a quien puede **autorizar** (recursos, cambio de emergencia) |
| 4 | El control detectivo es el que dispara el plan de contingencia | **V.** |
| 5 | El riesgo inherente es el que queda después de aplicar los controles | **F.** Ese es el **residual**. El inherente es antes de las medidas nuevas |
| 6 | Por Pareto, conviene tratar primero el 20% de los riesgos que concentra el 80% de la severidad | **V.** |
| 7 | Si SV > 0 y CV < 0, el proyecto va adelantado y gasta menos de lo previsto | **F.** Adelantado sí, pero **CV < 0 es sobrecosto** |
| 8 | Si AC < PV, el proyecto es eficiente en costos | **F.** La eficiencia se mide con **CV = EV − AC**. Gastar menos que lo planificado puede ser porque se hizo menos |
| 9 | Un proyecto con VAN negativo puede convenir si su TIR es menor que la tasa de corte | **F.** VAN < 0 y TIR < tasa de corte dicen lo mismo: **no conviene** |
| 10 | Las competencias genéricas son propias del puesto, como "administración de bases de datos" | **F.** Esa es **específica**. Las genéricas son de la persona: comunicación, trabajo en equipo |
| 11 | En la pirámide de Maslow, cobrar el sueldo todos los meses corresponde a la necesidad de seguridad | **V.** Pertenencia es "ponerse la camiseta"; prestigio y autorrealización están arriba |
| 12 | El reclutamiento interno es más barato y motiva, pero puede generar celos y dejar un sector sin gente | **V.** |
| 13 | "Bancos de Argentina" es un buen segmento de clientes para una startup de software bancario | **F.** Es el **mercado**. El segmento tiene que estar acotado a lo que podés atender |
| 14 | En la relación con los clientes, "get" puede ser "redes sociales" | **F.** Get, keep y grow son **estrategias**. Las redes son un **canal** |
| 15 | Pivotar es abandonar la idea y empezar un emprendimiento nuevo | **F.** Es un **cambio sustantivo del modelo de negocio** que conserva la visión |
| 16 | El plan de recuperación busca volver a funcionar igual que antes de la falla | **F.** Busca volver **mejor que antes**, con medidas para que no se repita |
