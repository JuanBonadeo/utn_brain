# TPI subte — primer modelo en AnyLogic

**2026-09-20 · preparación para el miércoles 23/09.**

Archivo: [`SubteConstitucion.alp`](../SubteConstitucion.alp), todavía en formato **AnyLogic 8.9.9**. El 2026-09-24 el
IDE local se actualizó a 8.9.10: abre el modelo convirtiéndolo en memoria y deja una copia `*.original.alp`
(ignorada por Git). La migración es deliberada (T1.2 del [plan](07-plan-tpi.md)): se guarda una vez desde el
IDE, se commitea el formato nuevo y se corre el verificador, que ya admite ambos formatos. Matías debe instalar
exactamente 8.9.10.
Implementa el circuito y los escenarios de la [definición del caso](01-definicion-del-caso.md).
Es un **prototipo sin calibrar**: los parámetros de campo permanecen en `-1`.
El modo de demostración usa valores sintéticos explícitos; sus salidas no son resultados del TPI.

## 1. Abrir y ejecutar

**Protocolo con el IDE (T1.1).** El `.alp` tiene un solo escritor por vez:

1. Antes de abrir AnyLogic: `git status` limpio para el `.alp` (commit si hay cambios). Si existe
   `SubteConstitucion.alp.autosave`, renombrarlo a `SubteConstitucion.alp.autosave.bak` (ignorado por Git).
2. Con el IDE abierto nadie edita el `.alp` desde afuera, ni Claude ni scripts. Claude edita el XML solo con
   el IDE cerrado.
3. Si el IDE ofrece restaurar un autosave, responder **No**, salvo que el cambio perdido sea propio y reciente.
4. Al cerrar: `git diff --stat` del `.alp`, `python3 materias/SIM/entregables/TPI/subte/verificacion/verificar_modelo.py` y
   commit con mensaje. Si el diff es inesperado, `git restore` y avisar.
5. Los CSV de corridas se renombran con fecha antes de relanzar: el experimento agrega filas al final.

Capa lógica (`Main`):

1. Abrir el `.alp` en AnyLogic 8.9.9 o posterior.
2. En el árbol del proyecto, abrir `Main`: contiene los siete bloques, los parámetros y las funciones.
3. Ejecutar uno de los experimentos `E0`, `E1`, `E2` o `E3`. Cada experimento fija `escenario`;
   los demás parámetros heredan sus valores de `Main`, salvo que se sobrescriban en el experimento.
4. Mantener `modoDemo = true` para verificar inicialmente el circuito. Abrir la consola: al inicio
   imprime **DEMO SINTETICA - NO CALIBRADA** y al terminar imprime las medidas de la réplica.
5. Para cargar mediciones, completar los parámetros de la tabla siguiente y cambiar `modoDemo` a
   `false`. Si falta un dato necesario, la inicialización lanza un error explicativo.

**Verificación realizada:** XML, referencias de escenarios e identificadores; compilación de las
funciones Java contra la API instalada de AnyLogic (8.9.10 desde el 2026-09-24); pruebas de lógica con trazas
controladas.
**Verificado en el IDE el 2026-09-23:** el `.alp` completo compila correctamente en AnyLogic 8.9.9 y el
experimento `E0` inicia en modo demo, mostrando el aviso `DEMO SINTETICA - NO CALIBRADA E0`. La interfaz
actual es un tablero técnico provisorio; todavía no representa la geometría de la estación ni el movimiento
espacial de peatones.

Para repetir las verificaciones realizadas, desde la raíz del repositorio:

```sh
python3 materias/SIM/entregables/TPI/subte/verificacion/verificar_modelo.py
```

El verificador usa el JDK y las bibliotecas de `/Applications/AnyLogic 8 PLE.app`; no modifica el modelo.

## 2. Circuito y unidades

```mermaid
flowchart LR
    T[Evento: próxima tanda] -. "inject(n)" .-> S[Source]
    S --> Q[Queue FIFO]
    Q --> Z[Seize: 1 molinete]
    Z --> D[Delay: servicio en segundos]
    D --> R[Release]
    R --> K[Sink]
    P[ResourcePool: molinetes estáticos] -.-> Z
    R -. "libera recurso" .-> P
```

Un agente representa **un pasajero**. `source` está en modo **Calls of inject() function**:
`proximaTanda` genera simultáneamente los pasajeros de una tanda mediante `source.inject(n)` y
programa la siguiente. No se usa una tasa Poisson individual ni se trata una tanda como un solo agente.

La unidad de tiempo del modelo es el **segundo**. `t = 0` representa las 07:00;
el pico 08:15–08:45 corresponde a `[4500, 6300)` y las 09:30 a `t = 9000`.
La primera tanda aparece en `primeraTandaSeg`, inicialmente cero.

`queue` es FIFO, sin abandono y de capacidad máxima. `seize` toma una unidad de `molinetes`;
su cola interna tiene capacidad **1**. Por eso la espera se registra desde `queue.onEnter` hasta
`seize.onSeizeUnit`, incluyendo ambas colas. La cola total se mantiene con `nEsperando`.
`delay` tiene capacidad máxima: la concurrencia la limita el ResourcePool, no otro servidor oculto.
`release` devuelve el recurso antes de destruir al pasajero en `sink`.

## 3. Parámetros expuestos

| Parámetro de Main | Inicial | Interpretación |
|---|---:|---|
| `escenario` | 0 | E0=0, E1=1, E2=2, E3=3; lo fija cada experimento |
| `modoDemo` | `true` | Usa valores sintéticos para revisar el funcionamiento |
| `molinetesBase` | 20 | Aproximación entera provisional; contrastar también 19 |
| `molinetesE1` | 22 | E1: todos los IDs del vestíbulo Principal en SBASE 2026 (decisión D1, provisoria) |
| `fraccionDesvioE2` | 0,15 | Fracción del flujo originalmente dirigido a Principal que se desvía; decisión de prueba |
| `servicioSUBESeg` | **-1** | **Completar en campo**: duración de servicio SUBE, segundos |
| `servicioEMVSeg` | **-1** | **Completar en campo**: duración EMV/QR, requerida en E3 |
| `tamanoTanda` | **-1** | **Completar en campo**: pasajeros por tanda a la intensidad de referencia |
| `intervaloTandaSeg` | **-1** | **Completar en campo**: intervalo entre tandas, segundos |
| `primeraTandaSeg` | 0 | Desfase de la primera tanda desde las 07:00 |
| `usarPerfilSBASE` | `true` | Modula el tamaño de las tandas con el perfil de diez ventanas |
| `perfil15min` | Diez medias mar-jun 2026 | `{1544,1681,1804,1986,1873,2214,2148,1862,1700,1721}` |
| `semilla` | 1 | Semilla del generador independiente usado para el desvío E2 |
| `horizonteSeg` | 9000 | Corte de arribos; para pruebas puede reducirse, hasta un máximo de 9000 |

En modo demo se usan **300 pasajeros por tanda de referencia, 150 s entre tandas, 3 s de servicio
SUBE y 2,5 s EMV/QR**. Son datos artificiales para ejercitar los bloques; no estimaciones ni mediciones.
Se ignoran los cuatro campos pendientes mientras `modoDemo` sea verdadero.

Con `usarPerfilSBASE = true`, en cada arribo:

```text
ventana = floor(t / 900)
tamaño generado = round(tamanoTanda × perfil15min[ventana] / 1853,2)
```

`1853,2 = 18532 / 10` es la intensidad de referencia del día hábil: la media de las diez ventanas en los 80
días hábiles útiles de marzo a junio de 2026 (decisión D3; ver `scripts/sbase-perfil.py --desde 2026-03
--hasta 2026-06`). Hasta el 2026-09-24 se usaba la media de enero a junio (17.482, 117 días), que incluía las
vacaciones. El intervalo entre tandas sigue
siendo `intervaloTandaSeg`. **El perfil aporta la forma temporal, no impone 18.532 arribos exactos**:
el total depende del tamaño, intervalo, desfase y redondeo. Compararlo con el total observado es un
control de calibración. Si se mide una tanda solo en el pico, convertir su tamaño a la intensidad de
referencia antes de cargarlo, o desactivar el perfil para pruebas de una intensidad constante.

Los conteos SBASE son **validaciones**, no arribos observados. Usarlos para modular demanda es un
supuesto provisional, sujeto a verificar colas iniciales y censura por capacidad en campo.

Esta versión utiliza **duraciones e intervalos constantes** y tamaños modulados por ventana.
No se eligió una distribución estadística sin datos. Los puntos a extender tras medir son
`servicioSeg()`, `intervaloSeg()` y `tamanoActual()`: allí se incorporarán muestras empíricas o
distribuciones ajustadas. Repetir E0/E1/E3 con distintas semillas hoy da los mismos resultados;
todavía no corresponde realizar el test de medias del TPI.

## 4. E0–E3

| Experimento | Capacidad | Servicio | Desvío |
|---|---|---|---|
| E0 | `molinetesBase` | SUBE | 0 |
| E1 | `molinetesE1` | SUBE | 0 |
| E2 | `molinetesBase` | SUBE | `fraccionDesvioE2` |
| E3 | `molinetesBase` | EMV/QR | 0 |

**Alcance del informe (decisión D5).** Solo E0 y E1 se evalúan con corridas de producción, en la capa
peatonal. E2 y E3 quedan implementados en esta capa lógica como extensiones, sin resultados, y se presentan
como trabajo futuro: E2 exige un segundo circuito para Plaza sin datos de geometría, y E3 no tiene un tiempo
de validación EMV/QR citable (el único molinete EMV/QR está en Plaza).

**E0:** 19,5 es un promedio de molinetes con tráfico por ventana, no una capacidad fraccionaria.
La aproximación de 20 permite iniciar el modelo. Se debe verificar la disponibilidad y habilitación
real, y luego decidir entre capacidad constante o un horario de habilitaciones. La cola común y los
servidores intercambiables todavía no reproducen el reparto observado Turn14/Turn23.

**E1:** 22 = todos los identificadores de molinete del vestíbulo Principal en SBASE 2026 (Turn07 y
Turn09-Turn29; Turn07 casi sin uso). Los "28 instalados" de la definición original eran el total de la
estación, con los 8 de Plaza. Es la decisión D1, provisoria hasta el aval de la cátedra. El modelo no convierte
automáticamente identificadores registrados en capacidad operativa: que los 22 estén habilitables es un supuesto.

