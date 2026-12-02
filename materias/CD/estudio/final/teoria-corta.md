# Comunicación de Datos — Teoría corta para el final

> **CD · final · teoría.** Sólo lo que tomaron en las últimas cuatro mesas (04/2025, 08/2025, 03/2026 y 05/2026), más las preguntas a las que conviene apostarle.
>
> **Cómo se toma:** 3 preguntas para desarrollar. **La 1 y la 3 salieron en las cuatro mesas**; la 2 rota.
>
> Versión larga, con todas las variantes: `preguntero-teoria.md`.

| | 04/25 | 08/25 | 03/26 | 05/26 |
|---|:-:|:-:|:-:|:-:|
| **1 · Modulación digital por una red analógica** | ✔ | ✔ | ✔ | ✔ |
| **2 · La que rota** | códigos | códigos | inf. mutua | FDM / TDM |
| **3 · Medios de acceso** | ✔ | ✔ | ✔ | ✔ |

**Orden para estudiar:**

1. **Secciones 1 y 3**: salen siempre.
2. **Sección 2**: las cuatro opciones de la que rota, empezando por códigos (2a) y detección de errores (2d).
3. **Sección 4**: las apuestas, empezando por PCM (4.1) y tasas (4.2), que además repasan la teoría de los dos problemas fijos de la práctica.

---

## 1. Modulación de mensajes digitales por una red analógica

> **Cómo la preguntan:** "¿Qué tipos de modulación se aplican para transmitir mensajes digitales por una red que transporta señales analógicas? ¿Cómo se aumenta la velocidad? ¿Cuál es su principal aplicación? Hacer todas las gráficas." En 03/2026: "Enumerar al menos 5 técnicas".
>
> **Salió:** en las cuatro mesas.

### a) Los tipos

Los bits **modulan una portadora analógica senoidal de alta frecuencia**, cambiando uno de sus parámetros.

| Técnica | Qué varía | Cómo distingue el 1 del 0 |
|---|---|---|
| **ASK** | la **amplitud** | hay portadora / no hay. Muy sensible al ruido |
| **FSK** | la **frecuencia** | una frecuencia para cada valor |
| **PSK** | la **fase** | salto de 180° en cada cambio. Más información que FSK en el mismo ancho de banda |
| **QPSK** | la fase, con 4 valores | 2 bits por símbolo |
| **QAM** | la fase **y** la amplitud | 4 fases × 2 amplitudes = 8 estados = 3 bits por símbolo |

![Una misma secuencia de bits modulada en ASK, FSK y PSK](../../figs/cd-modulaciones.png)

*Figura 1. La gráfica que piden: los mismos bits en ASK, FSK y PSK.*

### b) Cómo se aumenta la velocidad

Con **modulación multinivel**: más estados por símbolo. Como

$$R = s \cdot \log_2 \mu$$

con los **mismos baudios** ($s$) **y el mismo ancho de banda**, cada símbolo lleva más bits. El límite lo pone el ruido: con más estados, quedan más juntos y se confunden más (Shannon).

![Constelaciones BPSK, QPSK y QAM-16 con los mismos baudios](../../figs/cd-constelacion.png)

*Figura 2. Mismos baudios, más bits por símbolo: 1 en BPSK, 2 en QPSK y 4 en QAM‑16.*

### c) La aplicación

El **MODEM** (modulador‑demodulador): lleva los datos de la computadora (digital) por la **línea telefónica** (analógica), con un módem en cada punta. Hoy el caso es **ADSL**, que usa QAM.

```
PC ─ digital ─► MODEM ─ analógica ─► red telefónica ─► MODEM ─ digital ─► PC
```

---

## 2. La que rota (estudiá las cuatro)

### 2a. Códigos: unívoco, instantáneo, compacto, Kraft y cota inferior

> **Salió:** 04/2025 y 08/2025, y en todos los finales de 2020–2021. Es lo más frecuente en toda la historia de la materia.

- **Unívoco:** a **cualquier secuencia de palabras código le corresponde una sola secuencia de símbolos** de la fuente.
- **Instantáneo:** se decodifica **sin esperar la palabra siguiente**. Condición necesaria y suficiente: **ninguna palabra es prefijo de otra**. Ejemplo: `0, 10, 110, 111`.
- **Compacto:** el código instantáneo de **menor longitud media** $L = \sum P_i \, l_i$ para esa fuente y ese alfabeto. Se construye con **Huffman**: a mayor probabilidad, palabra más corta.
- **Inecuación de Kraft:** si $\sum r^{-l_i} \le 1$, **existe** un código instantáneo con esas longitudes.
- **Cota inferior de la longitud media:** $L \ge H_r(S)$. Ningún código usa menos dígitos por símbolo que la entropía de la fuente. Hay igualdad si las probabilidades son potencias de $1/r$.

