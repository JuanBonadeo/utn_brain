# Gráfico de la PH del simulacro 2025-05-20 ej 2c: t24, región de rechazo a derecha.
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[2]
out = root / "materias" / "PYE" / "figs" / "final-2025-05-20-ph-t24.png"

gl = 24
c = math.gamma((gl + 1) / 2) / (math.sqrt(gl * math.pi) * math.gamma(gl / 2))
f = lambda t: c * (1 + t * t / gl) ** (-(gl + 1) / 2)
tc, t1, t2 = 1.7109, 2.6613, -4.8025

xs = [-5.6 + i * 0.01 for i in range(1001)]
ys = [f(x) for x in xs]
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=200)
ax.plot(xs, ys, color="#1f3b73", lw=1.8)
xr = [x for x in xs if x >= tc]
ax.fill_between(xr, [f(x) for x in xr], color="#d9534f", alpha=0.45, lw=0)
xl = [x for x in xs if x <= tc]
ax.fill_between(xl, [f(x) for x in xl], color="#9ec5e8", alpha=0.35, lw=0)
ax.axvline(tc, color="#d9534f", lw=1.2, ls="--")
ax.axhline(0, color="black", lw=0.8)
ax.text(tc + 0.08, 0.30, "valor crítico\n$t_{24;\\,0,95} = 1{,}7109$", color="#b52b27", fontsize=9)
ax.text(2.95, 0.045, "región de rechazo\n$\\alpha = 0{,}05$", color="#b52b27", fontsize=9)
ax.text(0, 0.07, "no se rechaza $H_0$\n(0,95)", color="#1f3b73", fontsize=9, ha="center")
for t, lab, col in [(t1, "$t_{obs,1} = 2{,}66$\nse rechaza", "#2e7d32"), (t2, "$t_{obs,2} = -4{,}80$\nno se rechaza", "#6a1b9a")]:
    ax.plot([t], [0], marker="v", color=col, ms=9, clip_on=False)
    ax.annotate(lab, (t, 0), xytext=(t, 0.16), ha="center", fontsize=9, color=col,
                arrowprops=dict(arrowstyle="-", color=col, lw=0.8))
ax.set_xlim(-5.6, 4.4); ax.set_ylim(0, 0.43)
ax.set_xticks([-5, -4, -3, -2, -1, 0, 1, 2, 3, 4])
ax.set_yticks([])
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.set_title("$T = \\frac{\\bar X_i - 45}{S/\\sqrt{25}} \\sim t_{24}$ bajo $H_0$   ($H_a:\\ \\mu_i > 45$)", fontsize=10)
fig.tight_layout()
fig.savefig(out)
print(out)