**E2:** antes de inyectar la tanda en Principal, se decide el desvío de cada pasajero con una Bernoulli.
Los desviados se cuentan en `nDesviados`; no entran en el circuito ni se computan como atendidos.
El 15 % inicial es una decisión de prueba, **no** el 15,3 % de participación histórica de Plaza.
Se consume un número aleatorio por pasajero en todos los escenarios, usando `semilla`.

Así se mide el alivio de **Principal**, bajo el supuesto de que Plaza acepta el flujo desviado. No se
modelan todavía el flujo propio, capacidad, caminata ni cola de Plaza. Por tanto, la espera de Principal
en E2 **no permite recomendar una mejora para todos los pasajeros de la estación**. Para esa comparación
se necesitará un segundo circuito para Plaza y medidas sobre la población completa.

**E3:** sustituye el servicio de todos los servidores por el parámetro EMV/QR y mantiene la capacidad
base. Es una hipótesis de conversión completa; no reproduce una mezcla de medios de pago ni implica
que contactless sea necesariamente más rápido. Una mezcla requiere medir su participación y asignar
el tipo de servicio por pasajero.

## 5. Salidas, corte y drenaje

Se generan arribos únicamente en `[0, 9000)`. A las 09:30 se fija el estado al cierre y se sigue
procesando hasta que sale el último pasajero de Principal. El modelo finaliza mediante
`getEngine().finish()`; el tiempo final muy grande del experimento es solo un límite técnico.

La consola imprime `resumen()` al finalizar. Las variables quedan disponibles en `Main`:

| Salida | Definición |
|---|---|
| `esperaMediaSeg`, `p90Seg`, `propMas30` | Cohorte de pasajeros ingresados a Principal dentro de la franja, con espera completa incluso si termina después de las 09:30 |
| `esperas` | Lista sin truncamiento de las esperas individuales; P90 usa rango más próximo: `ceil(0,9 n)` |
| `Lq` | Integral de la cola total dividida por 9000; excluye el período de drenaje |
| `qMax` | Máximo de pasajeros que deben esperar; descuenta lugares disponibles para transferencias instantáneas |
| `utilizacion` | Segundos ocupados en la franja / (9000 × capacidad) |
| `ocupacionPorUnidad` | Segundos ocupados de cada molinete dentro de la franja, incluyendo unidades nunca usadas |
| `desvioUtilizacionMolinetes` | Desvío poblacional de las utilizaciones individuales, al finalizar el drenaje |
| `procesadosFranja` | Pasajeros que salen antes de `t = 9000`; salida exactamente a las 09:30 queda fuera |
| `procesadosConDrenaje` | Pasajeros atendidos de toda la cohorte de Principal |
| `pendientes0930`, `cola0930` | Cohorte pendiente y cola al cierre, respectivamente |
| `disipaciones` | Para cada tanda con al menos un pasajero en Principal, tiempo hasta la siguiente cola total vacía |

Las tandas superpuestas comparten el siguiente instante de vaciado, cada una medida desde su arribo.
Si toda la tanda obtiene servicio inmediatamente, la disipación es cero. Se comprueba el vaciado en un
evento diferido `0,000001 s`, para evitar cierres falsos durante las transferencias de un mismo instante;
la duración se calcula con el instante del último cambio real de cola. La disipación significa **fin
de la espera**, no salida del último pasajero de la tanda.

La espera se mide en `onSeizeUnit`, y la ocupación termina en `onReleaseUnit`. Las áreas se actualizan
antes de cada cambio y se recortan al horizonte. Al terminar se exige:

```text
nGenerados = nDesviados + nProcesados
nProcesados = nPrincipal
```

No se interpretan pasajeros desviados como perdidos ni se omiten los pendientes a las 09:30.
La cola inicial es vacía, un supuesto pendiente de verificar a las 07:00; no se aplicó un calentamiento
arbitrario a este sistema de horizonte finito. La cohorte del pico `[4500, 6300)` se reporta por separado
(`nPico`, `percentil90Pico`).

## 6. Verificación y estrategia de calibración remota

El verificador reproduce una tanda de **5 pasajeros, 2 molinetes y servicio de 3 s** mediante trazas
explícitas: esperas `0, 0, 3, 3, 6`, media **2,4 s**, P90 **6 s**, cola máxima **3**, área de cola
**12 pasajero·s**, ocupación **15 molinete·s** y disipación **6 s**. Comprueba también el bloqueo por
parámetros faltantes, E0–E3, conservación y un servicio que cruza las 09:30. No es una simulación
alternativa al motor AnyLogic.

En la primera ejecución del IDE, verificar esa misma tanda (`modoDemo=false`, perfil desactivado,
`tamanoTanda=5`, `intervaloTandaSeg=150`, `servicioSUBESeg=3`, `molinetesBase=2`, `horizonteSeg=10`).
Después ejecutar los cuatro demos completos. Estos checks están verificados en el harness Java del verificador;
en el IDE solo se comprobó que `E0` arranca.

El grupo reside en Rosario y no puede realizar una medición presencial propia en Constitución. Para avanzar
sin presentar supuestos como observaciones:

- usar horarios oficiales del Ferrocarril Roca para aproximar los intervalos entre oleadas;
- solicitar a SBASE/Emova y Trenes Argentinos datos operativos de mayor granularidad;
- tratar los tiempos de servicio, tamaños de tanda y proporción de transferencia como factores
  experimentales dentro de rangos explícitos, sujetos a la conformidad del docente;
- validar el caudal agregado contra ventanas SBASE no usadas para parametrizar el modelo, dejando claro
  que el dataset disponible no permite validar la espera ni la cola real;
- Incorporar semillas independientes por fuente aleatoria y entradas comunes por réplica entre
  escenarios antes de calcular diferencias apareadas e intervalos de confianza.

## 7. Etapa peatonal incremental

El archivo incorpora una segunda raíz, `MainPeatonal`, cinco experimentos espaciales de simulación
(`PeatonalDemo`, `PeatonalE0`, `PeatonalE1`, `PeatonalFranjaVisualE0` y `PeatonalFranjaVisualE1`) y tres de
variación de parámetros (`PeatonalCorridasDemo`, `PeatonalCorridasApareadas` y `PeatonalFranjaPrueba`, ver
más abajo). Esta capa se mantiene separada de `Main` para conservar como referencia el
modelo lógico ya verificado y evitar que un error gráfico altere las métricas E0-E3. El tipo de agente
espacial es `Pasajero`.

```mermaid
flowchart LR
    E[Evento proximaTandaPed] -. "inject(n)" .-> PS[PedSource]
    PS --> SV[PedService: molinetes]
    SV --> GT[PedGoTo: salida física]
    GT --> SK[PedSink]
    M[ServiceWithLine: 28 molinetes lineales] -.-> SV
    TL[TargetLine: salidaPeatonal] -.-> GT
```

`PedSource` crea tandas completas sobre la línea de acceso desde el hall del Ferrocarril Roca. Los peatones
se desplazan hasta `PedService`, eligen uno de los molinetes habilitados y esperan en la cola de ese
molinete. Después de validar, `PedGoTo` los conduce hasta
`salidaPeatonal`, al otro lado de los molinetes; recién allí `PedSink` los elimina del sistema. Así no se
cuenta como salida a quien sólo terminó el servicio. La velocidad confortable se genera entre 1,1 y 1,5
m/s y el diámetro se fijó en 0,5 m únicamente para comprobar la dinámica peatonal.

### Parámetros sintéticos de la demostración

| Parámetro | Valor inicial | Uso |
|---|---:|---|
| `tamanoTandaDemo` | 80 pasajeros | Fuerza una cola visible |
| `intervaloTandaDemoSeg` | 30 s | Separa las tandas de prueba |
| `cantidadTandasDemo` | 6 | Limita el experimento a 480 pasajeros |
| `servicioDemoSeg` | 3 s | Ejercita el servicio; no es una medición |
| `molinetesOperativosPed` | 20 o 22 | Única diferencia entre E0 y E1; admite de 20 a 28 (28 = ampliación hipotética) |
| `inicioPicoPedSeg`, `finPicoPedSeg` | 4500, 6300 s | Cohorte 08:15-08:45; queda vacía en la demo corta |
| `horizonteMetricasPedSeg` | 600 s | Corte de métricas de la demostración (en la franja se usa 9000 s) |
| `semillaPed` | 20260923 | Semilla efectiva: `inicializarPed()` reinicia con ella el generador del modelo |

El plano contiene 28 molinetes (`molinetePed01` a `molinetePed28`): los 22 primeros representan el vestíbulo
Principal y los 6 restantes una ampliación hipotética (escenario alternativo E1-b, fila `E1B`). En E0 se
suspenden los molinetes 21 a 28 mediante la API de `ServiceWithLine`, de modo que quedan 20 disponibles; en E1
se suspenden los 23 a 28 y quedan 22. No se duplican colas ni geometrías: ambos escenarios atraviesan el mismo vestíbulo y el mismo
bloque `PedService`.

Las tandas de demostración se generan dentro de los primeros 600 s. `PeatonalDemo`, `PeatonalE0` y
`PeatonalE1` detienen el experimento a los 900 s para permitir el drenaje espacial (la demo general cortaba
antes a 600 s y quedaba sin drenar); E0 y E1 usan velocidad de animación 10x. Ambos usan la misma semilla
(`semillaPed = 20260923`) y los mismos parámetros de demanda y servicio. Desde el 2026-09-24 la semilla
efectiva es `semillaPed`: al arrancar, `inicializarPed()` ejecuta
`getDefaultRandomGenerator().setSeed(semillaPed)`, de modo que el valor escrito en la fila CSV es el que
realmente generó la corrida, cualquiera sea la configuración de aleatoriedad del experimento. Por lo tanto, cualquier
diferencia entre ellos proviene de la cantidad de molinetes habilitados dentro de esta demostración
controlada.

### Plano hipotético del vestíbulo (desde el 2026-09-24)

Mientras no llegue el plano oficial, la capa espacial usa un **plano inventado**, pensado para que el flujo
sea verosímil y no para reproducir Constitución. La vista lo indica con el aviso **PLANO HIPOTÉTICO Y DATOS
SINTÉTICOS - NO ES EL PLANO OFICIAL**. La geometría anterior tenía los 28 puestos apilados cada 0,8 m,
orientados en sentido contrario al flujo y con una sola cola compartida. Se reemplazó por esta disposición
(escala 10 px = 1 m):

