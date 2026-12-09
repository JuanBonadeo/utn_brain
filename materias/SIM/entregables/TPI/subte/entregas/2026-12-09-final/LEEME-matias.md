# Matías: corridas de los días 16 a 30 (E0 contra E1)

Es el modelo **nuevo**, con tres accesos al subsuelo y el pasillo de 8 m. Es el mismo `SubteConstitucion.alp` que usa Juan. Tiene un experimento para cada uno, y el tuyo,
`PeatonalCorridasMatias`, corre **30 corridas una por vez**, sin paralelo. Cada una tarda unos
4 a 8 minutos, así que en total son unas 2 a 4 horas. Juan corre en su Mac los días 1 a 15.

1. Bajá el repo: `git pull`.
2. Copiá las figuras 3D, que no están en el repo. Desde la carpeta `materias\SIM\entregables\TPI\subte`:
   `py datos\copiar_figuras_3d.py`.
3. Configurá Windows para que no se suspenda (Energía > Suspender: Nunca) y dejá la notebook enchufada.
4. Con AnyLogic, abrí **`materias\SIM\entregables\TPI\subte\SubteConstitucion.alp`**.
5. En Projects, hacé clic en **`PeatonalCorridasMatias`**, no en `PeatonalCorridasJuan`, y revisá en Properties:
   - Number of runs: **30**
   - semillaPed: **`20260938L + index / 2`**
   - archivoSalidaPed: **`"corridas_peatonales_matias.csv"`**
   - *Allow parallel evaluations*: **destildado**
6. Clic derecho en `PeatonalCorridasMatias` > Run > Play. Si AnyLogic pregunta por un autosave o si querés
   guardar, contestá que **no**. No hay que guardar nada.

**Cómo saber que anda.** En la consola aparece `PROGRESO t=... - en camino ... - real ... s`, y cada corrida
termina con `Fila agregada a ...corridas_peatonales_matias.csv`. La primera fila tiene que aparecer como
mucho a los 10 minutos. Si a los 15 minutos no apareció, mandale a Juan una captura de la consola.

**Al terminar, o si se corta.** El archivo `corridas_peatonales_matias.csv` queda en la carpeta `subte`.
Mandáselo a Juan o commitealo **solo a él**: no commitees el `.alp`. Si se completa tiene 30 líneas. Si se corta, igual sirve lo que
haya: cada par de líneas es un día completo.
