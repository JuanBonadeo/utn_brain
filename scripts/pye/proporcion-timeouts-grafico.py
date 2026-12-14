# Gráfico de la PH de proporción del ejercicio inventado de timeouts:
# barras de Y ~ Bi(150; 0,10) bajo H0, región de rechazo Y >= 22 (cola derecha).
from math import comb
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[2]
out = root / "materias" / "PYE" / "figs" / "proporcion-timeouts-ph-binomial.png"

n, p0, yc, yobs = 150, 0.10, 22, 21
pmf = lambda k: comb(n, k) * p0**k * (1 - p0) ** (n - k)
ks = list(range(3, 31))
ps = [pmf(k) for k in ks]
alpha_real = sum(pmf(k) for k in range(yc, n + 1))

fig, ax = plt.subplots(figsize=(8, 3.8), dpi=200)
cols = ["#d9534f" if k >= yc else "#9ec5e8" for k in ks]
edge = ["#2e7d32" if k == yobs else "none" for k in ks]
ax.bar(ks, ps, color=cols, edgecolor=edge, linewidth=[2 if k == yobs else 0 for k in ks], width=0.8)
ax.axvline(yc - 0.5, color="#d9534f", lw=1.2, ls="--")
ax.axhline(0, color="black", lw=0.8)
ax.text(yc - 0.3, 0.085, "valor crítico\n$y_c = 22$", color="#b52b27", fontsize=9)
ax.text(24.2, 0.035, "región de rechazo\n$Y \\geq 22$\n$\\alpha$ real $= 0{,}0440$", color="#b52b27", fontsize=9)
ax.text(8.5, 0.075, "no se rechaza $H_0$\n$Y \\leq 21$  (0,9560)", color="#1f3b73", fontsize=9, ha="center")
ax.annotate("$y_{obs} = 21$\nno se rechaza", (yobs, pmf(yobs)), xytext=(19.3, 0.088), ha="center",
            fontsize=9, color="#2e7d32", arrowprops=dict(arrowstyle="->", color="#2e7d32", lw=0.9))
ax.annotate("$E(Y) = n\\pi_0 = 15$", (15, pmf(15)), xytext=(11.2, 0.105), ha="center", fontsize=9,
            color="#1f3b73", arrowprops=dict(arrowstyle="-", color="#1f3b73", lw=0.7))
ax.set_xlim(2.3, 30.7); ax.set_ylim(0, 0.118)
ax.set_xticks(range(5, 31, 5))
ax.set_yticks([])
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.set_xlabel("$y$ (solicitudes con timeout en la muestra)", fontsize=9)
ax.set_title("$Y \\sim Bi(150;\\ 0{,}10)$ bajo $H_0$   ($H_a:\\ \\pi > 0{,}10$)", fontsize=10)
fig.tight_layout()
fig.savefig(out)
print(out, "alpha real", round(alpha_real, 4))
