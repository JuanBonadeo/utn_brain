# Comunicación de Datos — Preguntero de teoría para el final

> **CD · final · teoría.** Las preguntas que toman, con la respuesta que hay que escribir. Están en el orden de los temas de la materia, y cada una lleva su frecuencia:
>
> **★★★** salió en casi todas las mesas · **★★** sale seguido · **★** por las dudas
>
> La frecuencia sale de 10 finales: 2020–2021 (multiple choice), 04/2025, 08/2025, 03/2026 y 05/2026 (desarrollo). El desarrollo largo de cada tema está en `resumen-final.md`, y todas las variantes en `banco-preguntas-teoria.md`.

## Si tenés poco tiempo: las 6 que van sí o sí

En las cuatro mesas de 2025–2026 la teoría fueron **3 preguntas para desarrollar**, y dos se repitieron en las cuatro:

1. **Modulación de mensajes digitales por una red analógica:** tipos, gráficas, cómo aumentar la velocidad y aplicación → **4.1**
2. **Medios de acceso:** características y cuál elegir en cada caso → **6.1 y 6.2**

La tercera rota entre estos bloques:

3. **Códigos:** unívoco, instantáneo, compacto, Kraft y cota inferior de la longitud media → **2.2 a 2.6**
4. **Información mutua y canal binario simétrico** → **1.3 y 1.4**
5. **FDM contra TDM** → **5.2**
6. **Síndrome** y **punto de saturación de una cola cerrada**: aparecen en los finales viejos que llevó el profesor → **3.2 y 7.1**

---

## 1. Teoría de la información

### 1.1 ¿Qué es la entropía de una fuente? ★

Es la **cantidad media de información por símbolo** que emite una fuente de memoria nula:

$$H(S) = \sum_i P_i \log_2 \frac{1}{P_i} \quad [\text{bit/símbolo}]$$

Mide la incertidumbre promedio antes de recibir un símbolo. Es **máxima cuando los símbolos son equiprobables**, con $H_{max} = \log_2 q$. Vale 0 si un símbolo es seguro.

*Ejemplo:* una fuente binaria con $P = 0{,}5$ y $0{,}5$ tiene $H = 1$ bit; con $0{,}9$ y $0{,}1$ tiene $H = 0{,}47$ bit.

### 1.2 Tasa de información, tasa de dígitos y velocidad de señalización ★★

| Concepto | Definición | Fórmula | Unidad |
|---|---|---|---|
| **Tasa de información** $R$ | información **promedio** que produce la fuente por segundo | $R = r \cdot H$ | bps |
| **Tasa de dígitos** $r$ | dígitos transmitidos por segundo, informen o no | $r = N/T$ | dígitos/s |
| **Velocidad de señalización** $s$ | inversa de la duración del pulso **más corto** | $s = 1/\tau_{min}$ | baudios |

*Ejemplo* (la teleimpresora de Baró): 1 pulso de arranque y 5 de información de 20 ms, más 1 de parada de 30 ms. Da $s = 50$ baudios, $r = 46{,}7$ dígitos/s y $R = 33{,}3$ bps. Con pulsos binarios, $R \le r \le s$. Con pulsos multinivel, $R$ puede superar a $r$.

### 1.3 ¿Qué es un canal binario simétrico? ★★

Es un canal con **dos símbolos de entrada** $(a_1, a_2)$ y **dos de salida** $(b_1, b_2)$, donde la **probabilidad de error $p$ es la misma** para los dos símbolos:

$$P(b_2/a_1) = P(b_1/a_2) = p \qquad P(b_1/a_1) = P(b_2/a_2) = 1 - p$$

![Canal binario simétrico: entradas a1 y a2, salidas b1 y b2, con flechas de acierto 1−p y de error p](../../figs/cd-canal-binario.png)

*Figura 1. Las flechas rectas son aciertos y las cruzadas, errores. "Simétrico" quiere decir que las dos cruzadas tienen la misma probabilidad.*

La **entropía del canal** es $H(B/A)$, la incertidumbre que agrega el ruido. En el canal binario simétrico vale $H(p)$ y no depende de la fuente.

