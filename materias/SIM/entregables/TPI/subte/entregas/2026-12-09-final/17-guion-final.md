---
title: "Guion de la presentación final (3 min) - TPI Subte Constitución"
subject: "Simulación"
status: "Final, con los resultados de 120 corridas (30 días x 4 escenarios). Diapositivas: TPI_Subte_Final.pptx (scripts/sim/subte-final-pptx.js)"
---

# Presentación final: 3:00 estricto, sin editar y con los dos en cámara

Consigna (07/12): se graba en vivo en Meet presentando el Google Slides. Los dos hablan y se les ve la cara.
Más de 3:00 no se acepta. Las diapositivas siguen el orden de los puntos obligatorios: caso, sistema real,
modelo, indicadores, escenarios (original y alternativos), indicadores por escenario, test de medias y
conclusiones. No mostramos AnyLogic en vivo porque no lo piden y gasta tiempo. La diapositiva 3 lleva una
captura del modelo.

Objetivo: **2:40 hablado**. Quedan 20 s de margen para arrancar y cortar la grabación. Medir con
`.venv/bin/python scripts/guion-timing.py materias/SIM/entregables/TPI/subte/entregas/2026-12-09-final/17-guion-final.md`.
Las notas de cada diapositiva de `TPI_Subte_Final.pptx` son estas secciones.

## 0:00 · Juan · Diapositiva 1: caso de negocio

Hola, somos Juan Cruz Bonadeo y Matías Estevez. Estudiamos el ingreso a la Línea C en Constitución, de 7 a 9:30 de un día hábil: la estación más cargada del subte. El problema es la cola en los molinetes. La pregunta es si conviene habilitar más, validar más rápido o las dos cosas.

## 0:21 · Matías · Diapositiva 2: sistema real

Constitución es la terminal del Roca. En la franja llegan 47 trenes y la gente baja en oleadas hacia el vestíbulo, donde hoy operan 20 molinetes. En promedio cada molinete está ocupado un tercio del tiempo, y una fórmula de colas casi no da espera. Pero la cola existe y es transitoria. Por eso simulamos.

## 0:43 · Juan · Diapositiva 3: modelo de simulación

En AnyLogic, cada pasajero baja del tren, cruza el hall, baja por una de tres bajadas, elige un molinete y valida. Cada réplica es un día hábil real, con las validaciones de SBASE y la llegada real de cada tren.

## 0:59 · Matías · Diapositiva 4: indicadores

Medimos tres indicadores. El primero es el percentil 90 de la espera, porque el promedio esconde la oleada. El segundo es la proporción de gente que espera más de 30 segundos. El tercero es el percentil 90 de quienes llegan en el pico.

## 1:16 · Juan · Diapositiva 5: escenarios

El escenario original, E0, son los 20 molinetes que funcionan hoy. Las alternativas son E1, que habilita los 22 del vestíbulo; E3, con validación sin contacto, más rápida; y E13, las dos juntas. Los cuatro usan los mismos días y los mismos pasajeros.

## 1:33 · Matías · Diapositiva 6: indicadores por escenario

Con 30 días por escenario, el percentil 90 de la espera pasa de 25,7 segundos hoy a 14,1 con 22 molinetes, 15,5 validando más rápido y 9,5 con las dos medidas. Los que esperan más de 30 segundos bajan del 7,9 al 0,7 por ciento.

## 1:51 · Juan · Diapositiva 7: test de medias

Para comparar usamos el test de medias apareado: para cada día, la diferencia entre la alternativa y E0, con un intervalo t corregido por Bonferroni, porque son nueve comparaciones. Los nueve intervalos quedan enteros por debajo de cero: las tres alternativas mejoran con evidencia estadística.

## 2:09 · Matías · Diapositiva 8: conclusiones

Conviene habilitar ya los 22 molinetes: no hay que instalar nada y rinde más que validar rápido solo. Sumando la validación sin contacto se logra lo mejor. El mayor desafío fue conseguir los datos: usamos las validaciones públicas de SBASE y le pedimos a Trenes Argentinos el plano y la llegada real de cada tren. El subsuelo, del que no hay plano, quedó como supuesto. Gracias.

## Reloj: antes de grabar

- Meet con los dos y las cámaras prendidas. Juan comparte la pestaña del Google Slides en modo presentación;
  las caras tienen que verse en el mosaico.
- Antes de empezar a grabar, cada uno abre sus notas en el celular o en otra pantalla.
- Se graba de una sola vez. Si alguno se traba, se corta y se vuelve a grabar todo: no se edita.
- Al terminar, controlar que el archivo dure 3:00 o menos antes de subirlo.
