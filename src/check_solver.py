import loader, render, solver
import matplotlib.image as mpimg

grid = loader.load_level(loader.MARIO_DIR / "mario-1-1.txt")
seen, spots = solver.reachable(grid)

print(f"standable: {len(spots)}")
print(f"reachable: {len(seen)}")
print(f"solvable:  {solver.is_solvable(grid)}")

img = render.to_rgb(grid, scale=8)
for row, col in spots:
    y, x = row * 8, col * 8
    img[y:y + 8, x:x + 8] = (255, 0, 255) if (row, col) not in seen else (0, 255, 0)

out = loader.ROOT / "outputs" / "reachable.png"
mpimg.imsave(out, img)
print(f"wrote {out}")


#It rejects broken levels
import numpy as np
from tiles import CHAR_TO_INT

EMPTY_T = CHAR_TO_INT["-"]

# a wide pit nothing can clear
pit = grid.copy()
pit[:, 100:118] = EMPTY_T
print(f"18-tile pit      -> solvable: {solver.is_solvable(pit)}")

# a wall from floor to ceiling
wall = grid.copy()
wall[:, 100] = CHAR_TO_INT["X"]
print(f"full-height wall -> solvable: {solver.is_solvable(wall)}")

# a gap the player SHOULD clear
small = grid.copy()
small[:, 100:103] = EMPTY_T
print(f"3-tile gap       -> solvable: {solver.is_solvable(small)}")

import time
t = time.perf_counter()
for _ in range(20):
    solver.is_solvable(grid)
print(f"20 runs: {time.perf_counter() - t:.2f}s")