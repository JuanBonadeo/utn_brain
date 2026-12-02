# Podcast CD 9 — Repaso de teoría: las 12 preguntas del final

Fuente para un episodio de podcast de repaso. Materia: Comunicación de Datos (UTN Facultad Regional Rosario, Ingeniería en Sistemas, 3.er año). En el final, la teoría son 3 preguntas para desarrollar: la de modulación digital y la de medios de acceso salieron en las cuatro últimas mesas; la segunda rota entre códigos, información mutua y canal binario, FDM y TDM, y detección de errores. Las respuestas son las que hay que escribir en el examen.

## 1. ¿Qué tipos de modulación se aplican para transmitir mensajes digitales por una red que transporta señales analógicas? ¿Cómo se aumenta la velocidad? ¿Cuál es su principal aplicación? Hacer las gráficas

**Tipos.** Los bits **modulan una portadora analógica senoidal de alta frecuencia**, cambiando uno de sus parámetros:

La portadora es una onda senoidal cortada en intervalos iguales, uno por bit. En cada intervalo se le cambia **una sola característica** según el bit, y el receptor mira esa característica para decidir:

| Técnica | Qué varía | 1 | 0 | El receptor se pregunta |
|---|---|---|---|---|
| **ASK** | la **amplitud** | hay onda (amplitud A) | no hay onda: línea plana | ¿hay señal? |
| **FSK** | la **frecuencia** | onda rápida $f_1$: muchos ciclos | onda lenta $f_0$: pocos ciclos | ¿rápida o lenta? |
| **PSK** | la **fase** | onda normal (0°): arranca subiendo | onda invertida (180°): arranca bajando | ¿derecha o dada vuelta? |

- **ASK:** es como prender y apagar una linterna. El ruido también cambia la amplitud, así que es la más sensible al ruido; la cátedra dice que "actualmente no se usa".
- **FSK:** la amplitud es siempre la misma, así que el ruido la afecta menos. El receptor usa dos filtros, uno en cada frecuencia: equivale a dos ASK superpuestas.
- **PSK:** la frecuencia y la amplitud no cambian. Donde el bit cambia, la onda pega un **salto de 180°**. Como las dos ondas se ven iguales, el receptor necesita una portadora de referencia: se demodula sólo en forma coherente. Da más información que FSK en el mismo ancho de banda.
- **QPSK:** usa **4 fases** (0°, 90°, 180° y 270°), y cada una representa **2 bits** (00, 01, 11 y 10).
- **QAM:** combina **fase y amplitud**. Con 4 fases × 2 amplitudes = 8 estados, cada intervalo lleva **3 bits**.

**Cómo se aumenta la velocidad.** Con **modulación multinivel**: más estados por símbolo. Como

$$R = s \cdot \log_2 \mu$$

con los **mismos baudios** ($s$) **y el mismo ancho de banda**, cada símbolo lleva más bits. El límite lo pone el ruido: con más estados, quedan más juntos y se confunden más (Shannon).

**Aplicación.** El **MODEM** (modulador‑demodulador): lleva los datos de la computadora (digital) por la **línea telefónica** (analógica), con un módem en cada punta. Hoy, **ADSL**, que usa QAM.

```
PC ─ digital ─► MODEM ─ analógica ─► red telefónica ─► MODEM ─ digital ─► PC
```

---

## 2. Indicar las características (ventajas y desventajas) de los medios de acceso: par telefónico, fibra óptica, radioenlace y satélite

| Medio | A favor | En contra |
|---|---|---|
| **Par telefónico** (+ HDSL) | barato; ya está tendido en la ciudad | poco ancho de banda; empeora con la distancia y el ruido |
| **Fibra óptica** | enorme ancho de banda; **inmune a interferencias** | caro de tender; sólo llega donde hay red |
| **Radioenlace** | sin obra de tendido; rápido de instalar | necesita **visión directa**, mástil y espacio; lo afecta la lluvia |
| **Satélite** | llega a **cualquier lado** | **latencia alta**; caro; ancho de banda limitado |

---

## 3. ¿Qué medio de acceso elegiría para su empresa en cada caso?

