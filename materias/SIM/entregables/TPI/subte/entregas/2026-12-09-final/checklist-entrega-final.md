---
title: "Checklist de la entrega final - TPI Subte Constitución"
subject: "Simulación"
status: "Abierto. Vence el miércoles 2026-12-09 al final del día"
---

# Entrega final del TPI (vence mié 09/12, fin del día)

Anuncio de Guillermo Leale en Classroom (07/12): una sola entrega por grupo, por formulario, y en el
formulario van **solamente los entregables**.

- Instrucciones: <https://docs.google.com/document/d/e/2PACX-1vQ3g1LmRiK4eJFHOhgsYFvdnTah0ceKfWtCh6E_5N3yVzqNo8V8ZOxbCOY27SAmpWmNPxKvnVvZDcbO/pub>
- Formulario «Presentación final 2026»: <https://forms.gle/px3rh9xVdrV1Wcoc8>

## Qué pide la consigna

**Video**
- Dura 3:00 como máximo. El límite es estricto: si se pasa, no lo aceptan.
- Se graba en vivo en una reunión de Meet, Zoom o Jitsi y se sube **sin editar**.
- Los dos hablan y tienen la cámara prendida. Se tienen que ver las dos caras.
- La presentación se hace con **Google Slides**.
- Se sube a YouTube y **no** se marca como «contenido para niños».

**Contenido obligatorio**: caso de negocio y problema, sistema real, modelo de simulación, indicadores,
escenario original, escenarios alternativos, indicadores de cada escenario, resultado del **test de medias**
y conclusiones. Los desafíos que tuvimos son opcionales.

**Campos del formulario**: correo, integrantes (uno por línea), tema (solo el nombre), link de YouTube, el
**archivo** de Google Slides y el informe en PDF. Las diapositivas y el PDF quedan como estaban en el
momento de subirlos y después no se pueden cambiar.

## Estado al 07/12

| Entregable | Estado | Lo que falta |
|---|---|---|
| Corridas | 24 (6 días × 4 escenarios: E0, E1, E3 y E13) | El docente pidió **30 réplicas**. Su respuesta a la consulta del 30/11 no está en el mail |
| Planilla y análisis | Cargados con 6 días | Volver a cargar y recalcular con 30 |
| Informe LaTeX | PDF del 11/11 (`informe/tpi-subte.pdf`) con 6 días | Resultados, resumen y conclusiones con 30; link del video en el anexo H |
| Diapositivas | `.pptx` del 11/11 (defensa, 3 min) y del 30/11 (avance, 4 min) | Una versión final **en Google Slides** con los resultados de 30 réplicas |
| Guion | `13-guion-defensa.md` (3 min) y `14-guion-avance-30-11.md` (3:30) | Guion final de **2:45 o menos**, que cubra los 9 puntos y deje margen |
| Video | No existe | Grabar en Meet con los dos y subirlo |

## Checklist (en orden, porque cada paso usa el anterior)

### 1. Corridas (cuello de botella)

**Decisión (07/12): la comparación principal es E0 contra E1, con 30 pares.** La consigna pide el test de
medias de "ambos escenarios". E3 y E13 quedan como exploratorios con los 6 días del 11/11. Bonferroni pasa a
k = 3 (tres primarias, una comparación).
- Matías corre los días 7 a 30 de E0 y E1: semillas 20260929-20260952, 48 corridas, unas 8 h. Paquete
  `TPI_Subte_Matias_E0E1.zip`, que reemplaza a los anteriores. Salida: `corridas_peatonales_matias.csv`.
- Al juntar: las 24 filas de `corridas_peatonales.csv` más las 48 de Matías dan 72 corridas (30 E0, 30 E1,
  6 E3 y 6 E13).
- Con AnyLogic cerrado, el experimento del repo pasa a reproducir las 72 corridas en un solo
  experimento: semilla `index < 24 ? 20260923L + index / 4 : 20260929L + (index - 24) / 2`, y validación
  rápida solo si `index < 24 && index % 4 >= 2`. Ajustar el verificador.
- Hay que adaptar `analisis_corridas.py` y `resultados_informe.py` para que tomen k = 3, n = 30 para E1 y
  6 para E3 y E13, y que estas dos sean descriptivas.