> **Ojo:** en el final de 08/2025 llamaron "simétrico" a un canal con $P(b_1/a_1) = 0{,}2$ y $P(b_2/a_2) = 0{,}4$, que no lo es. Si pasa, decilo.

### 1.4 ¿Qué es la información mutua? ★★

Es la **información que en promedio llega efectivamente al receptor por cada símbolo emitido**: la incertidumbre que tenía sobre la entrada, menos la que le queda después de ver la salida.

$$I(A,B) = H(A) - H(A/B) = H(B) - H(B/A) = H(A) + H(B) - H(A,B)$$

![Diagrama de Venn: H(A) y H(B) se superponen; la intersección es la información mutua](../../figs/cd-entropias.png)

*Figura 2. Lo que comparten la entrada y la salida es lo que pasa por el canal.*

- Es **simétrica**: $I(A,B) = I(B,A)$.
- Es **mayor o igual a 0**.
- Vale $H(A)$ en un canal sin ruido y 0 en un canal totalmente ruidoso.
- Su máximo sobre todas las fuentes posibles es la **capacidad del canal**.

*Ejemplo:* en el canal binario simétrico de los finales ($P(a_1) = 0{,}65$, $p = 0{,}25$), la fuente emite 0,934 bit por símbolo pero sólo llegan $I = 0{,}172$ bit.

---

## 2. Codificación de fuente

### 2.1 Código bloque, palabra código y código no singular ★

- **Codificar** es poner en correspondencia los símbolos de un **alfabeto fuente** con secuencias de un **alfabeto código**.
- **Código bloque:** asigna a **cada símbolo del alfabeto fuente una secuencia fija** de símbolos del alfabeto código.
- **Palabra código:** cada una de esas secuencias fijas.
- **No singular:** todas sus palabras son **distintas**.

### 2.2 ¿Qué es un código unívoco? ★★★

Un código es **unívoco** (unívocamente decodificable) cuando **a cualquier secuencia de palabras código le corresponde una y sólo una secuencia de símbolos de la fuente**. Es decir, cuando su extensión de orden $n$ es no singular para todo $n$.

*Contraejemplo:* el código `1, 11, 00, 10` es no singular pero no unívoco, porque `1100` puede ser $s_2 s_3$ o $s_1 s_1 s_3$.

### 2.3 ¿Qué es un código instantáneo y cuál es su condición? ★★★

Es el que permite **decodificar cada palabra sin esperar la llegada de la siguiente**. **Condición necesaria y suficiente: ninguna palabra es prefijo de otra.**

| | No singular, no unívoco | Unívoco, no instantáneo | Instantáneo |
|---|---|---|---|
| $s_1$ | 1 | 0 | 1 |
| $s_2$ | 11 | 01 | 01 |
| $s_3$ | 00 | 011 | 001 |
| $s_4$ | 10 | 0111 | 0001 |

En la 2.ª columna, `0` es prefijo de `01`: al recibir `01` hay que esperar el próximo dígito para saber si terminó la palabra.

![Conjuntos anidados: códigos bloque, no singulares, unívocos, instantáneos y compactos](../../figs/cd-jerarquia-codigos.png)

*Figura 3. Cada clase está contenida en la anterior: instantáneo ⇒ unívoco ⇒ no singular.*

### 2.4 Explicar la inecuación de Kraft ★★★

Si las longitudes $l_1, \dots, l_q$ cumplen

$$\sum_{i=1}^{q} r^{-l_i} \le 1$$

es condición **necesaria y suficiente para que exista al menos un código instantáneo** con esas longitudes y $r$ símbolos en el alfabeto código.

- **El matiz que toman:** no dice que todo código que la cumpla sea instantáneo. Dice que **existe** uno con esas longitudes. `0, 00, 11` cumple Kraft ($1/2 + 1/4 + 1/4 = 1$) y no es instantáneo; `0, 10, 11` tiene las mismas longitudes y sí lo es. En el multiple choice: "**puede ser** instantáneo".
- **McMillan:** la misma desigualdad vale para los códigos **unívocos**. Pasar de instantáneo a unívoco no permite acortar las palabras.