Se decide por **zona** y **velocidad**. Si el enunciado lo da, se suman **espacio físico**, **permanencia** y **segurización** (respaldo).

| Caso | Medio |
|---|---|
| Montañosa (sierras, selva), baja velocidad | **Satélite** |
| Urbana, baja velocidad | **Par telefónico + HDSL** |
| Urbana, alta velocidad | **Fibra óptica** |
| Suburbana, alta velocidad | **Fibra óptica** (en anillo si piden respaldo) |
| Suburbana, baja velocidad, **con espacio físico** | **Radioenlace** |
| Rural, alta velocidad | **Fibra óptica**, con radioenlace de respaldo |
| Dos sitios a 1 km en el campo, punto a punto | **Radioenlace punto a punto** |

**La justificación:** la **fibra** cuando manda el ancho de banda y hay red cerca; el **radioenlace** cuando no hay red pero sí visión directa y lugar para el mástil; el **satélite** cuando no hay ni red ni visión directa.

---

## 4. Explicar código unívoco, código instantáneo y código compacto, la inecuación de Kraft y la cota inferior de la longitud media

- **Unívoco:** a **cualquier secuencia de palabras código le corresponde una sola secuencia de símbolos** de la fuente.
- **Instantáneo:** se decodifica **sin esperar la palabra siguiente**. Condición necesaria y suficiente: **ninguna palabra es prefijo de otra**. Ejemplo: `0, 10, 110, 111`.
- **Compacto:** el código instantáneo de **menor longitud media** $L = \sum P_i \, l_i$ para esa fuente y ese alfabeto. Se construye con **Huffman**: a mayor probabilidad, palabra más corta.
- **Inecuación de Kraft:** si $\sum r^{-l_i} \le 1$, **existe** un código instantáneo con esas longitudes. No dice que *todo* código que la cumpla lo sea: `0, 00, 11` la cumple ($\tfrac12 + \tfrac14 + \tfrac14 = 1$) y no es instantáneo, porque `0` es prefijo de `00`.
- **Longitud media $L$:** cuántos dígitos se usan **en promedio** por cada símbolo. Se calcula como $L = \sum P_i \, l_i$ (probabilidad de cada símbolo por el largo de su palabra). Ejemplo: con probabilidades 0,5; 0,25; 0,125; 0,125 y el código `0, 10, 110, 111`, $L = 1{,}75$ dígitos por símbolo: si se mandan 100 símbolos, se usan 175 dígitos.
- **Cota inferior de la longitud media:** $L \ge H_r(S)$. **En promedio**, ningún código usa menos dígitos por símbolo que la entropía de la fuente, porque cada dígito binario transporta como máximo un bit de información. Una palabra suelta puede ser más corta que la información de su símbolo, pero el promedio nunca baja de $H$. Hay igualdad si las probabilidades son potencias de $1/r$ (en el ejemplo, $L = H = 1{,}75$).

Las clases están anidadas: **instantáneo ⊂ unívoco ⊂ no singular**.

---

## 5. Explicar el concepto de información mutua y de canal binario simétrico

- **Información mutua:** la información que **en promedio llega efectivamente** al receptor por cada símbolo emitido. Es la incertidumbre de la salida menos la que agrega el ruido:

$$I(A,B) = H(B) - H(B/A)$$

- **Canal binario simétrico:** es el modelo más simple de un canal con ruido y sin memoria. Tiene **dos símbolos de entrada** ($a_1$, $a_2$) y **dos de salida** ($b_1$, $b_2$). El canal puede equivocarse: con probabilidad $p$ se recibe el símbolo contrario al enviado y con probabilidad $1-p$ se acierta. Es **simétrico** porque la probabilidad de error $p$ es **la misma para los dos símbolos**: $P(b_2/a_1) = P(b_1/a_2) = p$ y $P(b_1/a_1) = P(b_2/a_2) = 1-p$. Se representa con una matriz de 2 × 2 (aciertos en la diagonal, errores fuera) o con un diagrama de flechas rectas (aciertos) y cruzadas (errores).
- Su **entropía de canal** es $H(B/A) = H(p)$ y no depende de la fuente. Con $p = 0$ el canal es perfecto; con $p = 0{,}5$ la salida es como tirar una moneda y no pasa información; con $p = 1$ invierte todos los bits.
- **Ejemplo de los finales:** $P(a_1) = 0{,}65$ y $P(b_1/a_1) = 0{,}75$, o sea $p = 0{,}25$. Da $H(B) = 0{,}984$, $H(B/A) = 0{,}811$ e $I(A,B) = 0{,}172$ bit: la fuente manda 0,934 bit por símbolo, pero el canal deja pasar sólo 0,172.

