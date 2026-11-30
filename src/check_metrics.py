import loader, metrics

levels = loader.load_all()
print(f"{len(levels)} levels\n")

keys = ["width", "density", "linearity", "leniency",
        "gap_count", "widest_gap", "enemies"]

print(f"{'level':<14}" + "".join(f"{k:>12}" for k in keys))
for name, grid in sorted(levels.items()):
    m = metrics.all_metrics(grid)
    row = "".join(
        f"{m[k]:>12.2f}" if isinstance(m[k], float) else f"{m[k]:>12}"
        for k in keys
    )
    print(f"{name:<14}{row}")