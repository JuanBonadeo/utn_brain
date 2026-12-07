# PyE — Práctica U1: tabla agrupada (Final 18/05/2021, ejercicio 1)

## Enunciado

En un estudio de tránsito se mide la velocidad a la que pasan los vehículos por cierto punto de una autopista. Interesa estimar la proporción de vehículos que superan el kilometraje permitido, que se fijó en 110 km/h. Para un conjunto de 100 observaciones realizadas se obtuvo la siguiente distribución de frecuencias:

| km/h | Cantidad de vehículos |
|---|---|
| $92 < x \le 98$ | 12 |
| $98 < x \le 104$ | 18 |
| $104 < x \le 110$ | 42 |
| $110 < x \le 116$ | 15 |
| $116 < x \le 122$ | 13 |

**a)** Defina la variable medida y clasifíquela. ¿Los datos corresponden a una muestra o a una población?

**b)** Realice un gráfico que muestre la distribución de frecuencias y mencione otros gráficos que podrían realizarse para este tipo de variables.

**c)** A partir de la tabla, indique en qué intervalo se encuentra la mediana. ¿Esto es un parámetro o un estadístico?

**d)** Dé una estimación puntual de la proporción de vehículos que superan los 110 km/h.

> La segunda parte del d) original pide además una estimación **por intervalo**. Es un intervalo de confianza para la proporción, de U5: queda para el jueves.

**Teoría del mismo final.** ¿Qué medida es más sensible a valores extremos? Explique por qué sucede esto.

## Ítems extra

No están en el final original. Se agregan para practicar lo que piden los finales recientes.

**e)** Calcule la media, el desvío estándar y el coeficiente de variación. Interprete el CV.

**f)** Indique en qué intervalo se encuentran la moda, $q_1$ y $q_3$.

**g)** ¿La distribución es simétrica? Justifique comparando las medidas de posición y mirando el gráfico.

**h)** Verdadero o falso. Justifique: "El intervalo $(\bar x - s ;\ \bar x + s)$ contiene a todas las velocidades registradas."

## Para no trabarse

- Ojo con la forma de los intervalos: acá son $(a ; b]$, abiertos a izquierda y cerrados a derecha. Es al revés que en los ejercicios anteriores. Un auto a 110 km/h exactos cae en $104 < x \le 110$, o sea que **no** supera el límite.
- La amplitud es 6. Los puntos medios son 95, 101, 107, …
- Para el d), pensá qué intervalos tienen velocidades **mayores** a 110. Es el mismo razonamiento del a1) del ejercicio de las probetas.
- Para el h), calculá los extremos del intervalo y compará con 92 y 122.

## Tabla para completar

| Intervalo | $x_k$ | $n_k$ | $f_k$ (%) | $N_k$ | $F_k$ (%) | $x_k \cdot n_k$ | $(x_k-\bar x)^2 \cdot n_k$ |
|---|---|---|---|---|---|---|---|
| $(92 ; 98]$ | | 12 | | | | | |
| $(98 ; 104]$ | | 18 | | | | | |
| $(104 ; 110]$ | | 42 | | | | | |
| $(110 ; 116]$ | | 15 | | | | | |
| $(116 ; 122]$ | | 13 | | | | | |
| **Total** | | **100** | | | | | |

La carpeta `fuentes/finales/2021/PyE - Final y Solucion - 2021-05-18/` trae una "solución", pero **no es de la cátedra**: es el examen resuelto de una alumna y tiene errores (por ejemplo, en el a) dice que los datos son de una población). Sirve sólo como referencia.
