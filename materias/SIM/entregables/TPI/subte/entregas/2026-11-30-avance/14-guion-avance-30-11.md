---
title: "Guion del video de avance (30/11) - TPI Subte Constitución"
subject: "Simulación"
status: "Listo para ensayar. Diapositivas: TPI_Subte_Avance_2026-11-30.pptx (scripts/sim/subte-avance-pptx.js)"
---

# Video de avance: máximo 4 minutos, los dos en cámara

Consigna del formulario «Avances TPI 30/11»: presentación de todo el grupo, **grabada sin editar**, con las
caras de todos a la vista. Guía: qué hicimos, qué nos falta y qué preguntas o cuestiones nos bloquean. Se
puede apoyar en Google Slides y mostrar AnyLogic.

Objetivo: **3 min 30 s** (3:07 de texto a 145 palabras/min más pausas y el cambio a AnyLogic), con 30 s de margen. El bloque de AnyLogic tiene 40 s. Las notas de cada diapositiva
de `TPI_Subte_Avance_2026-11-30.pptx` son estas secciones. Medir con
`.venv/bin/python scripts/guion-timing.py materias/SIM/entregables/TPI/subte/entregas/2026-11-30-avance/14-guion-avance-30-11.md`.

Los números salen de las 24 corridas de `corridas_peatonales.csv` (6 días × 4 escenarios, 11/11) y de
`informe/generado/valores.tex`. Se presentan como **preliminares**: el docente pidió llegar a 30 réplicas.

## 0:00 · Juan y Matías · Diapositiva 1: quiénes somos y la pregunta

Hola, somos Juan Cruz Bonadeo y Matías Estevez, de la comisión 401. Nuestro trabajo simula el ingreso a la Línea C del subte en Constitución, de 7 a 9:30 de un día hábil: la estación más cargada de toda la red. La pregunta es si conviene habilitar más molinetes, validar más rápido o hacer las dos cosas.

## 0:25 · Matías · Diapositiva 2: por qué simular

Con promedios el problema no aparece: a las 8:15 cada molinete está ocupado un tercio del tiempo y una fórmula de colas casi no da espera. Pero en la franja llegan 47 trenes del Roca y la gente baja en oleadas. La cola es transitoria, y eso es lo que hay que simular.

## 0:48 · Juan · Diapositiva 3: qué hicimos, datos y modelo

Primero, los datos. Usamos las validaciones por molinete de SBASE y, por un pedido a Trenes Argentinos, el plano de la estación y la llegada real de cada tren. Cada réplica es un día hábil real. En AnyLogic, con la Pedestrian Library, cada pasajero baja del tren, camina el andén y el hall, baja por las escaleras mecánicas, elige un molinete y valida.

## 1:16 · Juan · Diapositiva 4: el modelo en funcionamiento (40 s)

> Cambiar a AnyLogic: `PeatonalFranjaVisualE0`, lanzado ~90 s antes a 30x, cerca del pico. Hablar sobre la
> animación. Si algo falla, volver a la diapositiva.

Este es el modelo corriendo. Arriba están las variables, las medidas y la lógica; abajo, la simulación. Acá llega un tren: la gente baja, cruza el hall y baja por las escaleras. En el subsuelo se forma la oleada frente a los molinetes. El panel muestra en vivo la cola y el percentil 90, y el mapa de calor marca dónde se acumula la gente.

## 1:50 · Matías · Diapositiva 5: escenarios y diseño experimental

Comparamos la situación actual, E0, con 20 molinetes, contra 22 molinetes, validación sin contacto y las dos juntas. Medimos el percentil 90 de la espera, porque el promedio esconde la oleada. Los cuatro escenarios reciben el mismo día y los mismos pasajeros, y comparamos con intervalos apareados y Bonferroni.

## 2:12 · Matías · Diapositiva 6: resultados preliminares

Hasta ahora corrimos 6 días por escenario, 24 corridas. El percentil 90 de la espera pasa de 19,8 segundos en la situación actual a 11,8 con 22 molinetes, 12,4 validando más rápido y 8,5 con las dos. Ninguno de los nueve intervalos contiene el cero, pero son resultados preliminares.

## 2:34 · Juan · Diapositiva 7: qué nos falta

Lo principal que falta es llegar a 30 réplicas, como nos pidió el profesor. Son 96 corridas más; cada tanda de 10 tarda unos 100 minutos, así que son unas 16 horas de cómputo. Con eso recalculamos los intervalos, cargamos la planilla y cerramos el informe. También falta publicar el modelo en AnyLogic Cloud.

## 2:58 · Matías · Diapositiva 8: lo que necesitamos resolver

Tenemos tres consultas. Primero, si las 30 réplicas son por escenario, o sea 120 corridas, o si podemos priorizar alguna comparación. Segundo, cómo publicar en AnyLogic Cloud con la versión personal. Y tercero, nuestra principal limitación: no tenemos la espera real medida en la estación, así que validamos el caudal por ventana. ¿Alcanza con eso?

## 3:22 · Juan · Diapositiva 8: cierre

Eso es lo que tenemos hasta hoy. Muchas gracias.

## Reloj: antes de grabar

- **Caras de los dos durante todo el video.** Dos formas, elegir una:
  - Juntos frente a una compu: grabar pantalla + cámara con OBS (o QuickTime + la cámara en una ventana
    flotante con Photo Booth). La cámara tiene que tomar a los dos.
  - Cada uno en su casa: videollamada de Meet o Zoom con las dos cámaras prendidas; Juan comparte pantalla y
    graba. En Zoom, activar "grabar video mientras se comparte pantalla" con las miniaturas visibles; en Meet,
    usar la grabación nativa o OBS sobre la ventana con las miniaturas.
- Toma única, sin cortes ni edición. Si alguien se traba, se sigue.
- Diapositivas en Google Slides: importar `TPI_Subte_Avance_2026-11-30.pptx` (Archivo → Importar diapositivas)
  y revisar que no se corran los textos.
- AnyLogic abierto con `PeatonalFranjaVisualE0` a 30x, vista del bloque 4. Lanzarlo ~90 s antes de que Juan
  llegue a la diapositiva 4 (1:16). Si la máquina no sostiene 30x con el 3D, solo la vista 2D.
- Cronómetro visible para quien coordina.
- Subir a YouTube: visibilidad **Oculto** y **No, no es contenido para niños**. Probar el enlace en una
  ventana de incógnito antes de pegarlo en el formulario.

## Reloj: ensayo

- Dos ensayos completos sin cortar. Si se pasa de 3:50, recortar palabras, no acelerar.
- Los números se dicen de la diapositiva, no de la animación de AnyLogic.
- Ojo con decir "resultados finales": son de 6 días y se presentan como preliminares.

## Preguntas probables y respuesta corta

| Pregunta | Respuesta |
|---|---|
| ¿Por qué solo 6 días? | Cada corrida simula ~18.000 peatones en dos niveles; una tanda de 10 corridas tarda ~100 min. Priorizamos correr los 4 escenarios con números aleatorios comunes. |
| ¿Cómo validaron? | Caudal por ventana de 15 min contra SBASE del mismo día: de 07:30 a 09:15 queda dentro de ±13 %. La espera real no se puede validar: los molinetes registran a quien pasó, no a quien esperó. |
| ¿Por qué P90 y no la media? | La cola es de oleadas: la media la diluye en los minutos sin tren. |
| ¿Qué aporta aparear? | Para el P90 de E0 contra E1, Var(D) = 16,9 contra 39,7 si fueran independientes: menos de la mitad. |