| Elemento | Supuesto de diseño |
|---|---|
| Vestíbulo | 70 m × 34 m, con paredes físicas (`Wall`) |
| Acceso desde el Roca | Abertura de 12 m en la pared oeste (escaleras y rampa desde el hall ferroviario) |
| Zona no paga | 42 m de profundidad; boletería/carga SUBE, máquinas de carga y cuatro columnas como obstáculos |
| Línea de molinetes | En x = 42 m, perpendicular al flujo: dos bancos de 14 pasos de 1 m separados por una cabina de 2 m |
| Molinetes | Servicios **lineales** de 1,6 m que se atraviesan de oeste a este, de la zona no paga a la paga |
| Colas | Una por molinete, de 7,6 m, con la cabeza junto a la entrada del paso; si se llena, se extiende hacia el espacio libre |
| Zona paga | 26 m hasta las escaleras a andenes de la Línea C (abertura de 14 m en la pared este), con dos columnas |
| Molinetes cerrados en E0 | Los 8 del extremo sur (21-28) |
| Molinetes cerrados en E1 | Los 6 de la ampliación hipotética (23-28) |

![Plano hipotético: acceso a la izquierda, 28 molinetes en dos bancos y escaleras a la derecha; en rojo, los molinetes cerrados en E0](../../../../figs/tpi-subte-plano-hipotetico.png)

**Elección de cola.** `PedService` usa una regla propia (`elegirColaPed`): cada pasajero elige, entre los
molinetes habilitados, la cola que minimiza el desvío lateral recorrido a 1,3 m/s más la espera estimada por
las personas que ya están en ella (personas × tiempo de servicio). Es un supuesto de comportamiento: no
reproduce todavía el desbalance observado entre molinetes (Turn14 frente a Turn23). También evita que alguien
entre en la cola de un molinete suspendido.

**Medición de la espera.** Con un vestíbulo de 42 m hasta los molinetes, medir desde la entrada al bloque
`PedService` sumaba la caminata del hall a la espera. Desde ahora el reloj se reinicia en `onEnterQueue`,
es decir, al incorporarse a la cola de un molinete, y termina al comenzar la validación. El instante de
`onEnter` se conserva solo como respaldo.

No deben utilizarse sus valores para describir el desempeño actual de Constitución. Cuando se reciban
planos y datos operativos se reemplazarán las dimensiones, la cantidad y ubicación de molinetes, los tiempos
de servicio y la estructura de tandas.

### Métricas implementadas en la capa espacial

- peatones generados y procesados;
- procesados al corte (600 s en la demo, 09:30 en la franja) y procesados después del drenaje;
- cantidad actual en cola y máximo observado;
- espera media, máxima y percentil 90 desde la entrada a la cola del molinete (`onEnterQueue`) hasta el
  comienzo de la validación;
- proporción de peatones con espera superior a 30 s;
- $L_q$ temporal, integrando el número de peatones en cola;
- ocupación y utilización por cada posición de servicio, utilización media y dispersión poblacional;
- espera media y P90 de la cohorte que ingresa en `[4500, 6300)` cuando el horizonte incluya el pico;
- tiempo desde la última tanda hasta el drenaje completo del sistema.

La espera se guarda en cada `Pasajero` mediante `tEntradaColaPed`. Los callbacks `onEnterQueue` y
`onBeginService` actualizan la cola sin confundir peatones atendidos inmediatamente con peatones que sí
esperaron. `PedSource.onExit` fija el instante de ingreso y la pertenencia a la cohorte pico. Los callbacks
`onBeginService` y `onEndService` identifican el `ServiceUnit` concreto y acumulan sus segundos ocupados.
Al completar el horizonte, o al salir el último pasajero cuando el drenaje lo supera,
`resumenPeatonal()` imprime la cantidad de molinetes operativos, la utilización de cada puesto y las
medidas de espera. `filaResultadoPed()` arma una única línea separada por punto y coma, con escenario,
semilla y las métricas en el orden usado por la planilla de corridas. La capa E0-E1 escribe cero en
pasajeros desviados porque el desvío corresponde a E2.

El prefijo de la línea indica su origen y evita mezclar demostración con producción:

| Prefijo | Cuándo se emite | ¿Se carga en la planilla? |
|---|---|---|
| `CSV_PEATONAL_DEMO` | Demo sintética, al drenar la cohorte | No; solo en una copia de prueba con `--demo --salida` |
| `CSV_PEATONAL` | Modo franja, al drenar la cohorte | Sí, con `cargar_corridas.py` |
| `CSV_PEATONAL_INCOMPLETO` | La corrida terminó (tiempo final o cierre del IDE) sin drenar | No; bloquea la carga |

Antes de emitir se exige `inyectados = generados = procesados`; si no se cumple, la corrida se detiene con
un error de conservación en lugar de producir una fila. Si la inicialización falla (por ejemplo, franja sin
datos), no se escribe ninguna fila.

La utilización se define como segundos ocupados dentro de los primeros `horizonteCortePed` segundos
divididos por ese horizonte y por `molinetesOperativosPed`. `horizonteCortePed` vale
`horizonteMetricasPedSeg` (600 s) en la demo y `horizonteArribosPedSeg` (9000 s, 09:30) en la franja. Los
servicios que cruzan el corte se contabilizan solamente hasta ese instante y los iniciados después no
alteran esta medida. Los puestos habilitados que no atienden a nadie se incluyen con utilización cero. $L_q$ y el
throughput al corte se congelan con el mismo criterio; el total procesado se vuelve a leer al terminar el
drenaje. La cohorte pico usa el instante de salida de `PedSource`, no el instante de inicio de servicio,
para evitar seleccionar pasajeros según la propia congestión.

### Franja 07:00-09:30: demanda por horario del Roca (preparada, pendiente de calibración)

`MainPeatonal` admite un segundo modo de demanda, `modoFranjaPed = true`. Desde el 2026-09-24 las oleadas
no se inventan: salen del **horario oficial del Roca** y el total de pasajeros sale del **perfil SBASE**.
Los cuatro valores que siguen sin dato arrancan en `-1` y la inicialización lanza
`IllegalArgumentException` si alguno no se completó.

| Parámetro | Inicial | Origen | Contenido |
|---|---:|---|---|
| `modoFranjaPed` | `false` | — | `false` conserva la demo de seis tandas; `true` activa la franja |
| `llegadasRocaSeg` | 61 arribos | Dato oficial | Arribos hábiles a Pza. Constitución entre 06:30 y 09:30, en segundos desde las 07:00 |
| `perfilPed15min` | Diez medias | Dato SBASE | Validaciones medias del vestíbulo Principal por ventana, días hábiles mar-jun 2026 (n = 80); igual a `perfil15min` de `Main` |
| `factorDemandaPed` | 1,0 | Dato SBASE | Escala del perfil; 1 reproduce las validaciones medias observadas |
| `proporcionRocaPed` | **-1** | Pendiente | Fracción de la demanda que llega en trenes del Roca; el resto entra desde la calle |
| `demoraAccesoRocaSeg` | **-1** | Pendiente | Segundos entre el arribo del tren y el ingreso del primer pasajero al vestíbulo |
| `duracionDescargaSeg` | **-1** | Pendiente | Segundos en que termina de ingresar el pasaje de un tren |
| `servicioPedSeg` | **-1** | Pendiente | Tiempo de validación (moda si el servicio es triangular) |
| `servicioMinPedSeg`, `servicioMaxPedSeg` | -1 | Opcional | Extremos de un servicio triangular; `-1` = servicio constante |
| `horizonteArribosPedSeg` | 9000 | — | Cierre de ingresos (09:30); admite `(0, 9000]` para pilotos |
| `pruebaSinteticaPed` | `false` | — | `true` marca una corrida de prueba: sus filas salen como `CSV_PEATONAL_DEMO` |
| `archivoSalidaPed` | `""` | — | Si no está vacío, agrega cada fila `CSV_PEATONAL*` a ese archivo |

**Horario del Roca.** Los arribos se extraen de los PDF oficiales de Trenes Argentinos (horarios vigentes
desde el 03/08/2026), guardados sin modificar en `datos/roca/`. `datos/extraer_arribos_roca.py` toma la
sección de lunes a viernes, los trenes pares (los que circulan hacia Constitución) y la última columna de
cada fila. Descarta las lanzaderas Bosques-Gutiérrez y la lanzadera Cañuelas→Ezeiza (trenes 46xx, que hasta el
2026-10-05 se colaban como cuatro arribos fantasma) y controla que un tren repetido en dos PDF tenga el
mismo arribo. El resultado, `datos/arribos_roca_constitucion_habiles.csv`, tiene 47 trenes entre las 07:00 y
las 09:30 (un tren cada 3 minutos en mediana; hasta 8 minutos sin trenes; cuatro pares de trenes llegan en
el mismo minuto) de los ramales La Plata, Bosques (vía Quilmes y vía Temperley), Glew/A. Korn y
Ezeiza/Cañuelas. El verificador comprueba que el arreglo del modelo sea exactamente ese archivo. No se
incluyen los servicios de larga distancia.

**Cómo se arma la demanda de una corrida:**

1. La demanda de cada ventana de 15 minutos es `factorDemandaPed × perfil[ventana]`.
2. La parte Roca, `proporcionRocaPed × demanda`, se reparte en partes iguales entre los trenes cuyo
   pasaje ingresa al vestíbulo en esa ventana (`arribo + demoraAccesoRocaSeg`). Así, los trenes del pico
   traen más gente que los del borde de la franja, como indica el perfil.
3. El pasaje de cada tren **no aparece de golpe**: ingresa por el acceso oeste de forma pareja durante
   `duracionDescargaSeg`, como si lo dosificaran las escaleras y el hall del Roca.
4. La parte de calle, `(1 − proporcionRocaPed) × demanda`, ingresa por el acceso norte (desde la calle)
   con llegadas de Poisson no homogéneas, con la tasa de cada ventana. Se generan por adelgazamiento
   (*thinning*).
5. Solo cuentan los ingresos anteriores a las 09:30. La cola a las 07:00 se supone vacía, un supuesto
   pendiente de verificar.
6. El tiempo de validación se sortea al ingresar cada pasajero (`servicioAsignadoPed`, `delayTime` de
   `PedService`). Es constante o triangular.

**Números aleatorios comunes.** La calle y el servicio usan generadores propios (`rngCallePed`,
`rngServicioPed`), sembrados con `semillaPed`, y la descarga del Roca es determinística. Por eso E0 y E1 con
la misma semilla reciben exactamente los mismos ingresos y los mismos tiempos de validación. El verificador
lo comprueba corriendo la demanda con 20 y con 28 molinetes.

