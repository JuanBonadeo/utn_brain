# TPI Simulación — Molinetes de Constitución (Línea C)

Grupo: Juan Cruz Bonadeo y Matías Estevez, comisión 401. Ficha del TPI en la wiki: `SIM.md`, sección 3.

## Qué hay en cada lugar

```
subte/
├── SubteConstitucion.alp          ← el modelo (AnyLogic 8 PLE)
├── plano_constitucion_modelo.dxf  ← plano que importa el .alp
├── corridas_peatonales.csv        ← salida de producción que escribe AnyLogic (24 corridas al 30/11)
├── corridas_peatonales_ventanas.csv
├── 3d/            ← figuras 3D del modelo (gitignorado; datos/copiar_figuras_3d.py)
├── al_internal/   ← caché de AnyLogic (gitignorado)
├── datos/         ← entradas del modelo y los scripts que las generan (SBASE, Roca, OSM, plano)
├── analisis/      ← carga, análisis estadístico y tablas/figuras del informe + 04-resultados-corridas.xlsx
├── verificacion/  ← verificador del modelo y la reproducción en Windows
├── corridas-descartadas/  ← corridas de versiones viejas del modelo y pilotos (no se usan)
├── informe/       ← informe LaTeX (capitulos/, generado/ por analisis/resultados_informe.py, PDF)
├── docs/          ← documentación de trabajo: caso, modelo, plan, pedidos de datos, antecedentes
└── entregas/      ← lo entregado o presentado, una carpeta por hito
    ├── 2026-09-22-propuesta-tema/
    ├── 2026-09-23-definicion-caso/
    ├── 2026-10-12-avance/
    ├── 2026-11-04-demo/
    ├── 2026-11-11-defensa/   ← incluye 05-guion-video.md y TPI_Subte_Presentacion.pptx (versión vieja del video)
    └── 2026-11-30-avance/    ← guion, diapositivas, documento y textos del formulario
```

**Lo que queda en la raíz no se mueve.** AnyLogic resuelve rutas relativas al `.alp`: `3d/`,
`datos/arribos_roca_constitucion_habiles.csv`, el `.dxf` y los `corridas_peatonales*.csv` que escriben los
experimentos.

## Comandos

Desde la raíz del repo:

```sh
.venv/bin/python materias/SIM/entregables/TPI/subte/verificacion/verificar_modelo.py  # antes y después de tocar el .alp (necesita openpyxl: venv)
.venv/bin/python materias/SIM/entregables/TPI/subte/analisis/cargar_corridas.py \
  materias/SIM/entregables/TPI/subte/corridas_peatonales.csv [--escribir]        # valida / carga la planilla
.venv/bin/python materias/SIM/entregables/TPI/subte/analisis/resultados_informe.py  # tablas y figuras del informe
node scripts/sim/subte-avance-pptx.js                                            # diapositivas del avance 30/11
```

Los scripts de `analisis/` toman por defecto el `corridas_peatonales.csv` de la raíz, se corran desde donde se
corran. Los generadores de documentos y diapositivas viven en `scripts/sim/`.