---

## 6. ¿En qué método de multiplexación cada señal ocupa un ancho de banda determinado en el canal y en cuál no? ¿Por qué? Graficar

**Multiplexar** es mandar varias señales por un mismo canal, repartiéndolo por frecuencia o por tiempo. En **FDM** cada señal ocupa un ancho de banda determinado; en **TDM** no, porque cada señal usa todo el ancho de banda del canal, pero sólo durante su turno.

**FDM: multiplexación por división de frecuencia**

- Cada señal **modula una portadora distinta** (en AM), así que queda en **su propia banda de frecuencias**.
- Todas viajan **al mismo tiempo**, una al lado de la otra.
- Entre bandas se dejan **bandas de guarda**. En el receptor, **filtros pasabanda** separan las señales.
- **Ancho de banda** para $N$ señales de ancho $W$: $N \cdot 2W$ con doble banda lateral, o $N \cdot W$ con **banda lateral única (BLU)**.
- Para **duplicar las señales** en el mismo canal se usa **BLU**, que ocupa la mitad.
- Ejemplos: radio AM y FM, y **ADSL**, que separa voz, subida y bajada por frecuencia en el mismo par de cobre.

**TDM: multiplexación por división de tiempo**

- Cada señal se **muestrea** (Nyquist: $f_s \ge 2 f_{max}$) y las muestras se **intercalan en una trama**, una ranura para cada una.
- En su ranura, cada señal usa **todo el ancho de banda**.
- La trama dura $T_s = 1/f_s$ y lleva **muestras de control** (sincronismo y señalización).
- **Ancho de banda:** $B_w = 1/\tau = N \cdot n \cdot 2 f_{max}$.
- Ejemplo: telefonía digital, con la trama **E1 de 30 + 2 canales** a 2,048 Mbps.

| | **FDM** | **TDM** |
|---|---|---|
| Qué reparte | la frecuencia | el tiempo |
| Cada señal ocupa | **una banda fija**, todo el tiempo | **todo el ancho de banda**, en su ranura |
| Simultaneidad | todas a la vez | por turnos, en una trama |
| Tipo de señal | analógica (AM) | digital (PCM) |
| Necesita | portadoras, filtros y bandas de guarda | muestreo y sincronismo de trama |
| Problema típico | interferencia entre bandas vecinas | pérdida de sincronismo |
| Ejemplos | radio, ADSL | telefonía digital, E1 |

---

## 7. ¿Qué es la distancia de un código? ¿Qué inconveniente tiene la distancia mínima 1? ¿Cómo se detectan y corrigen errores?

Para detectar o corregir errores hay que **agregar redundancia**: bits de control además de los de información. Cuanta más redundancia, más errores se detectan, pero baja el rendimiento.

- **Distancia** (de Hamming) entre dos palabras: la **cantidad de dígitos en que difieren**. Por ejemplo, $d(011, 100) = 3$.
- **Distancia mínima** $d_{min}$: la menor distancia entre dos palabras del código.
- **El inconveniente de $d_{min} = 1$:** con un error simple, una palabra **se convierte en otra palabra del mismo código**, y el receptor no se da cuenta.
- **Regla:** para **detectar** $e$ errores hace falta $d_{min} \ge e + 1$; para **corregir** $t$ errores, $d_{min} \ge 2t + 1$.
- **Bit de paridad:** se agrega un bit para que la cantidad de unos sea par. Da $d_{min} = 2$: **detecta** un error simple pero no sabe dónde está.
- **Hamming (paridad por zonas):** varios bits de control, cada uno vigila una zona de los bits de información. Según qué controles fallen, se sabe **qué bit** cambió y se lo corrige. Da $d_{min} = 3$: **corrige** un error simple.
- **Bits de control necesarios** para corregir un error simple con $m$ bits de información y $k$ de control: $2^k \ge m + k + 1$. Con 4 de información hacen falta 3: Hamming (7,4).