**Control de calibración.** El modelo cuenta las validaciones simuladas por ventana y
`resumenPeatonal()` las imprime junto al perfil (`caudalPorVentana`). Si con los molinetes suficientes el
caudal simulado se aparta del observado, la demanda está mal repartida. Si solo se aparta con pocos
molinetes, esa ventana tiene congestión.

**Cierre y métricas.** El corte de métricas coincide con el cierre de ingresos: Lq, utilización, ocupación y
procesados a las 09:30 se congelan en `t = 9000`. El experimento sigue hasta que sale el último pasajero que
ingresó antes de las 09:30; entonces emite la fila, escribe el archivo si corresponde y termina con
`getEngine().finish()`. La cohorte pico se define por el instante de ingreso. El campo 12 es el **tiempo de drenaje
final**: desde el último ingreso al vestíbulo hasta que sale el último pasajero (caminata, servicio y salida).
No es la disipación por tanda de `Main` ni la del caso (01 §135): hasta 2026-10-05 se llamaba "tiempo de
disipación" y se renombró para no presentarlo como tal. Es secundaria y no entra en la comparación primaria.

**Prueba sintética.** `PeatonalFranjaPrueba` corre un par E0-E1 con valores de prueba explícitos: 80 %
Roca, 60 s de demora, 120 s de descarga y servicio triangular 2/3/5 s. Sus filas salen como
`CSV_PEATONAL_DEMO` en `corridas_peatonales_prueba.csv` (separado del de `PeatonalCorridasDemo` desde el 2026-10-05, para no mezclar filas con las mismas claves): sirven para verificar la mecánica y el tiempo de
cómputo, no como resultado. Desde el primer piloto se limita a 07:00-07:30 (`horizonteArribosPedSeg = 1800`)
para que tarde minutos y no una hora.

**Primer piloto de la franja completa (2026-09-24, valores de prueba).** La corrida E0 generó 17.430
peatones, el volumen que implica el perfil SBASE. Mostró dos problemas:

- **Atasco.** A las 09:30 habían salido 12.600, y al llegar al límite de 5 h solo 14.232: el sistema no
  drenó. La utilización media de los molinetes fue de apenas 23 %, con 497 personas en cola. El cuello de
  botella no era la capacidad de validación, sino el movimiento de los peatones. Ese día se atribuyó a la
  orientación de las colas y se invirtieron las 28, con la cabeza en el punto inicial.
  **Corrección del 2026-10-05:** esa inversión era incorrecta. En el ejemplo oficial *Subway Entrance Hall*
  (fareGates y ticketMachines) el punto inicial de cada cola es el extremo lejano y el **último punto es la
  cabeza**, con la flecha hacia el servicio y a 2 m de él. Con la inversión, el primero de la fila esperaba
  a 8 m del molinete y la flecha apuntaba al hall. Las 28 colas usan ahora la geometría del ejemplo: 6 m de
  largo, de x = 420 a x = 480, con la cabeza a 2 m del paso (x = 500). El verificador controla esa
  orientación. Como el piloto que no drenó tenía la orientación correcta, la causa del atasco **sigue
  abierta**. Las sospechas son la cabeza a 0,4 m del paso y 28 colas separadas 1 m que desbordan sobre el
  mismo hall. Falta confirmarlo mirando `PeatonalFranjaVisualE0` y corriendo `PeatonalFranjaPrueba`.

**Elección de cola y piloto de la franja completa (2026-10-05).** La causa real del atasco era la regla de
elección. El costo de cada cola usaba `queueSize()` multiplicado por `servicioAsignadoPed`. AnyLogic evalúa la
elección de `pedMolinetes` **antes** del *On exit* de `pedSource`, que es donde se sortea ese servicio; por eso
valía 0 y la fila no pesaba. El contador `eleccionesSinServicio` lo confirmó: 18.545 de 18.545 elecciones.
Cada pasajero iba al molinete más alineado con su entrada. Los molinetes 2-8, 19 y 20 quedaban sin uso, las
filas desbordaban por el acceso y 432 personas quedaban trabadas en el hall. Ahora el costo es desvío lateral
más los asignados a ese molinete que todavía no empezaron a validar (`asignadosPed`, que cuenta a los que
caminan y a los que esperan), multiplicados por el servicio de referencia del escenario.

Con valores de prueba y E0 (20 molinetes), la franja 07:00-09:30 completa dio:

| Medida | Valor |
|---|---|
| Drenaje | completo, 18.545 de 18.545 |
| Espera media / P90 | 31 s / 71 s |
| Espera mayor a 30 s | 38 % |
| Cohorte pico | 4.360 personas, P90 de 82 s |
| Utilización por molinete | entre 17 % y 52 % (los 20 se usan) |
| Caudal simulado por ventana contra SBASE | la mayoría dentro de ±6 %; las desviaciones mayores son 07:15 (−16 %) y 08:00 (+15 %) |
| Tiempo real de cómputo | 274 s |

El par E0-E1 (`PeatonalFranjaVisualE0`/`E1`, misma semilla) generó exactamente la misma demanda: 18.545
pasajeros, 14.829 desde el Roca y 4.360 en la cohorte pico. Eso confirma los números aleatorios comunes.
Con E1 (22 molinetes), frente a E0:

| Medida | E1 | Diferencia con E0 |
|---|---:|---:|
| Espera media | 23,5 s | −7,9 s |
| P90 | 53,7 s | −17,7 s |
| Espera mayor a 30 s | 30,6 % | −7,5 pp |
| P90 de la cohorte pico | 64,2 s | −17,7 s |
| Lq | 48,4 | −16,2 |

Es un solo par con valores de prueba, así que **no es un resultado**. Sin animación, E1 tardó 28 s reales (E0
tardó 274 s con la animación visible): las 60 corridas de producción llevarían unos 30 minutos. Los molinetes
12 y 14 quedan en ~16 % de utilización contra ~30 % del resto, en los dos escenarios, por una causa
geométrica a revisar: el 14 está junto a la cabina.
- **Tiempo de cómputo.** Una corrida completa tardó unos 43 minutos. A ese ritmo, las 60 corridas de
  producción llevarían más de 40 horas. Con el atasco corregido, las corridas deberían drenar antes, pero el
  tiempo real se mide en el próximo piloto y puede obligar a reducir el número de pares o a correrlos por
  tandas.

La corrida E1 del mismo par se cortó a los 787 s, sin causa identificada. Esas filas no se cargan: se
emitieron como `INCOMPLETO` y además son de prueba.

**Instrumentación del atasco (2026-09-24, T2.2-T2.3).** En el piloto E0, a las 5 h quedaban 3.198 peatones en
el sistema pero solo 497 en cola: unos 2.700 estaban trabados en el hall, y las métricas no los veían porque
todo se mide desde `onEnterQueue`. Desde ahora el modelo cuenta:

| Medida | Definición | Dónde aparece |
|---|---|---|
| `hallPed()` / `hallMaxPed` | Ingresados que todavía no llegaron a un molinete ni a su cola (`nGeneradosPed − nLlegadosMolinetePed`) y su máximo, con el instante (`tHallMaxPed`) | KPI de la vista, resumen, línea PROGRESO |
| `hallAlCortePed` | Peatones en el hall a las 09:30 | Resumen |
| `pagaPed()` / `pagaMaxPed` | Peatones que empezaron a validar y no salieron por las escaleras | KPI, resumen, PROGRESO |
| `segundosRealesPed()` | Tiempo de pared desde la inicialización (`System.currentTimeMillis()`) | Resumen, PROGRESO |

El evento `progresoPed` imprime una línea `PROGRESO` cada 15 min simulados (5 min en la demo), con hora
simulada, hall, cola, zona paga, procesados y segundos reales. Si el hall crece sin techo mientras la cola
está baja, el cuello de botella es el movimiento; si la línea deja de aparecer, la corrida murió y el último
PROGRESO fecha el corte. Una corrida `INCOMPLETO` ahora también imprime el resumen completo. Nada de esto se
agrega al CSV oficial (los 17 campos no cambian).

Todos los experimentos pasaron de 512-1024 MB a **4096 MB** de memoria. La escritura de filas al CSV quedó
sincronizada para que dos corridas en paralelo no intercalen líneas; `AllowParallelEvaluations` sigue en
`false` hasta comprobar en el IDE que un par en paralelo da las mismas filas que en secuencia (T2.3).

`PeatonalFranjaVisualE0` y `PeatonalFranjaVisualE1` corren la franja completa con animación (escala 30x, hasta
17.900 s) sin escribir archivo. Desde el 2026-10-09 usan el escenario intermedio, igual que
`PeatonalCorridasApareadas`: servicio triangular (1,8; 2,4; 3,5) s, demora 106 s, descarga 145 s, proporción Roca 0,8
y `pruebaSinteticaPed = false`. Antes usaban los valores de prueba de `PeatonalFranjaPrueba`. Sirven para ver
dónde se traba el flujo (T2.6) y son la base del experimento de exhibición del video (T6.2).

El plano sigue siendo hipotético en este modo y la vista lo indica con el aviso
**PLANO HIPOTÉTICO - ENTRADAS PENDIENTES DE CALIBRACIÓN - NO ES EL PLANO OFICIAL**. Los perfiles SBASE son validaciones, no
arribos: la franja hereda los supuestos y controles de calibración de la sección 3.

Restricciones de AnyLogic PLE que condicionan la producción: la Pedestrian Library admite como máximo
**5 horas de tiempo de modelo** (por eso el experimento de producción termina a los 17.900 s: 9000 s de
arribos más hasta 8900 s de drenaje, con 100 s de margen para que el modelo emita la fila `INCOMPLETO` antes
de que la librería corte en las 5 h) y el modelo puede crear hasta **50.000 agentes dinámicos**. Una franja
de unos 17.500 pasajeros cabe en ese límite por corrida; debe confirmarse en la primera ejecución de
producción que el límite no se acumula entre las 60 corridas del experimento.

### Corridas apareadas automatizadas

`PeatonalCorridasApareadas` es un experimento de variación de parámetros en modo *freeform* con 60
corridas secuenciales. La corrida `index` usa `semillaPed = 20260923 + index / 2` y
`molinetesOperativosPed = index % 2 == 0 ? 20 : 22`: cada par consecutivo comparte semilla y difiere solo
en la cantidad de molinetes (la fila sale como `E0` con 20, `E1` con 22 y `E1B` con 28), con semillas 20260923-20260952 iguales a las de la planilla. Fija
`modoFranjaPed = true` y `archivoSalidaPed = "corridas_peatonales.csv"`. Mientras los cuatro parámetros
pendientes sigan en `-1`, el experimento se detiene en la primera corrida con el error de calibración: es el
comportamiento esperado.