![Árbol binario de un código instantáneo con las palabras en las hojas y la suma de Kraft al costado](../../figs/cd-kraft-arbol.png)

*Figura 4. Cada palabra "gasta" una fracción $r^{-l_i}$ del árbol. Si la suma pasa de 1, no entran sin que una sea prefijo de otra.*

### 2.5 ¿Qué es un código compacto? ★★★

Un código **instantáneo** es **compacto** si su **longitud media** $L = \sum P_i l_i$ es **igual o menor que la de todos los códigos instantáneos** que se puedan aplicar a la misma fuente con el mismo alfabeto código.

- **Cómo se logra:** a mayor probabilidad, menor longitud de palabra.
- **Cómo se construye:** con el **método de Huffman**. Se juntan los $r$ símbolos menos probables, se repite hasta que queden $r$, y se vuelve hacia atrás asignando dígitos. En el caso r‑ario, si $q \ne r + \alpha(r-1)$, se agregan **símbolos falsos** de probabilidad 0.
- **Ventaja:** se mandan menos dígitos por símbolo, así que baja el tiempo, el ancho de banda y el costo.

*Ejemplo:* $P = 0{,}5;\ 0{,}25;\ 0{,}125;\ 0{,}125$ da `0, 10, 110, 111`, con $L = 1{,}75 = H(S)$.

### 2.6 ¿Cuál es la cota inferior de la longitud media? ★★★

La longitud media de un código instantáneo (o unívoco) **no puede ser menor que la entropía r‑aria de la fuente**:

$$L \ge H_r(S) = \frac{H(S)}{\log_2 r}$$

- Es el **límite inferior**: ningún código representa la fuente con menos dígitos por símbolo que su entropía.
- Hay **igualdad** sólo si las probabilidades son potencias de $1/r$, como en el ejemplo de 2.5.
- Si no, codificando la **extensión de orden $n$** se puede acercar $L_n/n$ a $H_r$ tanto como se quiera (primer teorema de Shannon).
- **Rendimiento** $\eta = H_r / L \le 1$ y **redundancia** $= 1 - \eta$.

---

## 3. Detección y corrección de errores

### 3.1 ¿Qué es la distancia de un código y qué problema tiene la distancia mínima 1? ★★

- **Distancia** (de Hamming): la **cantidad de dígitos en que difieren dos palabras del mismo código**. Por ejemplo, $d(011, 100) = 3$.
- **Problema de $d_{min} = 1$:** con un error simple, una palabra **se convierte en otra palabra del mismo código**, así que el receptor no detecta el error.
- **Solución:** agregar redundancia. Con un bit de paridad, $d_{min} = 2$ y se detecta un error simple. Con Hamming, $d_{min} = 3$ y se corrige un error simple.
- **Regla general:** para detectar $e$ errores hace falta $d_{min} \ge e + 1$; para corregir $t$ errores, $d_{min} \ge 2t + 1$.

### 3.2 Concepto de síndrome. ¿Cuál es la condición para detectar y corregir errores simples? ★★

- **Síndrome:** el resultado de **multiplicar la palabra recibida (posiblemente con error) por la matriz de control de paridad transpuesta**: $S = v' \cdot H^T$.
- **Si $S = 0$**, la palabra pertenece al código.
- **Si $S \ne 0$**, hubo error, y el síndrome **identifica cuál fue**: el síndrome depende sólo del error, $S(v \oplus e) = S(e)$.
- **Condición para corregir un error simple en cualquiera de los $n$ dígitos:** cada error simple tiene que dar un síndrome **distinto y no nulo**. Eso equivale a que **las columnas de $H$ sean todas distintas y no nulas**. Hacen falta $2^{n-m} - 1 \ge n$ síndromes. En Hamming: $2^k \ge m + k + 1$, por ejemplo 4 bits de información con 3 de control.

![Diagrama de flujo de la decodificación: síndrome, ¿es 0?, familia, líder de menor peso y corrección](../../figs/cd-sindrome.png)