Las clases están anidadas: **instantáneo ⊂ unívoco ⊂ no singular**.

> **Ojo con Kraft:** dice que *existe* un código instantáneo con esas longitudes, no que *todo* código que la cumpla lo sea. `0, 00, 11` la cumple ($\tfrac12 + \tfrac14 + \tfrac14 = 1$) y no es instantáneo, porque `0` es prefijo de `00`.

### 2b. Información mutua y canal binario simétrico

> **Salió:** 03/2026, y en 4 finales de 2020–2021.

- **Información mutua:** la información que **en promedio llega efectivamente** al receptor por cada símbolo emitido. Es la incertidumbre de la salida menos la que agrega el ruido:

$$I(A,B) = H(B) - H(B/A)$$

- **Canal binario simétrico:** 2 entradas, 2 salidas y la **misma probabilidad de error $p$** para los dos símbolos: $P(b_2/a_1) = P(b_1/a_2) = p$.

### 2c. FDM contra TDM

> **Cómo la preguntan:** "¿En qué método de multiplexación cada señal ocupa un ancho de banda determinado en el canal y en cuál no? ¿Por qué? Realizar gráficas."
>
> **Salió:** 05/2026, y en 5 finales de 2020–2021.

**Multiplexar** es mandar varias señales por un mismo canal. Se reparte por frecuencia o por tiempo.

**La respuesta directa:** en **FDM** cada señal ocupa un ancho de banda determinado; en **TDM** no, porque cada señal usa todo el ancho de banda del canal, pero sólo durante su turno.

**FDM: multiplexación por división de frecuencia**

- Cada señal **modula una portadora distinta** (en AM), así que queda en **su propia banda de frecuencias**.
- Todas viajan **al mismo tiempo**, una al lado de la otra.
- Entre bandas se dejan **bandas de guarda**. En el receptor, **filtros pasabanda** separan las señales.
- **Ancho de banda** para $N$ señales de ancho $W$: $N \cdot 2W$ con doble banda lateral, o $N \cdot W$ con **banda lateral única (BLU)**.
- **Para duplicar las señales en el mismo canal:** usar **BLU**, que ocupa la mitad.
- Ejemplos: radio AM y FM, y **ADSL**, que separa voz, subida y bajada por frecuencia en el mismo par de cobre.

**TDM: multiplexación por división de tiempo**

- Cada señal se **muestrea** (Nyquist: $f_s \ge 2 f_{max}$) y las muestras se **intercalan en una trama**, una ranura para cada una.
- En su ranura, cada señal usa **todo el ancho de banda**.
- La trama dura $T_s = 1/f_s$ y lleva **muestras de control** (sincronismo y señalización).
- **Ancho de banda:** $B_w = 1/\tau = N \cdot n \cdot 2 f_{max}$.
- Ejemplo: telefonía digital, con la trama **E1 de 30 + 2 canales** a 2,048 Mbps.

![FDM contra TDM en el plano frecuencia-tiempo, y debajo el reparto de bandas de ADSL](../../figs/cd-fdm-tdm-adsl.png)

*Figura 3. FDM corta el canal en franjas horizontales (cada señal tiene una banda todo el tiempo); TDM, en franjas verticales (cada señal tiene todo el ancho de banda durante un turno). Abajo, ADSL como ejemplo real de FDM.*

| | **FDM** | **TDM** |
|---|---|---|
| Qué reparte | la frecuencia | el tiempo |
| Cada señal ocupa | **una banda fija**, todo el tiempo | **todo el ancho de banda**, en su ranura |
| Simultaneidad | todas a la vez | por turnos, en una trama |
| Tipo de señal | analógica (AM) | digital (PCM) |
| Necesita | portadoras, filtros y bandas de guarda | muestreo y sincronismo de trama |
| Problema típico | interferencia entre bandas vecinas | pérdida de sincronismo |
| Ejemplos | radio, ADSL | telefonía digital, E1 |

### 2d. Detección y corrección de errores

