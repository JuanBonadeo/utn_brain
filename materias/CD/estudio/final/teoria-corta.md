# Comunicación de Datos — Teoría corta para el final

> **Sólo lo que tomaron en las últimas cuatro mesas** (04/2025, 08/2025, 03/2026 y 05/2026). Siempre son 3 preguntas: **la 1 y la 3 salieron en las cuatro**; la 2 rota.
>
> Versión larga: `preguntero-teoria.md`.

| Pregunta | 04/25 | 08/25 | 03/26 | 05/26 |
|---|:-:|:-:|:-:|:-:|
| **1. Modulación digital por una red analógica** | ✔ | ✔ | ✔ | ✔ |
| **2. Rota:** códigos · información mutua y canal binario · FDM contra TDM | códigos | códigos | inf. mutua | FDM/TDM |
| **3. Medios de acceso** | ✔ | ✔ | ✔ | ✔ |

---

## 1. Modulación de mensajes digitales por una red analógica

**a) Tipos.** Los bits **modulan una portadora analógica senoidal** cambiando uno de sus parámetros:

| Técnica | Qué varía |
|---|---|
| **ASK** | la **amplitud**: hay portadora para el 1, no hay para el 0. Sensible al ruido |
| **FSK** | la **frecuencia**: una frecuencia para el 1 y otra para el 0 |
| **PSK** | la **fase**: salto de 180° en cada cambio. Más información que FSK en el mismo ancho de banda |
| **QPSK** | 4 fases: 2 bits por símbolo |
| **QAM** | fase y amplitud: 4 fases × 2 amplitudes = 8 estados = 3 bits por símbolo |

**b) Cómo se aumenta la velocidad.** Con **modulación multinivel**: más estados por símbolo. Como $R = s \cdot \log_2 \mu$, con los **mismos baudios y el mismo ancho de banda** cada símbolo lleva más bits. El límite lo pone el ruido (Shannon).

**c) Aplicación principal.** El **MODEM**: lleva los datos de la computadora (digital) por la **línea telefónica** (analógica), con un módem en cada punta. Hoy, **ADSL**, que usa QAM.

**d) Gráficas.** Una secuencia de bits y debajo sus versiones en ASK, FSK y PSK:

![Una misma secuencia de bits modulada en ASK, FSK y PSK](../../figs/cd-modulaciones.png)

---

## 2. La que rota (estudiá las tres)

### 2a. Códigos: unívoco, instantáneo, compacto, Kraft y cota inferior

- **Unívoco:** a **cualquier secuencia de palabras código le corresponde una sola secuencia de símbolos** de la fuente.
- **Instantáneo:** se decodifica **sin esperar la palabra siguiente**. Condición: **ninguna palabra es prefijo de otra**. Ejemplo: `0, 10, 110, 111`.
- **Compacto:** el código instantáneo de **menor longitud media** $L = \sum P_i l_i$ para esa fuente y ese alfabeto. Se arma con **Huffman**: a mayor probabilidad, palabra más corta.
- **Inecuación de Kraft:** si $\sum r^{-l_i} \le 1$, **existe** un código instantáneo con esas longitudes. Es condición necesaria y suficiente, pero no dice que *todo* código que la cumpla sea instantáneo: `0, 00, 11` la cumple y no lo es.
- **Cota inferior de la longitud media:** $L \ge H_r(S)$. Ningún código usa menos dígitos por símbolo que la entropía de la fuente. Hay igualdad si las probabilidades son potencias de $1/r$.

Instantáneo ⊂ unívoco ⊂ no singular.

### 2b. Información mutua y canal binario simétrico

- **Información mutua:** la información que **en promedio llega efectivamente** al receptor por símbolo. $I(A,B) = H(B) - H(B/A)$. Es la incertidumbre de la salida menos la que agrega el ruido.
- **Canal binario simétrico:** 2 entradas, 2 salidas y la **misma probabilidad de error $p$** para los dos símbolos: $P(b_2/a_1) = P(b_1/a_2) = p$.

### 2c. FDM contra TDM: ¿en cuál cada señal ocupa un ancho de banda determinado y en cuál no? Graficar

**Multiplexar** es mandar varias señales por un mismo canal. Hay dos formas de repartirlo: por frecuencia o por tiempo.

**La respuesta directa:** en **FDM** cada señal ocupa un ancho de banda determinado; en **TDM** no, porque cada señal usa todo el ancho de banda del canal, pero sólo durante su turno.