- [ ] Antes de producir, correr el verificador
  (`.venv/bin/python materias/SIM/entregables/TPI/subte/verificacion/verificar_modelo.py`).
- [ ] Correr con días 7 a 30 y semillas nuevas, sin repetir los 6 días que ya están. AnyLogic se usa con la
  regla de siempre: el `.alp` solo se edita con el programa cerrado.
- [ ] Si se usa la máquina de Matías, repartir los días y juntar los CSV sin filas duplicadas.

### 2. Análisis
- [ ] `cargar_corridas.py corridas_peatonales.csv`, primero para validar y después con `--escribir`.
  Controlar que no quede ninguna fila `INCOMPLETO` y que no haya desviados en E0 y E1.
- [ ] `resultados_informe.py` para regenerar `informe/generado/` (tablas, figuras y `valores.tex`).
- [ ] Revisar los intervalos apareados con Bonferroni. ¿Alguno pasa a incluir el 0? Si pasa, cambia la
  conclusión.

### 3. Informe final (PDF)
- [ ] Sacar el texto «con 6 días» de `00-resumen`, `09-paso8`, `10-paso9` y `11-paso10`, y reescribir la
  regla de decisión y las conclusiones con 30.
- [ ] Completar el `\pendiente` de `21-anexo-documentacion.tex` con el link del video. AnyLogic Cloud es
  opcional: si no se publica, se saca la mención.
- [ ] Ejecutar `empaquetar-overleaf.sh`, compilar en Overleaf y guardar el PDF como `informe/tpi-subte.pdf`.
- [ ] Comprobar que no quede ningún `\pendiente`, ninguna referencia `??` ni texto de borrador. La carátula
  tiene que llevar a los dos integrantes.

### 4. Diapositivas en Google Slides
- [x] Armar `TPI_Subte_Final.pptx` (`node scripts/sim/subte-final-pptx.js`) con 8 diapositivas, en el orden de la consigna.
- [ ] Regenerarlo con las 30 réplicas, escribir `RECOMENDACION` y `LECTURA_TEST` en el script, importarlo a Google
  Slides y revisar que fuentes y figuras no se hayan corrido.
- [ ] Sacar una captura del modelo corriendo (`PeatonalFranjaVisualE0`) y guardarla como `materias/SIM/figs/tpi-subte-modelo-espacial.png`.
  Va en la diapositiva 3.
- [ ] Verificar que estén los 9 puntos: caso, sistema real, modelo, indicadores, E0, alternativas,
  indicadores por escenario, test de medias (IC apareado más Bonferroni) y conclusiones.
- [ ] Ese archivo es el que se sube al formulario. Una vez subido, no se edita más.

### 5. Guion y video
- [x] Guion final `17-guion-final.md`: 2:35 hablado, repartido entre los dos.
- [ ] Completar los corchetes con las 30 réplicas y volver a medir.
- [ ] Ensayar una vez cronometrando. Si el tramo en vivo de AnyLogic no entra, reemplazarlo por una captura.
- [ ] Grabar en Meet con las dos cámaras, presentando el Google Slides, **en una sola toma y sin cortes**.
  Si sale mal, se graba de nuevo. No se edita.
- [ ] Revisar que el video dure **3:00 o menos**, contando el arranque y el final de la grabación.
- [ ] Subirlo a YouTube como **oculto**, marcando «No es contenido para niños», y probar el link en una
  ventana de incógnito.

### 6. Formulario (lo último, una sola vez por grupo)
- [ ] Acordar quién lo completa: ¿Juan o Matías?
- [ ] Integrantes: «Juan Cruz Bonadeo» y «Matías Estevez», cada uno en su línea.
- [ ] Tema: «Simulación de los molinetes de la estación Constitución (Línea C) en el pico de la mañana».
- [ ] Link de YouTube, el archivo de Google Slides en su versión final y `tpi-subte.pdf`.
- [ ] Guardar el comprobante que llega por mail.

### 7. Cierre en el repo
- [ ] Copiar a esta carpeta el PDF final, el `.pptx` exportado de Google Slides y el link del video.
- [ ] Actualizar `SIM.md`: el estado del TPI y una línea en el Log.
