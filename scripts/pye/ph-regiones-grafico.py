# Gráfico modelo de la región de rechazo para Z o T: Ha >, Ha < y Ha ≠.
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[2]
out = root / "materias" / "PYE" / "figs" / "ph-regiones-z.png"

f = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
xs = [-4 + i * 0.01 for i in range(801)]
AZUL, ROJO = "#9ec5e8", "#d9534f"

casos = [
    ("$H_a:\\ \\theta > \\theta_0$  (derecha)", [(1.6449, 4)], ["$z_{1-\\alpha}$"], [1.6449], "$\\alpha$"),
    ("$H_a:\\ \\theta < \\theta_0$  (izquierda)", [(-4, -1.6449)], ["$-z_{1-\\alpha}$"], [-1.6449], "$\\alpha$"),
    ("$H_a:\\ \\theta \\neq \\theta_0$  (dos colas)", [(-4, -1.96), (1.96, 4)], ["$-z_{1-\\alpha/2}$", "$z_{1-\\alpha/2}$"], [-1.96, 1.96], "$\\alpha/2$"),
]

fig, axs = plt.subplots(1, 3, figsize=(12, 3.3), dpi=200)
for ax, (tit, regs, labs, crits, area) in zip(axs, casos):
    ax.plot(xs, [f(x) for x in xs], color="#1f3b73", lw=1.6)
    ax.fill_between(xs, [f(x) for x in xs], color=AZUL, alpha=0.35, lw=0)
    for a, b in regs:
        xr = [x for x in xs if a <= x <= b]
        ax.fill_between(xr, [f(x) for x in xr], color=ROJO, alpha=0.75, lw=0)
        xm = (max(a, -3.2) + min(b, 3.2)) / 2
        ax.annotate(area, (xm, f(xm) * 0.4), xytext=(xm, 0.17), ha="center", fontsize=11, color="#b52b27",
                    arrowprops=dict(arrowstyle="-", color="#b52b27", lw=0.7))
    for c, l in zip(crits, labs):
        ax.axvline(c, color=ROJO, lw=1, ls="--", ymax=0.75)
        ax.text(c, -0.045, l, ha="center", va="top", fontsize=10, color="#b52b27")
    ax.text(0, 0.12, "no se\nrechaza $H_0$", ha="center", fontsize=9, color="#1f3b73")
    ax.text(0, -0.045, "0", ha="center", va="top", fontsize=10)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlim(-4, 4); ax.set_ylim(0, 0.45)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ["top", "right", "left", "bottom"]:
        ax.spines[s].set_visible(False)
    ax.set_title(tit, fontsize=11)
fig.text(0.5, 0.005, "Distribución del estadístico bajo $H_0$: $N(0;1)$ o $t_{n-1}$. Rojo = región de rechazo.", ha="center", fontsize=9, color="#333")
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig(out)
print(out)
