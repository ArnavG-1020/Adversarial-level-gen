import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import loader, metrics, solver
from generators import rule_based

# real levels
real = [metrics.all_metrics(g) for g in loader.load_all().values()]

# generated levels, only the solvable ones
gen, rejected = [], 0
for s in range(100):
    grid = rule_based.generate_varied(width=150, seed=s)
    if solver.is_solvable(grid):
        gen.append(metrics.all_metrics(grid))
    else:
        rejected += 1

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter([m["linearity"] for m in gen], [m["leniency"] for m in gen],
           s=28, c="#59f", alpha=0.5, label=f"rule-based (n={len(gen)})")
ax.scatter([m["linearity"] for m in real], [m["leniency"] for m in real],
           s=70, c="#2d7", edgecolors="black", zorder=3, label="real Mario")

ax.set_xlabel("linearity")
ax.set_ylabel("leniency")
ax.set_title("Rule-based generator vs real levels")
ax.legend()
ax.grid(alpha=0.3)

out = loader.ROOT / "outputs" / "comparison.png"
fig.savefig(out, dpi=140, bbox_inches="tight")
print(f"solvable: {len(gen)}/100  (rejected {rejected})")
print(f"wrote {out}")