*Figura 5. Cómo se usa el síndrome en el receptor.*

### 3.3 ¿Qué es la familia de errores de un síndrome? ★

Son **todos los patrones de error que producen el mismo síndrome**: simples, dobles, triples y de cualquier orden. Se corrige el más probable, que es el de menor peso.

> **Ojo:** en el multiple choice, la respuesta es "**todos** los errores", no "sólo simples y dobles". Los errores que coinciden con una palabra del código dan síndrome 0 y **no se detectan**.

---

## 4. Modulación

### 4.1 ¿Qué tipos de modulación se aplican para transmitir mensajes digitales por una red que transporta señales analógicas? ¿Cómo se aumenta la velocidad? ¿Cuál es su aplicación? Hacer las gráficas. ★★★

**Salió en las cuatro mesas de 2025–2026.**

**a) Los tipos.** Los bits **modulan una portadora analógica senoidal de alta frecuencia**, cambiando uno de sus parámetros:

| Técnica | Qué varía | "1" y "0" |
|---|---|---|
| **ASK** | la **amplitud** | hay portadora / no hay. Muy sensible al ruido; la cátedra dice que "actualmente no se usa" |
| **FSK** | la **frecuencia** | $f_1$ / $f_0$. Equivale a dos ASK superpuestas |
| **PSK** | la **fase** | salto de 180° en cada cambio de bit. Da más información que FSK en el mismo ancho de banda; se demodula sólo en forma coherente |
| **QPSK** | la fase, con 4 valores | 2 bits por símbolo |
| **QAM** | la fase **y** la amplitud | por ejemplo 4 fases × 2 amplitudes = 8 estados = 3 bits por símbolo |

Si piden 5 técnicas, estas son las 5. Una sexta posible es **DPSK** (la información va en el *cambio* de fase) *(conocimiento general)*.

![Una misma secuencia de bits modulada en ASK, FSK y PSK](../../figs/cd-modulaciones.png)

*Figura 6. Las gráficas que piden: los mismos bits en ASK, FSK y PSK.*

**b) Cómo aumentar la velocidad: modulación multinivel.** La velocidad es $R = s \cdot \log_2 \mu$. El ancho de banda limita los baudios $s$, así que se aumenta la **cantidad de estados por símbolo** $\mu$: cada símbolo lleva más bits **con los mismos baudios y el mismo ancho de banda**. El límite lo pone el ruido (Shannon: $C = B \log_2(1 + S/N)$). Subir la frecuencia de la portadora no sirve, porque sólo traslada el espectro.

![Constelaciones BPSK, QPSK y QAM-16 con los mismos baudios](../../figs/cd-constelacion.png)

*Figura 7. Con los mismos baudios, BPSK da 1 bit por símbolo, QPSK 2 y QAM‑16 4.*

**c) La aplicación: el MODEM.** Lleva los datos de una computadora (digital) por la **línea telefónica** (analógica), con un MODEM (modulador‑demodulador) en cada punta:

```
PC ─ digital ─► MODEM ─ analógica ─► red telefónica ─► MODEM ─ digital ─► PC
```

Hoy el caso es **ADSL**: QAM sobre unas 256 subportadoras del par de cobre. También usan QAM y QPSK el Wi‑Fi y los enlaces satelitales *(conocimiento general)*.

### 4.2 Modulación de amplitud (AM): definición, bandas laterales, portadora suprimida ★★

- **AM:** la **amplitud de la portadora varía según el mensaje**; la frecuencia y la fase quedan constantes.
- En el espectro aparecen la **portadora** y **dos bandas laterales**, inferior y superior. Cada banda lateral es una copia del mensaje, así que **el mensaje está en las bandas laterales**, no en la portadora.
- **Doble banda lateral (DSB):** ocupa $2W$ ($W$ = ancho de banda del mensaje).
- **Banda lateral única (BLU o SSB):** ocupa $W$. Ahorra la mitad del ancho de banda.
- **Portadora suprimida (SC):** no se transmite la portadora, que no lleva información, y así se ahorra potencia.

