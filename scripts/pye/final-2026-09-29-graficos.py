# Gráficos de la solución del final de PyE del 29-09-2026:
# box-plot (Ej 1), áreas de la exponencial (Ej 2) y región de rechazo con t35 (Ej 4).
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[2]
figs = root / "materias" / "PYE" / "figs"
AZUL, ROJO, OSCURO = "#9ec5e8", "#d9534f", "#1f3b73"


def limpiar(ax, y=False):
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    if not y:
        ax.set_yticks([])


# Ej 1: box-plot a partir del resumen de cinco números
fig, ax = plt.subplots(figsize=(8, 2.6), dpi=200)
ax.bxp([{"med": 104, "q1": 96, "q3": 118, "whislo": 82, "whishi": 151, "fliers": []}],
       orientation="horizontal", widths=0.45, showfliers=False, patch_artist=True,
       boxprops=dict(facecolor=AZUL, edgecolor=OSCURO), medianprops=dict(color=OSCURO, lw=2),
       whiskerprops=dict(color=OSCURO), capprops=dict(color=OSCURO))
ax.plot(108, 1, marker="x", color=ROJO, ms=9, mew=2)
ax.annotate("$\\bar x = 108$", (108, 1), xytext=(108, 1.42), ha="center", color=ROJO, fontsize=9)
for v, l in [(82, "82"), (96, "$q_1=96$"), (104, "$\\tilde x=104$"), (118, "$q_3=118$"), (151, "151")]:
    ax.text(v, 0.62, l, ha="center", va="top", fontsize=9)
for v, l in [(63, "LI = 63"), (151, "LS = 151")]:
    ax.axvline(v, color="#888", ls="--", lw=1)
    ax.text(v, 1.55, l, ha="center", fontsize=8.5, color="#555")
ax.set_xlim(55, 160); ax.set_ylim(0.45, 1.7)
ax.set_xlabel("tiempo de respuesta (ms)")
limpiar(ax)
fig.tight_layout()
fig.savefig(figs / "final-2026-09-29-boxplot.png")

# Ej 2: densidad exponencial con media 18 h
f = lambda x: math.exp(-x / 18) / 18
xs = [i * 0.1 for i in range(0, 801)]
fig, axs = plt.subplots(1, 2, figsize=(9, 2.7), dpi=200)
for ax, (a, b, tit) in zip(axs, [(24, 80, "b) $P(X > 24) = 0{,}2636$"), (0, 10, "c) $P(X \\leq 10) = 0{,}4262$")]):
    ax.plot(xs, [f(x) for x in xs], color=OSCURO, lw=1.6)
    xr = [x for x in xs if a <= x <= b]
    ax.fill_between(xr, [f(x) for x in xr], color=ROJO, alpha=0.7, lw=0)
    ax.set_title(tit, fontsize=10)
    ax.set_xlabel("horas")
    ax.set_xlim(0, 80); ax.set_ylim(0, 0.06)
    limpiar(ax)
fig.tight_layout()
fig.savefig(figs / "final-2026-09-29-exponencial.png")

# Ej 4: región de rechazo con t35, alfa = 0,01, cola derecha
nu = 35
c = math.gamma((nu + 1) / 2) / (math.sqrt(nu * math.pi) * math.gamma(nu / 2))
ft = lambda x: c * (1 + x * x / nu) ** (-(nu + 1) / 2)
tc, tobs = 2.4377, 6.094
xs = [-4 + i * 0.01 for i in range(1101)]
fig, ax = plt.subplots(figsize=(8, 2.8), dpi=200)
ax.plot(xs, [ft(x) for x in xs], color=OSCURO, lw=1.6)
ax.fill_between(xs, [ft(x) for x in xs], color=AZUL, alpha=0.35, lw=0)
xr = [x for x in xs if x >= tc]
ax.fill_between(xr, [ft(x) for x in xr], color=ROJO, alpha=0.75, lw=0)
ax.axvline(tc, color=ROJO, ls="--", lw=1, ymax=0.75)
ax.text(tc, -0.02, "$t_{35;\\,0,99} = 2{,}4377$", ha="center", va="top", fontsize=9, color="#b52b27")
ax.annotate("$\\alpha = 0{,}01$", (2.9, 0.008), xytext=(3.6, 0.12), fontsize=10, color="#b52b27",
            arrowprops=dict(arrowstyle="-", color="#b52b27", lw=0.7))
ax.text(0, 0.12, "no se\nrechaza $H_0$", ha="center", fontsize=9, color=OSCURO)
ax.text(4.9, 0.25, "región de\nrechazo", ha="center", fontsize=9, color="#b52b27")
ax.plot(tobs, 0, marker="v", color="green", ms=10, clip_on=False)
ax.text(tobs, 0.035, "$t_{obs} = 6{,}09$", ha="center", fontsize=9, color="green")
ax.text(0, -0.02, "0", ha="center", va="top", fontsize=9)
ax.axhline(0, color="black", lw=0.8)
ax.set_xlim(-4, 7); ax.set_ylim(0, 0.43); ax.set_xticks([])
limpiar(ax)
ax.spines["bottom"].set_visible(False)
fig.tight_layout()
fig.savefig(figs / "final-2026-09-29-region-t35.png")
print("ok")