> **Cómo la preguntan:** "Concepto de síndrome. ¿Cuál es la condición para detectar y corregir errores simples?", "¿Qué es la distancia de un código? ¿Qué inconveniente tiene la distancia mínima 1?", "¿Qué es la familia de errores de un síndrome?"
>
> **Salió:** en 5 finales de 2020–2021 (distancia), en 3 (síndrome) y en uno de los de 2005 que llevó el profesor. No salió en 2025–2026, así que es candidata para la próxima.

**La idea:** para detectar o corregir errores hay que **agregar redundancia**, es decir, bits de control además de los de información. Cuanta más redundancia, más errores se detectan, pero baja el rendimiento.

**Distancia**

- **Distancia** (de Hamming) entre dos palabras: la **cantidad de dígitos en que difieren**. Por ejemplo, $d(011, 100) = 3$.
- **Distancia mínima** $d_{min}$: la menor distancia entre dos palabras del código.
- **El problema de $d_{min} = 1$:** con un error simple, una palabra **se convierte en otra palabra del mismo código**, y el receptor no se da cuenta.
- **Regla:** para **detectar** $e$ errores hace falta $d_{min} \ge e + 1$; para **corregir** $t$ errores, $d_{min} \ge 2t + 1$.

**Paridad y Hamming**

- **Bit de paridad:** se agrega un bit para que la cantidad de unos sea par. Da $d_{min} = 2$: **detecta** un error simple pero no sabe dónde está.
- **Hamming (paridad por zonas):** varios bits de control, cada uno vigila una zona de los bits de información. Según qué controles fallen, se sabe **qué bit** cambió y se lo corrige. Da $d_{min} = 3$: **corrige** un error simple.
- **Cuántos bits de control hacen falta** para corregir un error simple con $m$ bits de información y $k$ de control: $2^k \ge m + k + 1$. Por ejemplo, con 4 de información hacen falta 3 de control: Hamming (7,4).

![Hamming (7,4) con tres círculos: cada bit de control vigila una zona; al invertirse I1 fallan C1 y C2](../../figs/cd-hamming-venn.png)

*Figura 4. Se transmite 1000 110 y llega 1010 110. Al recalcular, fallan C₁ y C₂: el único bit que comparten sólo esas dos zonas es I₁, y se lo invierte.*

**Códigos lineales y síndrome**

- Un **código lineal** (de grupo) se define con dos matrices: la **generadora $G$**, cuyas filas son una base del código (vectores linealmente independientes), y la **de control de paridad $H$**, que cumple $v \cdot H^T = 0$ para toda palabra $v$ del código.
- **Síndrome:** el resultado de **multiplicar la palabra recibida por $H$ transpuesta**, $S = v' \cdot H^T$.
  - Si $S = 0$, la palabra pertenece al código.
  - Si $S \ne 0$, hubo error, y el síndrome **indica cuál fue**: depende sólo del error, no de la palabra transmitida.
- **Condición para corregir un error simple en cualquier dígito:** cada error simple tiene que dar un **síndrome distinto y no nulo**. Equivale a que **las columnas de $H$ sean todas distintas y no nulas**.
- **Familia de un síndrome:** **todos** los errores (simples, dobles y de cualquier orden) que dan ese mismo síndrome. Se corrige el más probable, el de menor peso.
- **Errores no detectables:** los que coinciden con una palabra del código, porque dan síndrome 0.

> **Ojo:** en el multiple choice, la familia son "**todos** los errores", no "sólo simples y dobles". Y el síndrome se calcula con la matriz **de control de paridad transpuesta**, no con la generadora.

---

## 3. Medios de acceso

> **Cómo la preguntan:** "Indicar las características (ventajas y desventajas) de par telefónico, fibra óptica, radioenlace y satélite. Elegir un medio de acceso para su empresa si se encuentra en…" En 05/2026, con casos con nombre propio.
>
> **Salió:** en las cuatro mesas.

### a) Características

| Medio | A favor | En contra |
|---|---|---|
| **Par telefónico** (+ HDSL) | barato; ya está tendido en la ciudad | poco ancho de banda; empeora con la distancia y el ruido |
| **Fibra óptica** | enorme ancho de banda; **inmune a interferencias** | caro de tender; sólo llega donde hay red |
| **Radioenlace** | sin obra de tendido; rápido de instalar | necesita **visión directa**, mástil y espacio; lo afecta la lluvia |
| **Satélite** | llega a **cualquier lado** | **latencia alta**; caro; ancho de banda limitado |

### b) Elección

Se decide por **zona** y **velocidad**. Si te dan el dato, sumá **espacio físico**, **permanencia** y **segurización** (respaldo).

