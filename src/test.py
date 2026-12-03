"""Test out bugs and fix them"""
# import loader, solver
# for name, g in sorted(loader.load_all().items()):
#     print(f"{name:<14} {solver.is_solvable(g)}")


# import loader, solver

# for name in ["mario-3-1", "mario-4-2", "mario-5-3", "mario-6-3", "mario-8-1"]:
#     grid = loader.load_level(loader.MARIO_DIR / f"{name}.txt")
#     seen, spots = solver.reachable(grid)
#     furthest = max(c for _, c in seen)
#     print(f"{name:<12} stuck at col {furthest:>4} of {grid.shape[1]}")


# import loader, solver
# grid = loader.load_level(loader.MARIO_DIR / "mario-8-1.txt")
# seen, _ = solver.reachable(grid)
# col = max(c for _, c in seen)
# print(f"stuck at col {col} of {grid.shape[1]}")
# lo, hi = max(0, col - 4), min(grid.shape[1], col + 14)
# print(loader.to_text(grid[:, lo:hi]))

# import loader

# spots = {"mario-3-1": 70, "mario-4-2": 56, "mario-5-3": 82,
#          "mario-6-3": 48, "mario-8-1": 213}

# for name, col in spots.items():
#     grid = loader.load_level(loader.MARIO_DIR / f"{name}.txt")
#     lo, hi = max(0, col - 4), min(grid.shape[1], col + 12)
#     print(f"\n{name}  cols {lo}-{hi}")
#     print(loader.to_text(grid[:, lo:hi]))

"""Testing solvability of different seeded generator"""
from generators import rule_based
import solver
ok = sum(solver.is_solvable(rule_based.generate(100, seed=s)) for s in range(20))
print(f"{ok}/20 solvable")