**FDM (multiplexación por división de frecuencia)**

- Cada señal **modula una portadora distinta** (en AM), así que queda **corrida a su propia banda de frecuencias** dentro del canal.
- Todas las señales viajan **al mismo tiempo**, una al lado de la otra en frecuencia.
- Entre banda y banda se dejan **bandas de guarda**, para que no se interfieran.
- En el receptor, **filtros pasabanda** separan cada señal y se la demodula.
- **Ancho de banda** para $N$ señales de ancho $W$:
  - con doble banda lateral: $B_w = N \cdot 2W$;
  - con **banda lateral única (BLU)**: $B_w = N \cdot W$.
- **Cómo duplicar la cantidad de señales en el mismo canal:** pasar de doble banda lateral a **BLU**, que ocupa la mitad.
- Es para **señales analógicas**. Ejemplos: radio AM y FM, la vieja telefonía analógica y **ADSL**, que separa voz, subida y bajada por frecuencia en el mismo par de cobre.

**TDM (multiplexación por división de tiempo)**

- Cada señal se **muestrea** (Nyquist: $f_s \ge 2 f_{max}$) y las muestras de todas las señales se **intercalan en una trama**: una ranura de tiempo para cada una, por turnos.
- Durante su ranura, cada señal usa **todo el ancho de banda del canal**.
- La trama dura $T_s = 1/f_s$ y se repite. Lleva además **muestras de control** (sincronismo y señalización) para que el receptor sepa dónde empieza.
- **Ancho de banda:** $B_w = 1/\tau = N \cdot n \cdot 2 f_{max}$, con $N$ muestras por trama y $n$ dígitos por muestra.
- Es para **señales digitales** (PCM). Ejemplos: telefonía digital, con la trama **E1 de 30 + 2** canales a 2,048 Mbps.

![FDM contra TDM en el plano frecuencia-tiempo, y debajo el reparto de bandas de ADSL](../../figs/cd-fdm-tdm-adsl.png)

*Arriba: FDM corta el canal en franjas horizontales (cada señal, una banda, todo el tiempo); TDM, en franjas verticales (cada señal, todo el ancho de banda, un turno). Abajo: ADSL es un ejemplo real de FDM.*

| | **FDM** | **TDM** |
|---|---|---|
| Qué reparte | la **frecuencia** | el **tiempo** |
| Cada señal ocupa | **una banda fija**, todo el tiempo | **todo el ancho de banda**, en su ranura |
| Simultaneidad | todas a la vez | por turnos, en una trama |
| Tipo de señal | analógica (AM) | digital (PCM) |
| Necesita | portadoras, filtros y bandas de guarda | muestreo y sincronismo de trama |
| Problema típico | interferencia entre bandas vecinas (diafonía) | pérdida de sincronismo |
| Ejemplos | radio, ADSL | telefonía digital, E1 30 + 2 |

---

## 3. Medios de acceso

**a) Características.**

| Medio | A favor | En contra |
|---|---|---|
| **Par telefónico** (+ HDSL) | barato; ya está tendido en la ciudad | poco ancho de banda; empeora con la distancia y el ruido |
| **Fibra óptica** | enorme ancho de banda; inmune a interferencias | caro de tender; sólo donde hay red |
| **Radioenlace** | sin obra de tendido; rápido de instalar | necesita **visión directa**, mástil y espacio; la lluvia lo afecta |
| **Satélite** | llega a **cualquier lado** | **latencia alta**; caro; ancho de banda limitado |

**b) Elección.** Se decide por zona y velocidad. Si te dan los datos, sumá espacio físico, permanencia y segurización.

| Caso | Medio |
|---|---|
| Montañosa (o sierras, selva), baja velocidad | **Satélite** |
| Urbana, baja velocidad | **Par telefónico + HDSL** |
| Urbana, alta velocidad | **Fibra óptica** |
| Suburbana, alta velocidad | **Fibra óptica** (en anillo si piden respaldo) |
| Suburbana, baja velocidad, **con espacio físico** | **Radioenlace** |
| Rural, alta velocidad | **Fibra óptica**, con radioenlace de respaldo |
| Dos sitios a 1 km en el campo, punto a punto | **Radioenlace punto a punto** |