`PeatonalCorridasDemo` repite el circuito con tres pares de la demo sintética y escribe
`corridas_peatonales_demo.csv` (ignorado por Git). Sirve para comprobar la cadena completa sin producir
resultados.

El archivo se crea en el directorio de ejecución del modelo, que al lanzar desde el IDE es la carpeta del
`.alp`. Las filas se agregan al final: antes de relanzar un experimento completo hay que borrar o renombrar
el archivo anterior. El cargador rechaza una misma semilla y escenario con valores distintos y avisa si
encuentra filas idénticas repetidas. La transferencia a la planilla se hace con:

```sh
python3 materias/SIM/entregables/TPI/subte/analisis/cargar_corridas.py \
  materias/SIM/entregables/TPI/subte/corridas_peatonales.csv          # solo valida
python3 materias/SIM/entregables/TPI/subte/analisis/cargar_corridas.py \
  materias/SIM/entregables/TPI/subte/corridas_peatonales.csv --escribir
```

El cargador acepta también texto copiado de la consola. Rechaza filas demo en la planilla oficial, filas
incompletas, pares sin E0 o E1, pares con distinta cantidad de generados, semillas ajenas a la planilla,
violaciones de conservación y celdas ya cargadas con otro valor (salvo `--sobrescribir`). Antes de escribir
comprueba que los encabezados de la hoja `Corridas` sigan el orden de los 17 campos.

### Comparación espacial E0-E1

| Elemento controlado | `PeatonalE0` | `PeatonalE1` |
|---|---:|---:|
| Molinetes habilitados | 20 | 22 |
| Molinetes suspendidos | 8 | 6 |
| Semilla | 20260923 | 20260923 |
| Tandas, tamaño y servicio | iguales | iguales |
| Recorrido y salida | iguales | iguales |

La comparación es estructural y sirve para verificar la lógica de escenarios. No constituye todavía una
estimación del beneficio real de habilitar dos molinetes adicionales, porque la demanda en tandas y el
tiempo de validación siguen siendo supuestos sintéticos. El P90 y la utilización ya están implementados;
la cohorte 08:15-08:45 queda sin observaciones porque la demostración termina antes de las 08:15 simuladas.

### Organización visual del modelo

Las presentaciones operativas de `Main` y `MainPeatonal` ocupan la zona izquierda del lienzo. Los
parámetros, variables, funciones y eventos se ordenaron en columnas técnicas a la derecha y se excluyeron
de la presentación en ejecución. Esta separación no cambia la lógica: evita que los iconos del editor se
superpongan al tablero, al vestíbulo o a los KPI. En la vista peatonal también se abreviaron las etiquetas a
`Molinetes activos: 20 (1-22 Principal; 23-28 hipotéticos)` y `Salida Línea C` para mantenerlas separadas.

`Main` conserva además un `Level` explícito para su presentación. Esto evita el error interno `null argument`
del editor de AnyLogic al recargar externamente un modelo cuyo `CurrentLevel` no tenía un nivel asociado.

### Próximas extensiones

1. Sustituir el plano hipotético por el plano o croquis de SBASE (la estructura de colas y molinetes lineales
   se conserva; cambian coordenadas, cantidad y obstáculos).
2. Reemplazar los 20/22 puestos provisionales por la cantidad, ubicación y disponibilidad real.
3. ~~Validar en el IDE el drenaje de `PeatonalE0` y `PeatonalE1`.~~ Hecho el 2026-09-24. La exportación de
   las corridas quedó automatizada el mismo día (`PeatonalCorridasApareadas` + `cargar_corridas.py`).
4. ~~Extender la capa espacial a la franja completa.~~ Preparado el 2026-09-24 (`modoFranjaPed`); resta cargar
   entradas calibradas o rangos aprobados y ejecutar un piloto de franja en el IDE.
5. Modelar Plaza como segundo circuito antes de interpretar E2 para toda la estación.
6. Ejecutar `PeatonalCorridasApareadas` (pares E0-E1 con semilla común; n según el procedimiento secuencial
   del plan, §7.3) y cargar
   `corridas_peatonales.csv` con `cargar_corridas.py`. La plantilla ya calcula diferencias, intervalos y
   conclusiones; permanece vacía para no mezclar la demostración sintética con las corridas de producción.

## 8. Referencias técnicas

Propiedades contrastadas con `library.xml` de **ProcessModelingLibrary.jar 8.9.9**, instalado
localmente, y estructura del `.alp` basada en el modelo local `TP_Colas.alp`.

La etapa espacial también se contrastó con `PedestrianLibrary.jar` (8.9.9 y, desde el 2026-09-24, 8.9.10), con el tutorial local
`entregables/tutoriales-anylogic/Airport/Airport.alp` de la cátedra y con el ejemplo instalado
`Subway Entrance Hall.alp`. La activación 20/22 usa `ServiceBase.setServiceSuspended(...)`, cuya firma se
verifica contra las bibliotecas instaladas antes de abrir el IDE.