| Caso | Medio |
|---|---|
| Montañosa (sierras, selva), baja velocidad | **Satélite** |
| Urbana, baja velocidad | **Par telefónico + HDSL** |
| Urbana, alta velocidad | **Fibra óptica** |
| Suburbana, alta velocidad | **Fibra óptica** (en anillo si piden respaldo) |
| Suburbana, baja velocidad, **con espacio físico** | **Radioenlace** |
| Rural, alta velocidad | **Fibra óptica**, con radioenlace de respaldo |
| Dos sitios a 1 km en el campo, punto a punto | **Radioenlace punto a punto** |

![Árbol de decisión del medio de acceso según zona, velocidad, espacio y permanencia](../../figs/cd-medio-acceso.png)

*Figura 5. El razonamiento completo. Si la consigna no da un dato, escribí el supuesto.*

> **La justificación en una línea:** la **fibra** cuando manda el ancho de banda y hay red cerca; el **radioenlace** cuando no hay red pero sí visión directa y lugar para el mástil; el **satélite** cuando no hay ni red ni visión directa.

---

## 4. Si me la juego: las que agregaría

La pregunta 2 ya rotó por códigos, información mutua y FDM/TDM. Además de detección de errores (2d), estas son las que pondría, de más a menos probable. Las elegí porque salieron en muchos finales anteriores y porque se apoyan en los problemas que toman siempre en la práctica.

### 4.1 ¿Qué hay que hacer primero para digitalizar un mensaje analógico? ¿Qué es PCM?

> **Por qué:** salió en 5 finales viejos y es la teoría del problema de PCM.

- **Primero se muestrea.** Por el **teorema de Nyquist**, $f_s \ge 2 f_{max}$: así se puede reconstruir la señal sin superposición (aliasing).
- **PCM** (modulación por pulsos codificados), en tres pasos:
  1. **muestreo:** pulsos PAM;
  2. **cuantificación:** cada muestra se redondea a uno de $2^n$ niveles;
  3. **codificación:** cada nivel se escribe con $n$ dígitos binarios.
- Después las muestras se multiplexan en una trama **TDM**.

### 4.2 Entropía, tasa de información, tasa de dígitos y velocidad de señalización. Dar ejemplos

> **Por qué:** salió en 5 finales viejos y en uno de 2005, y es la teoría del problema de multinivel.

| Concepto | Qué es | Fórmula y unidad |
|---|---|---|
| **Entropía** $H$ | información media por símbolo; máxima con símbolos equiprobables | $\sum P_i \log_2 (1/P_i)$ · bit/símbolo |
| **Tasa de información** $R$ | información **promedio** por segundo | $R = r \cdot H$ · bps |
| **Tasa de dígitos** $r$ | dígitos transmitidos por segundo, informen o no | $N/T$ · dígitos/s |
| **Velocidad de señalización** $s$ | inversa del pulso **más corto** | $1/\tau_{min}$ · baudios |

**Ejemplo (la teleimpresora):** un arranque y 5 pulsos de información de 20 ms, más una parada de 30 ms. Da $s = 50$ baudios, $r = 46{,}7$ dígitos/s y $R = 33{,}3$ bps.

### 4.3 Modulación de amplitud: bandas laterales, banda lateral única y portadora suprimida

> **Por qué:** salió en 5 finales viejos y va de la mano con FDM.

- **AM:** la **amplitud de la portadora varía según el mensaje**.
- En el espectro aparecen la portadora y **dos bandas laterales**, cada una copia del mensaje: **el mensaje está en las bandas laterales**.
- **Doble banda lateral** ocupa $2W$; **banda lateral única (BLU)** ocupa $W$.
- **Portadora suprimida:** no se transmite la portadora, que no lleva información, y se ahorra potencia.

### 4.4 Punto de saturación de una cola cerrada. Graficar

> **Por qué:** salió en 2 finales viejos y en uno de 2005.

- $N$ terminales "piensan" un tiempo $Z$ y mandan pedidos a una CPU que tarda $S$ en atenderlos.
- **Punto de saturación:** $N^* = (Z + S)/S$, la **cantidad de terminales** a partir de la cual la CPU se satura.
- Antes de $N^*$, el tiempo de respuesta es casi $S$. Después, **crece en forma lineal** con cada terminal nueva.
- **Gráfica:** tiempo de respuesta contra $N$. Tiene una asíntota horizontal en $S$ y una recta de pendiente $S$, que se cortan en $N^*$.
