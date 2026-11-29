"""Rebuild original figures: uv run --with matplotlib assets/build_figures.py.
Requires Graphviz 'dot'. Run from any directory.
"""
from pathlib import Path
import subprocess
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
images = root / "images"
for source in images.glob("*.dot"):
    for fmt in ("png", "pdf"):
        subprocess.run(["dot", "-T" + fmt, str(source),
                        "-o", str(source.with_suffix("." + fmt))], check=True)

plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(7.4, 3.8), layout="constrained")
betas = [0.1 * 100 ** (i / 180) for i in range(181)]
reference, rewards = [0.5, 0.3, 0.2], [1, 0, -1]
policies = []
for beta in betas:
    weights = [q * math.exp(r / beta) for q, r in zip(reference, rewards)]
    policies.append([w / sum(weights) for w in weights])
for j, (name, color) in enumerate(zip("ABC", ["#107983", "#b66c24", "#526774"])):
    ax.plot(betas, [p[j] for p in policies], label=f"{name}: reward {rewards[j]}",
            color=color, linewidth=2.4)
    ax.axhline(reference[j], linestyle=":", color=color, alpha=.65)
ax.set_xscale("log")
ax.set(xlabel=r"KL coefficient $\beta$ (log scale)",
       ylabel="Optimal response probability", ylim=(0, 1.03),
       title="Exact three-response illustration")
ax.axvline(1, color="#bbbbbb", linewidth=.8, zorder=0)
ax.legend(frameon=False, loc="upper right")
ax.text(.03, .43, "Dotted lines: reference probabilities",
        transform=ax.transAxes, fontsize=10)
for ext in ("png", "pdf"):
    fig.savefig(images / ("kl-temperature." + ext), dpi=200)
plt.close(fig)