---

## 8. Concepto de síndrome. ¿Cuál es la condición para corregir errores simples? ¿Qué es la familia de errores de un síndrome?

- Un **código lineal** (de grupo) se define con dos matrices: la **generadora $G$**, cuyas filas son una base del código (vectores linealmente independientes), y la **de control de paridad $H$**, que cumple $v \cdot H^T = 0$ para toda palabra $v$ del código.
- **Síndrome:** el resultado de **multiplicar la palabra recibida por la matriz de control de paridad transpuesta**, $S = v' \cdot H^T$.
  - Si $S = 0$, la palabra pertenece al código.
  - Si $S \ne 0$, hubo error, y el síndrome **indica cuál fue**: depende sólo del error, no de la palabra transmitida.
- **Condición para corregir un error simple en cualquier dígito:** cada error simple tiene que dar un **síndrome distinto y no nulo**. Equivale a que **las columnas de $H$ sean todas distintas y no nulas**.
- **Familia de un síndrome:** **todos** los errores (simples, dobles y de cualquier orden) que dan ese mismo síndrome. Se corrige el más probable, el de menor peso.
- **Errores no detectables:** los que coinciden con una palabra del código, porque dan síndrome 0.

---

## 9. ¿Qué hay que hacer primero para digitalizar un mensaje analógico? ¿Qué es PCM?

- **Primero se muestrea.** Por el **teorema de Nyquist**, $f_s \ge 2 f_{max}$: así se puede reconstruir la señal sin superposición (aliasing).
- **PCM** (modulación por pulsos codificados), en tres pasos:
  1. **muestreo:** pulsos PAM;
  2. **cuantificación:** cada muestra se redondea a uno de $2^n$ niveles;
  3. **codificación:** cada nivel se escribe con $n$ dígitos binarios.
- Después las muestras se multiplexan en una trama **TDM**.

---

## 10. Concepto de entropía, tasa de información, tasa de dígitos y velocidad de señalización. Dar ejemplos

| Concepto | Qué es | Fórmula y unidad |
|---|---|---|
| **Entropía** $H$ | información media por símbolo; máxima con símbolos equiprobables | $\sum P_i \log_2 (1/P_i)$ · bit/símbolo |
| **Tasa de información** $R$ | información **promedio** por segundo | $R = r \cdot H$ · bps |
| **Tasa de dígitos** $r$ | dígitos transmitidos por segundo, informen o no | $N/T$ · dígitos/s |
| **Velocidad de señalización** $s$ | inversa del pulso **más corto** | $1/\tau_{min}$ · baudios |

**Ejemplo (la teleimpresora):** un arranque y 5 pulsos de información de 20 ms, más una parada de 30 ms. Da $s = 50$ baudios, $r = 46{,}7$ dígitos/s y $R = 33{,}3$ bps.

---

## 11. Explicar la modulación de amplitud: bandas laterales, banda lateral única y portadora suprimida

- **AM:** la **amplitud de la portadora varía según el mensaje**.
- En el espectro aparecen la portadora y **dos bandas laterales**, cada una copia del mensaje: **el mensaje está en las bandas laterales**.
- **Doble banda lateral** ocupa $2W$; **banda lateral única (BLU)** ocupa $W$.
- **Portadora suprimida:** no se transmite la portadora, que no lleva información, y se ahorra potencia.

---

## 12. Explicar el punto de saturación de un sistema de cola cerrada. Graficar

- $N$ terminales "piensan" un tiempo $Z$ y mandan pedidos a una CPU que tarda $S$ en atenderlos.
- **Punto de saturación:** $N^* = (Z + S)/S$, la **cantidad de terminales** a partir de la cual la CPU se satura.
- Antes de $N^*$, el tiempo de respuesta es casi $S$. Después, **crece en forma lineal** con cada terminal nueva.
- **Gráfica:** tiempo de respuesta contra $N$. Tiene una asíntota horizontal en $S$ y una recta de pendiente $S$, que se cortan en $N^*$.