- [Source — documentación oficial](https://anylogic.help/9/libraries/process-modeling/source.html): generación por llamadas a `inject(n)`.
- [Seize — documentación oficial](https://anylogic.help/9/libraries/process-modeling/seize.html): captura de recursos y cola interna.
- [Recursos — documentación oficial](https://anylogic.help/library-reference-guides/process-modeling-library/using-resources.html): unidades de recursos compartidos por procesos.


## Vestíbulo coherente con el plano georreferenciado (2026-11-02)

El plano de Trenes Argentinos georreferenciado con OSM (`datos/georref_plano_sofse.py`) da la secuencia real a lo largo
del pasillo subterráneo, de sur a norte, en coordenadas del modelo (X = 80 - 10 (x + 2206), Y = 360 + 10 (y - 2726,9)):

| X del modelo | Elemento real (OSM sobre el plano) |
|---:|---|
| 80 | Fin del pasillo del Roca (boca oeste del vestíbulo) |
| 194 | Pie de la escalera B3, que baja de la vereda de la calle Brasil desde el lado este |
| 316 | Conexión del pasillo con el andén de la Línea C |
| 335-1217 | Andenes de la Línea C (nivel -2), hacia el norte |
| 461 | Pie de la escalera B4 (ya pasada la conexión con el andén) |
| ~1180 | Boca del vestíbulo Plaza (fuera del alcance) |

Orientación de la vista: arriba Oeste (calle Lima), abajo Este (Hornos), derecha Norte (andenes de la C), izquierda Sur
(hall del Roca). La calle Brasil cruza de arriba abajo cerca de X = 170-230.

| Elemento | Disposición |
|---|---|
| Descenso del Roca | Siete líneas `andenRoca0`-`andenRoca6` en la cabecera de los andenes (islas 2-3, 4-5, 6-7, 8-9, 10-11, 12-13 y andén 14; X = -545, Y = 314, 489, 661, 837, 1009, 1181 y 1326, ±3 m). Cada tren descarga en un andén asignado por turno en el orden del horario (`indiceTren % 7`), porque no hay dato de andén por tren [SUP]. `liberacionesPed` guarda {instante, andén} y `andenActualPed` elige la línea de `pedSource` |
| Hall del Roca | Se camina en la simulación, entre obstáculos medidos en el plano: `hallEstructuraCentral` (escaleras mecánicas), `hallVestuarioSOFSE` y `hallBoleteriasSOFSE`, con pasos de ~5 m entre ellos |
| Pasillo del Roca | `pasilloRocaNorte/Sur`: desde la boca B2 del hall (X = -152, abierta hacia el hall) hasta la boca oeste del vestíbulo, L de 84 m × 5 m (ancho [SUP]) sobre la traza de OSM |
| Demora | **33 s** = 31 m de andén hasta la cabecera / 0,95. El hall, la escalera B2 y el pasillo ya no están en la demora: se caminan (ver *Subsuelo y escalera B2*) |
| Vestíbulo | 50 m × 34 m (X 80-580, Y 190-530). El ancho real del pasillo no se conoce; 34 m alcanzan para 28 molinetes |
| Zona no paga | X 80-220: boca del pasillo, escalera B3, boletería, máquinas de carga y dos columnas |
| Calle | Una boca: `escaleraB3` (hueco de 2,6 × 6 m en X 181-207, Y 395-455, abierto hacia el oeste) con `entradaCalle` en Y = 399. Desplazada ~4 m al este del eje real para no caer en la boca del Roca [SUP] |
| Colas y molinetes | Colas X 220-280, molinetes X 300-316: la zona paga empieza en la conexión real con el andén (X ~ 316) |
| Zona paga y salida | X 316-580, escaleras al andén en X 520-580, sobre los andenes de la C. Pared `paredDerechaCentro` cerrada: la salida es la línea interior `salidaPeatonal` (así nadie entra al vestíbulo rodeándolo por afuera) |
| B4 | No se modela: baja al otro lado de la conexión con el andén y sin el plano de SBASE no se sabe qué molinetes usa |
| Elección de cola | El Roca elige al aparecer, en el hall (X < 80): el desvío se mide desde la boca oeste, Y 335-385, repartiendo los carriles según la posición de aparición |

Historial del día: primero se usó la demora de 181 s sin pasillo; después, pasillo + dos bocas en la pared de arriba
(incoherente: arriba es el lado de la calle Lima); después, el vestíbulo reordenado con la llegada al pie de la escalera
B2 (demora 102 s); después, el descenso en los andenes del Roca con el hall simulado (demora 49 s); finalmente, el
subsuelo con la escalera B2 caminada (demora 33 s).

**Carga de cada tren (2026-11-02).** Cada tren lleva la demanda acumulada desde el tren anterior de su ramal
(`ramalRocaPed`, constante con el ramal de cada tren de `llegadasRocaSeg`, del horario oficial). La tasa es la del perfil
SBASE en el instante de ingreso (antes de las 07:00 se extiende la de la primera ventana) y cada ramal toma la parte
proporcional a sus trenes en la franja. Con la demora de 49 s: 47 trenes, 14.852 pasajeros del Roca (100,2 % de
0,8 × SBASE); con 33 s siguen siendo 47 trenes y ~14.850 pasajeros, entre 198 y 527 por tren, mediana 293. Antes se repartía la demanda de cada ventana en partes iguales
entre sus trenes, lo que daba saltos de hasta 30 % entre trenes vecinos según la ventana en que caían. Ventana por
ventana, el ingreso ya no coincide exactamente con SBASE (se corre hacia el tren siguiente); el total sí.

**Lienzo de `MainPeatonal`.** Izquierda: plano de fondo con el hall, el pasillo y el vestíbulo. Derecha (X 1300-2200):
título y aviso, `ventana3D` con cinco cámaras (general, molinetes, pasillo, superior y hall), indicadores, orientación y,
debajo, los bloques del diagrama de flujo. Los íconos técnicos están en una grilla ordenada por tipo desde X = 2350
(variables, funciones y eventos; 32 filas por columna). Los rótulos del plano de fondo quedan en zonas libres y la capa
`REFERENCIA` está oculta. La producción con 106 s quedó en
`corridas-descartadas/2026-10-05_produccion_demora106.csv`.

### Plano de fondo como CAD Drawing

`datos/fondo_anylogic.py` genera `plano_constitucion_modelo.dxf` (R2000, metros): el hall y la cabecera del plano
oficial en gris, capas de OSM (`LINEA_C_OSM`, `PASILLO_OSM`, `BOCAS_OSM`), `ROTULOS`, una cruz `REFERENCIA` y un
`MARCO` invisible que fija el recuadro. Está rotado 180° y trasladado para que el pasillo de OSM coincida con
`pasilloRocaNorte/Sur` y la cruz caiga en la boca oeste del vestíbulo (X = 80, Y = 360). El norte queda a la derecha.

En `MainPeatonal` es el `CADDrawing` `planoConstitucion` (X = -1150, Y = 0, 2400 × 1660 px, Z = -100, sólo 2D, fondo blanco),
registrado en `ModelResources`. El formato XML se tomó del serializador de AnyLogic 8.9.10
(`com.anylogic.serialization.PresentationGenerator`), porque ningún ejemplo instalado trae un CAD Drawing.
**Control al abrir el IDE:** la cruz roja `REF (80, 360)` tiene que caer en la boca oeste del vestíbulo; si AnyLogic
ancla el dibujo de otra forma, se corrige X/Y del CAD y se guarda.

### Vista 3D (2026-11-02)

- `ventana3D` (X = 1300, Y = 150, 900 × 560, a la derecha del plano) con cuatro cámaras y botones: vista general,
  molinetes, pasillo del Roca y vista superior.
- `Pasajero`: grupo `figurasPed` con cuatro figuras humanas animadas (`3d/*.glb`, sólo en 3D; caminan o esperan con
  `selectWalkAnimationPose`). Cada pasajero conserva una sola (`aparienciaPed`, sin números aleatorios: no altera los
  números aleatorios comunes). En 2D sigue el cuadrado `cuerpoPasajero`.
- Alturas (sólo visuales): perímetro, pasillo y columnas 3 m; separadores de molinetes 1 m; cabina, boletería y
  máquinas 2,5 m. Los textos del vestíbulo pasaron a sólo 2D para no aparecer en el piso de la vista 3D.
- Las figuras no se suben al repo (recursos de AnyLogic): `python3 datos/copiar_figuras_3d.py` las copia a `3d/`
  desde la instalación de cada máquina. Sin ellas el modelo abre, pero los peatones no se ven en 3D.
- No hay molinetes ni escaleras 3D instalados (la galería de objetos 3D de AnyLogic se descarga desde el IDE).

## Resultados de producción: escenario intermedio (2026-10-05)

`PeatonalCorridasApareadas` corrió 30 pares E0-E1 con semillas comunes (20260923-20260952). Hubo 60 filas
`CSV_PEATONAL`, ninguna `INCOMPLETO`, y cada corrida tardó unos 7 s. El cargador validó los pares y la
conservación, y la planilla quedó cargada. El análisis sale de `analisis_corridas.py`: diferencias
apareadas, IC t con Bonferroni (k = 3) para las primarias y 95 % individual para las secundarias.

| Medida | E0 | E1 | D = E1 - E0 | s(D) | IC | Cambio |
|---|---:|---:|---:|---:|---|---:|
| **P90 de espera (s)** | 28.270 | 18.490 | -9.780 | 0.321 | [-9.929; -9.631] (98.33 %) | -34.6 % |
| **Proporción con espera > 30 s** | 0.085 | 0.021 | -0.064 | 0.004 | [-0.065; -0.062] (98.33 %) | -75.2 % |
| **P90 cohorte pico (s)** | 36.650 | 25.600 | -11.050 | 0.669 | [-11.360; -10.740] (98.33 %) | -30.2 % |
| Espera media (s) | 10.861 | 7.394 | -3.468 | 0.120 | [-3.512; -3.423] (95 %) | -31.9 % |
| Espera media cohorte pico (s) | 16.240 | 10.788 | -5.452 | 0.268 | [-5.553; -5.352] (95 %) | -33.6 % |
| Lq (personas) | 22.142 | 15.062 | -7.080 | 0.251 | [-7.173; -6.986] (95 %) | -32.0 % |
| Cola máxima | 230.100 | 169.733 | -60.367 | 4.287 | [-61.967; -58.766] (95 %) | -26.2 % |
| Utilización media | 0.261 | 0.237 | -0.024 | 0.000 | [-0.024; -0.024] (95 %) | -9.1 % |
| Tiempo de drenaje final (s) | 65.550 | 65.020 | -0.530 | 2.393 | [-1.424; 0.364] (95 %) | -0.8 % |

**Lectura.** Las tres primarias bajan con E1 y sus IC están lejos de 0:
- P90 de espera: −9,8 s (−35 %);
- proporción con espera mayor a 30 s: de 8,5 % a 2,1 %;
- P90 de la cohorte pico: −11,1 s (−30 %).

Con la precisión pedida (±1 s y ±1 punto porcentual), n* da entre 4 y 6 pares, así que 30 alcanzan de sobra.
El tiempo de drenaje final no cambia: su IC contiene a 0.

**Limitación importante.** s(D) es muy chico (0,3 s en el P90) porque todas las réplicas usan el mismo
perfil medio de SBASE: solo varían el servicio, la calle y la caminata. Los IC miden la variabilidad
*del modelo* con un día tipo, no la variación entre días reales. Para incorporarla, se podría sortear en
cada par el perfil de un día hábil real de los 80 de marzo-junio, o hacer la sensibilidad con
`factorDemandaPed`.

### Reproducción en otra máquina (2026-10-09)

Se volvió a correr `PeatonalCorridasApareadas` en Windows con AnyLogic PLE, con el mismo `.alp` y las mismas
semillas. El archivo es [`verificacion/corridas_peatonales_reproduccion-windows-2026-10-09.csv`](../verificacion/corridas_peatonales_reproduccion-windows-2026-10-09.csv)
y no se carga en la planilla: la producción oficial sigue siendo `corridas_peatonales.csv` del 05/10.

| Medida primaria | D 05/10 | D 09/10 (Windows) | IC 09/10 (98,33 %) |
|---|---:|---:|---|
| P90 de espera (s) | -9,78 | -9,80 | [-9,98; -9,62] |
| Proporción con espera > 30 s | -0,064 | -0,064 | [-0,067; -0,062] |
| P90 cohorte pico (s) | -11,05 | -11,17 | [-11,42; -10,92] |

- **Demanda idéntica:** los pasajeros generados coinciden en las 60 corridas, así que las semillas por flujo
  (trenes, calle, servicio) se reproducen exactamente.
- **Movimiento no idéntico bit a bit:** ninguna fila es igual a la de producción. Las esperas difieren en
  décimas de segundo, y las medias de E0 y E1 cambian menos de 0,2 s. La causa probable es que la
  simulación peatonal no es determinística entre plataformas (aritmética de coma flotante y orden interno
  de actualización de los peatones). Esto no está confirmado con documentación de AnyLogic.
- **Conclusión:** E1 reduce las tres primarias con IC lejos de 0 en las dos máquinas. El resultado no
  depende de la máquina en que se corre.

## Trenes del Roca con la Rail Library (2026-11-02, sólo animación)

Molde: ejemplos oficiales *Subway Platform* (red, vía, parada y bloques) y *Railway Station* (clases de tren y coche con
`3d/passengercar.dae`). No cambia la lógica peatonal ni los resultados: el pasaje sigue saliendo de `liberacionesPed`.

| Elemento | Detalle |
|---|---|
| Clases | `TrenRoca` (variable `via`) y `CocheRoca` (coche de pasajeros 3D, escala 8,5; sin locomotora: el Roca es eléctrico) |
| Red | `viasRoca`: 7 vías `viaRoca0`-`viaRoca6` (Y = 379, 553, 725, 902, 1077, 1252, 1291, sobre las vías del plano), de X = -5000 a X = -820, cada una con su parada `paradaRoca0`-`paradaRoca6` junto a los paragolpes (X ~ -830) |
| Bloques | `trenesRocaFuente` (7 coches de 23 m, cabeza a 357 m del comienzo, 12 m/s) → `trenesRocaAlAnden` (a la parada de su vía) → `trenesRocaDescarga` (espera `max(demoraAccesoRocaSeg + duracionDescargaSeg + 10, 600)` s: 10 min detenido en la terminal [SUP], para que se vea; el mínimo entre dos trenes de la misma vía es 17 min) → `trenesRocaFin` (desaparece; no se modela la salida en reversa) |
| Programación | En `programarDemandaFranjaPed`, cada tren con ingreso en la franja se agenda en `trenesRocaPed` a `llegada - 10 s`, con la vía = andén de su pasaje (`j % 7`); el evento `proximoTrenRocaPed` fija `viaActualTrenPed` e inyecta |
| Recursos | `3d/passengercar.dae` y `.jpg`, copiados con `datos/copiar_figuras_3d.py` (no se suben al repo) |

Sólo en el modo franja; la demo corta no tiene trenes. Los nombres locales (`train`) y los tipos de los parámetros se
tomaron de `RailLibrary.jar` (`library.xml`); los bloques usan los tipos `TrenRoca`/`CocheRoca`.

## Plano en 3D (2026-11-02, sólo visual)

El CAD Drawing es 2D, así que la volumetría del plano se genera aparte con `datos/plano_3d.py` (requiere `ezdxf`,
`shapely`, `numpy` y `scipy`; `--insertar` reemplaza el grupo en el `.alp`, con AnyLogic cerrado). Resultado: grupo
`plano3D` de `MainPeatonal`, sólo 3D, ~1080 rectángulos sin rotación (único formato de figura que AnyLogic ya
guardó en este modelo; la unidad de `Rotation` no está confirmada).

| Elemento | Cómo se arma |
|---|---|
| Niveles | Vías del Roca hundidas 1,1 m (`viaRoca*` con Z = -11) sobre un lecho de vías; piso del hall, de los andenes y del coche al mismo nivel (Z = 0), como en la estación terminal |
| Andenes del Roca | Losas entre los pares de vías del plano (13 vías: una suelta y seis pares), de la cola del tren detenido (X = -2620) a los paragolpes (X = -830), con borde amarillo; coinciden con las 7 líneas `andenRoca*` |
| Muros | Capas EDIFICIOS, LINE_02, MUROS-NUEVOS, MUROS1, HORM y LIMITE: grilla de 0,33 m, cierre morfológico (la doble línea del muro queda maciza), columnas chicas macizas y compactación en rectángulos; 2,5 m de alto y semitransparentes para no tapar el flujo |
| Bajos | Barandas y molinetes del Roca (BARANDA, TMR) de 1 m; cordones (CALLES, sólo tramos rectos) de 0,15 m |
| Escaleras | Escalones agrupados por cercanía; cada escalera es un bloque de 4 peldaños sobre su rectángulo envolvente |
| Línea C | Andenes de OSM como losas de 1 m, sólo al este del vestíbulo (X ≥ 600): en la realidad están en el nivel -2 |
| Recortes | Ningún muro del plano en el pasillo, el vestíbulo ni la circulación del hall; dentro de los obstáculos `hall*` del modelo se conserva el detalle del plano |

Simplificación declarada: un único nivel peatonal (el pasillo real es subterráneo y la Línea C está en el nivel -2).
`verificar_modelo.py` controla el grupo, los Id, la altura de las vías y que no haya muros en las zonas de circulación.

## Subsuelo y escalera B2 (2026-11-02)

El hall del Roca está a nivel de calle; el pasillo y el vestíbulo de la Línea C, abajo. El modelo pasó a dos niveles
peatonales (moldes del ejemplo oficial *Stairs* de AnyLogic):

| Elemento | Detalle |
|---|---|
| `nivelHall` (Z = 0) | Andenes `andenRoca0`-`6`, obstáculos `hall*`, boca `bocaB2Hall` (X = -160), CAD, `plano3D`, vías y `camaraHall` |
| `nivelVestibulo` (Z = -4,60 m: plaza de transbordo a nivel -4,60 m, [GCBA 2015](https://buenosaires.gob.ar/gcaba_historico/noticias/el-centro-de-transbordo-constitucion)) | Pasillo, escalera B2, vestíbulo, molinetes, colas, escalera B3 y salida |
| `bajadaB2` (PedChangeLevel) | Entre `pedSource` y `pedMolinetes`: el pasajero camina hasta `bocaB2Hall` y sigue en `bocaB2Pasillo` (X = -146), arriba de la escalera |
| `escaleraB2` | Área en pendiente (`Sloped`, sube 4,6 m hacia el oeste) de 9 m × 5 m en el arranque del pasillo (X -152 a -62), con velocidad máxima 0,59 m/s: 9 m en 15,3 s = 4,6 m de desnivel a 0,30 m/s (§5 del plan). La bajada se camina y puede congestionarse |
| Demora | 49 s → **33 s** (31 m / 0,95): la escalera salió de la demora porque ahora se camina |
| Calle | Sin cambios: el pasajero de la calle aparece al pie de la escalera B3 (su tiempo de bajada no se modela; la tasa es la de llegada al vestíbulo) |
| 3D | Piso de calle y hall abierto sobre el subsuelo y la estación de la C (corte), losa del subsuelo a -4,60 m, escalones de B2 y B3, estación esquemática de la Línea C a -9,20 m (nivel -2 [SUP]: andén central y dos laterales de 7 m, dos vías, escalera desde la zona de escaleras del vestíbulo; la pared `paredDerechaCentro` sólo se dibuja en 2D para verla) |

Los resultados de producción con 49 s ya estaban pendientes; con este cambio hay que correr el piloto y la producción
igual. Diagrama de niveles: `figs/tpi-subte-estacion-niveles.png` (`datos/diagrama_estacion.py`).

### Equipamiento 3D del vestíbulo (2026-11-02)

`datos/vestibulo_3d.py` agrega el grupo `vestibulo3D` (sólo 3D) en `nivelVestibulo`, con objetos de la galería 3D de
AnyLogic (`AutoScale`, colores leídos del `.dae`): 30 molinetes `turnstile_open` sobre los divisores (rotación 270°,
como en el ejemplo oficial *Border Checkpoint*), tres puestos de boletería y la cabina de control (`cash_desk`), tres
máquinas de carga (`ticket_vending_machine_1`) y seis coches `subway_car` detenidos en la estación de la C. No cambia la
simulación: los molinetes siguen siendo el `ServiceWithLine` con los divisores como muros. Los `.dae` se copian con
`datos/copiar_figuras_3d.py` (no van al repo). Escala y orientación de cada objeto son las del IDE y se ajustan a ojo.
La profundidad de los andenes de la C no se encontró publicada: -9,20 m es un supuesto (un entrepiso más).

## Descenso por las puertas y andén caminado (2026-11-02)

Antes el pasaje aparecía en la cabecera del andén (`andenRoca0`-`6`) con una demora de 33 s y una dispersión de 145 s
que resumían la caminata por el andén. Ahora el andén se simula:

| Elemento | Detalle |
|---|---|
| Puertas | 21 por tren del lado del andén: 7 coches de 23 m (cabeza en X = -830) × 3 puertas a 1/6, 1/2 y 5/6 del coche (CSR del Roca: 3 puertas por lado). `xPuertaPed(puerta)` da X de -868 a -2402 |
| Punto de descenso | `pedSource` con `locationType = LOCATION_POINT`, nivel `nivelHall`, X = `xPuertaPed((nDesdeRocaPed - 1) % 21)` (puertas por turno, sin números aleatorios: E0 y E1 siguen idénticos) e Y = `yPuertaPed(andenActualPed)`, 0,8 m adentro del borde del andén que da a la vía del tren |
| Andenes | Muros `bordeAndenRoca0`-`6` (sólo 2D) en los bordes de los 7 andenes (X -2420 a -830), abiertos hacia la cabecera |
| Cabeceras | `hallCabecera0`-`5`: siluetas del plano de los edificios alineados con los pares de vías (X -727 a -553); entre ellos sigue el pasillo de cada andén hacia el hall |
| Obstáculos del hall | `hallVestuarioSOFSE`, `hallEstructuraCentral` (escaleras) y `hallBoleteriasSOFSE` redibujados con la silueta del plano (antes eran envolventes a mano) |
| Parámetros | `demoraAccesoRocaSeg` 33 → **10 s** (arribo → apertura de puertas [SUP]); `duracionDescargaSeg` 145 → **30 s** (descenso por las 21 puertas [SUP]; rango 45/30/20) |
| 3D | La circulación libre del hall arranca en los paragolpes (X -835): no hay muros del plano en el camino salvo dentro de los obstáculos `hall*` |

La dispersión con la que la oleada llega a la cabecera ya no es un supuesto: sale de caminar de 0 a ~155 m a 1,1-1,5 m/s
(0 a ~140 s, del orden de los 145 s que se usaban). Costo: más peatones simultáneos en los andenes; medir el tiempo de
corrida en el piloto.

## Días reales, trenes reales y escenarios E3/E13 (2026-11-04)

Cada réplica de `PeatonalCorridasApareadas` es ahora **un día hábil real** y no el día promedio. Los resultados
de producción anteriores no valen para este modelo; la planilla se regeneró vacía con el formato nuevo.

| Elemento | Qué hace |
|---|---|
| `diaSbasePed` (parámetro) | -1 = perfil medio `perfilPed15min` (como antes; lo usan las franjas visuales); -2 = día sorteado con la semilla (`mezclarSemillaPed(semilla, 4)` módulo 75), el mismo en los cuatro escenarios del par; >= 0 = día fijo |
| `perfilesDiasPed`, `fechasDiasPed` | Validaciones SBASE por ventana de los 75 días hábiles de mar-jun con servicio normal del Roca. Las embebe `datos/embeber_dias_sbase.py` desde `datos/sbase_dias_ventanas.csv` (que genera `scripts/sim/sbase-perfil.py --exportar-dias`) |
| `llegadasRealesPed` (parámetro) + `llegadasDiasPed`, `ramalesDiasPed` | Con un día SBASE, los trenes son las llegadas reales de ese día (Trenes Argentinos, `datos/solicitudes/sofse-2026-10-26/trenes-a-pc-mar-jun-2026.xlsx`, al minuto). Ramal 5 = Mar del Plata (tren 302). Se excluyen los 5 días con menos de 40 trenes (servicio interrumpido: 23/03, 07/04, 13/04, 26/05, 18/06) |
| Total del Roca | La acumulación por ramal pierde la gente que llega después del último tren de cada ramal y da 15 min al primero (en mediana un 3 % menos que el dato, hasta 11 %). Se reescala para que el total del día sea `proporcionRocaPed` × validaciones del día hasta las 09:30; la forma entre trenes no cambia |
| `cargaTrenPoissonPed` (parámetro) | El pasaje de cada tren es Poisson con media igual a la demanda acumulada de su ramal [SUP] (`poissonTrenPed`, generador `rngTrenesPed`). Con false, redondeo con arrastre como antes |
| `atrasoMaxRocaSeg` (parámetro) | Atraso uniforme [0, máx] sobre el horario oficial. Sólo para sensibilidad: con llegadas reales queda en 0 |
| Vía de cada tren | La primera libre a partir de `j % 7`; un tren ocupa la vía desde que aparece hasta que se retira (permanencia + 15 s). Con el horario oficial siempre queda la vía `j % 7`; con llegadas reales llegan hasta 7 trenes en 10 min. El verificador recorre los 75 días y ninguno pone dos trenes en la misma vía |
| `escenarioPed()` | E0 = 20, E1 = 22, E1B = 28; con validación rápida (moda < 2 s) E3 = 20 y E13 = 22. Ojo: una sensibilidad de E0 con moda < 2 s también sale etiquetada E3 |
| Salida | `filaResultadoPed` suma día SBASE, P90 de tránsito del Roca hasta la cola (embudo B2/pasillo) y CV de validaciones entre molinetes (20 campos). Las validaciones por ventana, simuladas y observadas del día, van a `<salida>_ventanas.csv` (filas `VENTANAS_PEATONAL`) |

**Experimento.** `PeatonalCorridasApareadas`: 120 corridas = 30 días × 4 escenarios (`index % 4`: E0, E1, E3,
E13), semilla `20260923 + index / 4`, `diaSbasePed = -2`, `llegadasRealesPed = true`, `cargaTrenPoissonPed = true`,
`atrasoMaxRocaSeg = 0`. Validación rápida de E3/E13: triangular (1,5; 1,8; 2,5) s [SUP].

**Análisis.** `cargar_corridas.py` carga cada alternativa en su hoja (`Corridas`/`Resumen` para E1,
`Corridas E3`/`Resumen E3`, `Corridas E13`/`Resumen E13`), exige el mismo día y la misma demanda en el par y
calcula los IC con Bonferroni k = 3 primarias × 3 comparaciones = 9. `analisis_corridas.py` imprime las tres
comparaciones y la covarianza E0-alternativa. `validacion_corridas.py` compara el caudal por ventana con el
día observado y el CV entre molinetes con SBASE (CV 0,56, máx/mín 13,6 entre los 21 molinetes del Principal).

**Proporción del Roca.** Se intentó estimar con `datos/estimar_proporcion_roca.py` (validaciones por ventana
contra trenes por ventana, con efecto fijo de día). No es identificable: el horario es casi igual todos los
días, los trenes por ventana sólo varían entre 4 y 5 y se confunden con la forma del pico (0,15, IC 95 %
[0,00; 0,28], 0,15-0,44 según el rezago, cambia de signo con tendencia cuadrática). Queda 0,80 [SUP].

**Pendiente.** Correr en el IDE: franja visual (ahora sigue con el perfil medio y el horario oficial) y un par
de `PeatonalCorridasApareadas`; medir el tiempo por corrida, que con 120 corridas manda en el cronograma.

## Accesos reales al subsuelo: escaleras del bloque central (2026-11-04)

La boca B2 (una escalera de 5 m al comienzo del pasillo) era un supuesto del grupo. El plano de Trenes Argentinos
dibuja escaleras mecánicas y fijas en el bloque central del hall, justo al oeste de donde arranca el pasillo
subterráneo de OSM: son los accesos reales a la plaza de transbordo (inferencia; el plano no rotula los destinos
y no hay plano del subsuelo). El piloto con días reales lo confirmaba: con una sola escalera el hall llegaba a
~2000 personas esperando y el caudal de 08:30-08:45 quedaba 13-33 % por debajo del observado.

| Elemento | Qué es |
|---|---|
| `escaleraNorte`, `escaleraSur` (nivelVestibulo) | Las dos escaleras mecánicas del plano (capa ESCALERA, tres por grupo): áreas en pendiente de 10,5 m × 2,8 m (X −385 a −280; Y 740-768 y 916-944), 4,6 m de desnivel, `maxSpeed` 0,685 m/s = 10,5 m a 0,30 m/s vertical ([SUP]). Las dos tienen el tope al oeste, en la muesca del bloque central, y el pie al este, en la plaza |
| `bocaNorteHall`, `bocaSurHall` (nivelHall) | Líneas verticales 1,2 m al oeste de la muesca del bloque central (X −397), frente al tope de cada escalera mecánica |
| `bocaNortePlaza`, `bocaSurPlaza` (nivelVestibulo) | Líneas a 0,6 m del tope de cada escalera, donde aparece quien baja |
| `plazaTransbordo` (muro, nivelVestibulo) | Plaza supuesta debajo del bloque (X −280 a −152, Y 660-1010), abierta al pasillo en X −152 entre Y 949 y 999; el lado oeste se abre al pie de cada escalera y la encierra en un bolsillo |
| `bajadaHall` (PedChangeLevel, antes `bajadaB2`) | Líneas dinámicas: `ped.accesoNortePed ? bocaNorteHall : bocaSurHall` y `... ? bocaNortePlaza : bocaSurPlaza` |
| `Pasajero.accesoNortePed` | Se fija al salir de `pedSource`: `ped.getY() < 840` (andenes al norte del centro del bloque: islas 2-3 a 8-9) |
| 3D (`datos/plano_3d.py`) | Escalones `escaleraNorte3D`/`escaleraSur3D`, piso `plazaTransbordo3D` y el piso del hall abierto sobre las escaleras |

La escalera curva del medio del bloque no se modela (no se sabe si baja). Hay que repetir el piloto: el tránsito
del Roca y el caudal por ventana deberían mejorar.

## Vista de MainPeatonal en 4 bloques (consigna del docente, 2026-11-04)

El docente pidió presentar el modelo en cuatro bloques: arriba, en una fila, **1 Variables**, **2 Medidas de
rendimiento** y **3 Lógica**; abajo y grande, **4** todo lo demás (la simulación animada). Cada bloque tiene un
recuadro de color con número, título y una línea que explica qué contiene; cada elemento tiene al lado qué es.

| Bloque | Ubicación (px) | Contenido |
|---|---|---|
| Título y guía de lectura | Y −1380 a −1180 | Nombre del modelo, cómo leerlo y el aviso sobre el plano |
| 1 Variables (azul) | X −2650 a −1150, Y −1240 a −120 | Escenario (molinetes, validación); configuración de la corrida; demo; demanda y trenes (datos reales); generadores aleatorios; supuestos [SUP]; estado interno |
| 2 Medidas de rendimiento (verde) | X −1110 a 390 | Primarias (P90, > 30 s, P90 del pico); secundarias; validación y salida; datos que se acumulan; **panel en vivo** (día, escenario, hora, P90, % > 30 s, cola, gente en tránsito, tránsito P90, validados) y los KPI que ya existían |
| 3 Lógica (naranja) | X 430 a 2230 | Diagrama de flujo del pasajero con una leyenda bajo cada bloque; trenes del Roca; eventos; funciones "al empezar" y "durante la corrida" |
| 4 Modelo espacial (gris) | X −2650 a 2230, Y −100 a 1780 | La animación sin cambios: andenes y trenes, hall, escaleras, subsuelo, pasillo, vestíbulo, ventana 3D y botones de cámara |

Lo arma un script de una sola vez (sólo mueve elementos y agrega recuadros y textos; no cambia la lógica). El
verificador exige que todo parámetro, variable, función, evento y bloque quede dentro del recuadro de su bloque y
arriba de la animación, y compila y ejecuta los textos del panel en vivo.

**Pendiente en el IDE (opcional, 1 minuto):** agregar cuatro *View Areas* (paleta Presentación) sobre los bloques,
para saltar entre ellos durante la defensa. No se escriben a mano porque ningún ejemplo de AnyLogic trae una para
copiar el formato. Durante la corrida, el panel en vivo queda arriba de la animación: se ve desplazando la vista.

**Producción en paralelo (2026-11-09).** `PeatonalCorridasApareadas` corre 40 corridas (10 días × 4 escenarios, el
n0 del procedimiento secuencial) con evaluaciones en paralelo: ~170 s por corrida en serie (≈ 1 h 50) y bastante
menos con varios núcleos, si la versión PLE lo permite. Con esos 10 días se calcula n* (`analisis_corridas.py`) y
se agregan días sólo si hace falta. En paralelo las filas del CSV salen en cualquier orden; el cargador las arma
por semilla y escenario.

**Corrección (2026-11-09).** La primera versión ponía las dos escaleras en vertical dentro de la plaza (X −270 a
−225), que no coincide con el plano. Las escaleras mecánicas reales son los dos grupos horizontales de la capa
ESCALERA que entran por las muescas oeste del bloque central (X −386 a −278); el modelo las usa ahora con el tope en
el hall al oeste y el pie en la plaza. Las escaleras fijas curvas del centro del bloque no se modelan (simplificación:
la gente baja por las mecánicas).

**Producción del 10/11 detenida y corrección.** La primera tanda en paralelo (día 20260924, los 4 escenarios)
tardó ~85 min y las 4 filas salieron `CSV_PEATONAL_INCOMPLETO`. Faltaban por procesar 5 (E0, E3), 10 (E13) y 14 (E1)
de 17457 pasajeros, trabados en el hall ("hall 14" hasta las 11:45), y la corrida seguía hasta el tope de 17900 s. Además,
el hall llegaba a ~1700 personas entre 08:00 y 09:15 y el P90 de tránsito del Roca a la cola era ~540 s: el acceso
volvía a frenar. Cambios:
- **Bocas de la escalera** (`bocaNorteHall/SurHall/NortePlaza/SurPlaza`) de 2,0 a 2,6 m, todo el ancho útil de cada
  grupo (Y 741–767 y 917–943).
- **Cierre por atasco** (`controlAtascoPed`, llamado por `progresoPed` cada 15 min): pasadas las 09:30, si en un
  intervalo no salió nadie y quedan a lo sumo máx(20; 0,5 %) adentro, se cuentan en `nAtascadosPed`, se excluyen de las
  medidas y la corrida emite su fila `CSV_PEATONAL` normal (el drenaje final queda como cota inferior). La cantidad
  va al final de la fila `VENTANAS_PEATONAL` (campo 24). Con más trabados la corrida sigue saliendo incompleta.
- Las 4 filas descartadas quedan en `corridas_peatonales_descartadas_2026-11-10.csv` (sin versionar).

**Ruteo sin peso de densidad (10/11).** La segunda producción (10 corridas en paralelo) llegaba a las 07:45 simuladas
en 771–1199 s de reloj y a las 08:15 en ~1 h 45 min. Un muestreo de hilos del JVM (12 volcados con `jcmd
Thread.print`) mostró el 87 % del tiempo en `AStar`/`NavMeshGraphPathFinder` llamados por `PedGoTo`: cada peatón
recalcula su ruta pesando la densidad (`PedSettings.aStarDensityModifier`, 10 por defecto). Es un parámetro estático
(cambiarlo en el arranque da "cannot be changed dynamically"), así que `MainPeatonal` tiene un elemento Pedestrian
Settings (`pedSettings`) con el valor 0: los peatones van por el camino más corto. No cambia decisiones del modelo (la escalera la fija el lado del hall y el molinete la elección de cola) y vale
igual para los 4 escenarios. Se declara como simplificación.

## Mapa de calor (2026-11-09)

Un `DensityMap` de la Pedestrian Library por nivel (molde del ejemplo oficial *Subway Entrance Hall*):
`mapaCalorHall` (andenes, hall y bocas de las escaleras) y `mapaCalorSubsuelo` (plaza de transbordo, pasillo y
vestíbulo). Muestra la **densidad máxima de la corrida completa**, escala logarítmica, con densidad crítica de
1,5 peatones/m² (rojo). Sirve para señalar dónde se forma la congestión: frente a las escaleras del bloque
central, en las escaleras y el pasillo, y frente a los molinetes. Se ve en la franja visual; para el informe,
captura al final de `PeatonalFranjaVisualE0` y `PeatonalFranjaVisualE1`.
