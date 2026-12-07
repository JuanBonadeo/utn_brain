# Podcasts PyE — cómo usarlos en NotebookLM

Este archivo **no se sube**: es la guía. Se sube un `0N-*.md` por episodio.

Cuaderno de NotebookLM: **PyE — Final 15/12**.

## Armado

1. En el cuaderno, subí la fuente del episodio.
2. Dejá tildada **sólo su fuente** en el panel de fuentes. Si quedan todas tildadas, el podcast mezcla temas.
3. En *Audio Overview*, tocá **Personalizar**:
   - idioma: **español**;
   - formato: **Análisis detallado**;
   - duración: **Predeterminada** (la versión actual sólo ofrece Corta y Predeterminada);
   - en el cuadro de texto, pegá el prompt del episodio (abajo).
4. Generalo.

## Prompts por episodio

Todos comparten el comienzo; cambia la última parte.

> Somos estudiantes de Ingeniería en Sistemas y rendimos el final de Probabilidad y Estadística. Este episodio es de teoría: recorré las preguntas que toman en los finales en el orden de la fuente y, para cada una, contá cómo la preguntan, la respuesta como habría que escribirla en el examen con un ejemplo concreto y el error típico. Usá las definiciones tal como están en la fuente y no leas fórmulas símbolo por símbolo: decí qué significan y para qué sirven.

| # | Archivo | Agregá al final del prompt |
|---|---|---|
| 1 | `01-u1-teoria-tratamiento-de-datos.md` | Insistí en tres ideas: un valor calculado con la muestra es un estadístico y no el parámetro; el lado de la asimetría lo marca la cola y la media siempre apunta hacia la cola, así que media mayor que mediana es asimétrica a derecha; y la regla empírica sólo sirve para distribuciones campanulares cuando no se tienen los datos. Cerrá con el repaso final en formato quiz: planteá cada pregunta, esperá un momento y explicá la respuesta. |

## Qué no va al audio

Las cuentas (tablas de frecuencias, media y desvío con datos agrupados, cuartiles) se practican en papel con los ejercicios de `estudio/final/`.

Las preguntas de los finales 2025-03-11, 2025-05-20 y 2026-09-29 quedaron afuera a propósito: son los simulacros del plan.
