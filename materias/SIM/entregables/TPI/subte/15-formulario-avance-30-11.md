---
title: "Formulario «Avances TPI 30/11» - qué poner en cada campo"
subject: "Simulación"
status: "Listo para completar; falta el link de YouTube"
---

# Formulario «Avances TPI 30/11»

## Correo electrónico

El de la cuenta con la que se completa el formulario.

## Tema del grupo

> Simulación de los molinetes de la estación Constitución (Línea C) en el pico de la mañana

## Descripción breve

> Simulamos en AnyLogic (Pedestrian Library) el ingreso a la Línea C del subte en Constitución, de 07:00 a
> 09:30 de un día hábil. Los pasajeros llegan en oleadas con los trenes del Roca, y por eso la cola es
> transitoria aunque los molinetes estén poco ocupados en promedio. Cada réplica es un día hábil real
> (validaciones de SBASE y llegadas de trenes de Trenes Argentinos). Comparamos la situación actual (20
> molinetes) contra habilitar 22, validar más rápido y las dos medidas juntas, con números aleatorios
> comunes e intervalos apareados con Bonferroni. Con 6 días por escenario, las tres alternativas reducen el
> P90 de la espera (de 19,8 s a 11,8; 12,4 y 8,5 s). Falta llegar a 30 réplicas por escenario, actualizar
> el informe y publicar el modelo en AnyLogic Cloud.

## Explicación de qué se hizo hasta ahora (un archivo, no se puede editar después)

`TPI_Subte_Avance_2026-11-30.docx`. El formulario acepta archivos tipo documento; el `.docx` entra. Si se
prefiere un Google Docs nativo: subirlo a Drive → Abrir con Documentos de Google → subir ese.

## Archivos de AnyLogic u otros (hasta 5, 10 MB cada uno)

| Archivo | Tamaño | Qué es |
|---|---:|---|
| `SubteConstitucion.alp` | 1,7 MB | El modelo, con los datos embebidos |
| `corridas_peatonales.csv` | 4 KB | Las 24 corridas (6 días × 4 escenarios) |
| `informe/tpi-subte.pdf` | 0,9 MB | Informe en su estado actual (10 pasos, 6 días) |
| `TPI_Subte_Avance_2026-11-30.pptx` | 0,8 MB | Diapositivas del video |

No subir la carpeta `3d/` (15 MB): son solo las figuras de la vista 3D. Sin ellas el modelo corre igual, pero
no se ven los peatones en 3D.

## Video (link de YouTube)

Pegar el link después de subirlo como **Oculto** y **No es contenido para niños**. Probarlo antes en una
ventana de incógnito. Guion: `14-guion-avance-30-11.md`.

## Observaciones

> El profesor nos indicó llegar a un mínimo de 30 réplicas: los resultados del documento y del video son
> preliminares, con 6 días por escenario. Consultas: (1) si las 30 réplicas son por escenario (120 corridas)
> o se puede priorizar una comparación; (2) cómo publicar en AnyLogic Cloud con la versión PLE; (3) si
> alcanza validar el caudal por ventana contra SBASE, dado que no hay medición de la espera real.
