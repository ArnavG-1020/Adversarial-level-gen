import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import loader, metrics

levels = loader.load_all()
points = {name: metrics.all_metrics(g) for name, g in levels.items()}

x = [m["linearity"] for m in points.values()]
y = [m["leniency"] for m in points.values()]

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, y, s=60, c="#2d7", edgecolors="black", zorder=3)

for name, m in points.items():
    ax.annotate(name.replace("mario-", ""),
                (m["linearity"], m["leniency"]),
                fontsize=7, xytext=(4, 4), textcoords="offset points")

ax.set_xlabel("linearity  (ground height variation)")
ax.set_ylabel("leniency  (higher = more forgiving)")
ax.set_title("Super Mario Bros. levels in metric space")
ax.grid(alpha=0.3, zorder=0)

out = loader.ROOT / "outputs" / "expressive_range.png"
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=140, bbox_inches="tight")
print(f"wrote {out}")

print(f"\nlinearity: {min(x):.2f} to {max(x):.2f}")
print(f"leniency:  {min(y):.2f} to {max(y):.2f}")