*Ejemplo:* emisora en 1230 kHz con una componente en 1260 kHz → el mensaje tiene $f_m = 30$ kHz.

---

## 5. Muestreo, PCM y multiplexación

### 5.1 ¿Qué hay que hacer primero para digitalizar un mensaje analógico? ¿Qué es PCM? ★★

- **Primero hay que muestrearlo.** Por el **teorema de Nyquist**, la frecuencia de muestreo tiene que ser **al menos el doble de la frecuencia máxima** del mensaje: $f_s \ge 2 f_{max}$. Así las muestras alcanzan para reconstruir la señal sin superposición (aliasing).
- **PCM** (modulación por pulsos codificados) tiene tres pasos:
  1. **muestreo:** se obtienen pulsos PAM;
  2. **cuantificación:** cada muestra se redondea al nivel más cercano entre $2^n$ niveles;
  3. **codificación:** cada nivel se escribe con $n$ dígitos binarios.

### 5.2 FDM y TDM: ¿en qué método cada señal ocupa un ancho de banda determinado y en cuál no? ★★

| | **FDM** (frecuencia) | **TDM** (tiempo) |
|---|---|---|
| Cómo reparte el canal | cada señal tiene **su propia banda de frecuencias**, con una portadora distinta y bandas de guarda | cada señal usa **todo el ancho de banda** durante **su ranura de tiempo**, por turnos |
| Simultaneidad | todas las señales viajan **al mismo tiempo** | una señal por vez, entrelazadas en una **trama** |
| Señales | analógicas (AM) | digitales (muestras PCM) |
| Ancho de banda | $B_w = N \cdot 2W$ (DSB) o $N \cdot W$ (BLU) | $B_w = 1/\tau = N \cdot n \cdot 2 f_{max}$ |
| Ejemplos | radio AM y FM, ADSL | telefonía digital, PCM 30+2 |

**Respuesta a la pregunta:** en **FDM** cada señal ocupa un ancho de banda determinado; en **TDM** no, porque ocupa todo el canal durante su turno.

**Cómo duplicar la cantidad de señales en FDM:** usar **banda lateral única**, que necesita la mitad del ancho de banda por señal.

![FDM contra TDM en el plano frecuencia-tiempo, y el reparto de bandas de ADSL](../../figs/cd-fdm-tdm-adsl.png)

*Figura 8. FDM corta el canal en franjas horizontales (frecuencia); TDM, en verticales (tiempo).*

---

## 6. Medios de transmisión y de acceso

### 6.1 Características, ventajas y desventajas de los medios de acceso ★★★

| Medio | Ventajas | Desventajas | Uso típico |
|---|---|---|---|
| **Par telefónico** (+ HDSL o xDSL) | barato; ya está tendido en zona urbana; se habilita rápido | poco ancho de banda; se degrada con la distancia, el ruido y la diafonía | empresa chica, urbana, con poco ancho de banda |
| **Fibra óptica** | enorme ancho de banda; baja atenuación; **inmune a interferencias**; difícil de intervenir | costo de tendido y obra civil; frágil; personal especializado; sólo llega donde hay red | alto ancho de banda en zona urbana o suburbana; en anillo para segurizar |
| **Radioenlace** | sin obra de tendido; más barato que la fibra en zonas difíciles; rápido | necesita **visión directa**, mástil y espacio físico; lo afectan la lluvia y el multitrayecto; licencias | suburbana o campo, con ancho de banda bajo o medio; respaldo de la fibra |
| **Satélite** (VSAT) | **llega a cualquier lado**; se instala y se muda fácil | **latencia alta** (unos 270 ms en GEO); caro por Mbps; ancho de banda limitado | zona inaccesible o transitoria; respaldo |

### 6.2 ¿Qué medio de acceso elegiría para la empresa en cada caso? ★★★

**Salió en las cuatro mesas de 2025–2026.** La cátedra decide con estas variables: **zona**, **velocidad**, **espacio físico** (para el mástil), **permanencia** (definitiva o transitoria) y **segurización** (respaldo).

