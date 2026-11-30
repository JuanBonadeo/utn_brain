---
title: "Machete para grabar el video de avance (30/11) - TPI Subte"
subject: "Simulación"
status: "Una hoja para tener al lado mientras se graba. Texto completo en 14-guion-avance-30-11.md"
---

# Machete: video de avance, máx. 4 min, sin editar, las dos caras a la vista

**Meta: 3:30.** Si pasan de 3:50, recortar palabras, no acelerar. Decir siempre **«preliminares»** (6 días, no 30).

## Hilo del video

| Hora | Quién | Slide | Arranca con... | Idea y número que no puede faltar |
|---|---|---|---|---|
| 0:00 | J + M | 1 | «Hola, somos Juan Cruz Bonadeo y Matías Estevez, comisión 401» | Constitución, Línea C, 07:00-09:30 hábil. ¿Más molinetes, validar más rápido o las dos? |
| 0:25 | M | 2 | «Con promedios el problema no aparece» | Molinete ocupado ~1/3 del tiempo, pero 47 trenes del Roca: oleadas, cola **transitoria** |
| 0:48 | J | 3 | «Primero, los datos» | SBASE por molinete + plano y trenes reales (Trenes Argentinos). Réplica = día hábil real. AnyLogic Pedestrian Library |
| 1:16 | J | 4 | «Este es el modelo corriendo» | **Cambiar a AnyLogic (40 s).** Tren → andén → hall → escaleras → oleada en molinetes. Panel: cola y P90 en vivo, mapa de calor |
| 1:50 | M | 5 | «Comparamos la situación actual, E0...» | E0 (20 molinetes) vs 22 molinetes, validación sin contacto, ambas. P90 porque la media esconde la oleada. Mismo día y mismos pasajeros; intervalos apareados + Bonferroni |
| 2:12 | M | 6 | «Hasta ahora corrimos 6 días por escenario» | 24 corridas. P90 de la espera: **19,8 s → 11,8 / 12,4 / 8,5 s**. Ningún IC contiene el cero, pero preliminares |
| 2:34 | J | 7 | «Lo principal que falta» | 30 réplicas = 96 corridas más, ~100 min cada 10, ~16 h. Recalcular IC, planilla, informe. Publicar en AnyLogic Cloud |
| 2:58 | M | 8 | «Tenemos tres consultas» | (1) 30 réplicas por escenario (120) o priorizar una comparación. (2) Cómo publicar en AnyLogic Cloud con la versión personal. (3) No tenemos la espera real medida: ¿alcanza validar el caudal por ventana? |
| 3:22 | J | 8 | «Eso es lo que tenemos hasta hoy» | «Muchas gracias.» |

## Números

| | E0 actual | 22 molinetes | Sin contacto | Ambas |
|---|---:|---:|---:|---:|
| P90 de espera (s) | 19,8 | 11,8 | 12,4 | 8,5 |

IC Bonferroni 99,44 %, k = 9, 6 pares. El IC más justo es el de 22 molinetes: [-15,77; -0,13] s, apenas por debajo del cero.

## Antes de apretar REC

- [ ] Las dos caras en cámara todo el video (OBS o videollamada con las dos cámaras prendidas)
- [ ] Slides en Google Slides (importar el `.pptx`), textos sin correrse
- [ ] AnyLogic con `PeatonalFranjaVisualE0` a 30x, **lanzado ~90 s antes** de llegar a la slide 4. Sin 3D si no sostiene 30x
- [ ] Cronómetro a la vista; quien coordina avisa a los 3:00
- [ ] Si alguien se traba, se sigue: es toma única
- [ ] Las cifras se dicen de la slide, no de la animación

## Si preguntan

- **¿Por qué solo 6 días?** ~18.000 peatones en dos niveles por corrida; 10 corridas = ~100 min. Priorizamos los 4 escenarios con números aleatorios comunes.
- **¿Cómo validaron?** Caudal por ventana de 15 min contra SBASE del mismo día; de 07:30 a 09:15 queda dentro de ±13 %. La espera real no se puede validar: los molinetes registran a quien pasó, no a quien esperó.
- **¿Por qué P90?** La cola es de oleadas; la media la diluye en los minutos sin tren.
- **¿Qué aporta aparear?** Var(D) = 16,9 contra 39,7 si fueran independientes.

## Después de grabar

1. YouTube: **Oculto** y **No, no es contenido para niños**.
2. Probar el link en incógnito.
3. Formulario «Avances TPI 30/11»: textos en `15-formulario-avance-30-11.md`; adjuntar `.alp`, `corridas_peatonales.csv`, `informe/tpi-subte.pdf` y el `.pptx` (máx. 5 archivos, 10 MB c/u).