**La justificación en una línea:** la fibra cuando manda el ancho de banda y hay red cerca; el radioenlace cuando no hay red pero sí visión directa y lugar para el mástil; el satélite cuando no hay ni red ni visión directa.

---

## 4. Si me la juego: las que agregaría

La pregunta 2 ya rotó por códigos, información mutua y FDM/TDM. Estas son las que pondría en la próxima, de más a menos probable. Las elegí por dos criterios: que hayan salido en muchos finales anteriores y que se apoyen en un problema de práctica que toman siempre.

### 4.1 ¿Qué hay que hacer primero para digitalizar un mensaje analógico? ¿Qué es PCM? (la más probable)

*Por qué:* salió en 5 finales viejos y es la teoría del problema de PCM que toman siempre.

- **Primero se muestrea.** Por el **teorema de Nyquist**, la frecuencia de muestreo debe ser al menos el doble de la frecuencia máxima del mensaje: $f_s \ge 2 f_{max}$. Así se puede reconstruir la señal sin superposición (aliasing).
- **PCM** (modulación por pulsos codificados) tiene tres pasos: **muestreo** (pulsos PAM), **cuantificación** (cada muestra se redondea a uno de $2^n$ niveles) y **codificación** (cada nivel se escribe con $n$ dígitos binarios). Después se multiplexa en una trama **TDM**.

### 4.2 Entropía, tasa de información, tasa de dígitos y velocidad de señalización. Dar ejemplos

*Por qué:* salió en 5 finales viejos y en uno de los de 2005 que llevó el profesor, y es la teoría del problema de multinivel.

- **Entropía:** información media por símbolo, $H = \sum P_i \log_2 (1/P_i)$ bit/símbolo. Es máxima con símbolos equiprobables.
- **Tasa de información $R$:** información **promedio** por segundo, en bps. $R = r \cdot H$.
- **Tasa de dígitos $r$:** dígitos transmitidos por segundo, informen o no.
- **Velocidad de señalización $s$:** $1/\tau_{min}$, en baudios. Depende del pulso más corto.
- **Ejemplo (teleimpresora):** arranque y 5 pulsos de información de 20 ms, más una parada de 30 ms. Da $s = 50$ baudios, $r = 46{,}7$ dígitos/s y $R = 33{,}3$ bps.

### 4.3 Modulación de amplitud: bandas laterales, banda lateral única y portadora suprimida

*Por qué:* salió en 5 finales viejos y va de la mano con FDM.

- **AM:** la **amplitud de la portadora varía según el mensaje**.
- En el espectro aparecen la portadora y **dos bandas laterales** (inferior y superior), cada una copia del mensaje: **el mensaje está en las bandas laterales**.
- **Doble banda lateral** ocupa $2W$; **banda lateral única (BLU)** ocupa $W$.
- **Portadora suprimida:** no se transmite la portadora, que no lleva información, y se ahorra potencia.

### 4.4 Concepto de síndrome y condición para corregir errores simples

*Por qué:* salió en 3 finales viejos y en uno de 2005.

- **Síndrome:** la palabra recibida multiplicada por la **matriz de control de paridad transpuesta**, $S = v' \cdot H^T$.
- Si $S = 0$, la palabra es del código. Si $S \ne 0$, hubo error y el síndrome **indica cuál**.
- **Condición para corregir un error simple en cualquier dígito:** las **columnas de $H$ tienen que ser todas distintas y no nulas**, así cada error da un síndrome diferente. En Hamming: $2^k \ge m + k + 1$.

### 4.5 Punto de saturación de una cola cerrada. Graficar

*Por qué:* salió en 2 finales viejos y en uno de 2005.

- $N$ terminales piensan un tiempo $Z$ y mandan pedidos a una CPU que tarda $S$.
- **Punto de saturación** $N^* = (Z + S)/S$: la **cantidad de terminales** a partir de la cual la CPU se satura.
- Antes de $N^*$, el tiempo de respuesta es casi $S$. Después, **crece en forma lineal** con cada terminal nueva.
- **Gráfica:** tiempo de respuesta contra $N$, con una asíntota horizontal en $S$ y otra recta de pendiente $S$, que se cortan en $N^*$.

**Mi orden de prioridad:** después de las secciones 1 y 3, que son seguras, estudiá la 2a (códigos), que es la más frecuente en toda la historia de la materia. Después la **4.1** y la **4.2**, que repasan la teoría de los dos problemas fijos de la práctica. El resto, una lectura.