| Caso | Medio | Por qué |
|---|---|---|
| Montañosa (o selva), baja velocidad | **Satélite** | no hay red tendida y el relieve impide la visión directa |
| Urbana, baja velocidad | **Par telefónico + HDSL** | la infraestructura ya está y es lo más barato |
| Urbana, alta velocidad | **Fibra óptica** | sólo la fibra da más de 100 Mbps |
| Suburbana, alta velocidad | **Fibra óptica en anillo** | manda el ancho de banda; el anillo da respaldo |
| Suburbana, baja velocidad, **con espacio físico** | **Radioenlace** | el espacio es para el mástil; no hay obra de tendido |
| Suburbana, baja velocidad, sin espacio o transitoria | **Satélite** | no se justifica un mástil ni una obra |
| Rural, alta velocidad, definitiva | **Fibra óptica + radioenlace de respaldo** | el ancho de banda lo da la fibra; el radioenlace segura |

![Árbol de decisión del medio de acceso según zona, velocidad, espacio y permanencia](../../figs/cd-medio-acceso.png)

*Figura 9. El razonamiento completo en un árbol. Si la consigna no da un dato (espacio, permanencia), escribí el supuesto.*

**Los casos con nombre propio del 08/05/2026:**
- **Pyme en el centro de Rosario**, gran capacidad y confiable → **fibra óptica**: zona urbana con red tendida, máximo ancho de banda y mínimos errores.
- **Dos sitios a 1 km en el campo (Casilda)**, punto a punto → **radioenlace punto a punto**: campo llano con visión directa, predio propio para los mástiles y sin obra de tendido.
- **Posada en las sierras de Córdoba** → **satélite**: no hay red y el relieve corta la visión directa *(los satélites de órbita baja ya dan buena velocidad; conocimiento general)*.

---

## 7. Teoría de colas

### 7.1 Explicar el punto de saturación de un sistema de cola cerrada. Graficar. ★

En una **cola cerrada** hay $N$ terminales. Cada una "piensa" un tiempo medio $Z$, manda un pedido a la CPU, que lo atiende en un tiempo medio $S$, y vuelve a pensar.

- **Punto de saturación:**

$$N^* = \frac{Z + S}{S}$$

  Es la **cantidad de terminales a partir de la cual el sistema se satura**: la CPU queda ocupada casi todo el tiempo.
- **Con pocas terminales** ($N < N^*$): el tiempo de respuesta es casi $S$, porque casi no hay espera.
- **Con muchas terminales** ($N > N^*$): el tiempo de respuesta **crece en forma lineal**, $T_R \approx N \cdot S - Z$. Cada terminal nueva le suma $S$ a la espera de todas.
- **Gráfica:** tiempo de respuesta contra $N$, con dos asíntotas: una horizontal en $S$ y una recta de pendiente $S$. Se cortan en $N^*$.

*Ejemplo* (práctica de Medín): 5 terminales, $Z = 6$ s, y la CPU atiende 20 000 instrucciones a 15 000 instrucciones/s, o sea $S = 1{,}33$ s. Da $N^* = 7{,}33 / 1{,}33 = 5{,}5$ terminales: con 5 está justo antes de saturarse, y si se agregan 2 el tiempo de respuesta empieza a crecer.

> **Ojo:** el punto de saturación se mide en **terminales**, no en servidores. Un resumen de alumnos lo dice al revés.

### 7.2 ¿Qué es la intensidad de tráfico? ★

Es la relación entre la tasa de llegadas y la tasa de servicio:

$$A = \frac{\lambda}{\mu} = \lambda \cdot E[s] \quad [\text{Erlang}]$$

Es la cantidad media de servidores que el tráfico mantiene ocupados. El **factor de utilización** es $\rho = \lambda / (c \cdot \mu)$; con un solo servidor coincide con $A$. **Para que el sistema sea estable hace falta $\rho < 1$.** Si no, la cola crece sin límite, como en el router del final del 08/05/2026, con $\rho = 15{,}45$.
