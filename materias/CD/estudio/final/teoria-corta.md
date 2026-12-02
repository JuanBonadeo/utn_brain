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

### 2c. FDM contra TDM: ¿en cuál cada señal ocupa un ancho de banda determinado?

- **FDM:** sí. Cada señal ocupa **su propia banda de frecuencias** (una portadora por señal), y todas viajan **al mismo tiempo**.
- **TDM:** no. Cada señal usa **todo el ancho de banda** durante **su ranura de tiempo**, por turnos.
- **Gráfica:** en el plano frecuencia‑tiempo, FDM son franjas horizontales y TDM, franjas verticales.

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
