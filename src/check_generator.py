import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import loader, render, solver, metrics
from generators import rule_based

grid = rule_based.generate(width=100, seed=1)
print(f"shape:    {grid.shape}")
print(f"solvable: {solver.is_solvable(grid)}")
print(metrics.all_metrics(grid))

out = loader.ROOT / "outputs" / "generated.png"
render.save_png(grid, out)
print(f"wrote {out}")