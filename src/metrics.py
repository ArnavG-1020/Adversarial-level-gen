"""
Numeric descriptors of a level.
"""

import numpy as np
from tiles import SOLID_INTS, CHAR_TO_INT

ENEMY = CHAR_TO_INT["E"]
SOLID_ARR = np.array(sorted(SOLID_INTS))


def _solid_mask(grid):
    """Boolean array: True wherever a tile blocks movement."""
    return np.isin(grid, SOLID_ARR)


def ground_profile(grid):
    """For each column, the row of its highest solid tile. None if empty."""
    solid = _solid_mask(grid)
    profile = []
    for col in range(grid.shape[1]):
        column = np.flatnonzero(solid[:, col])
        profile.append(int(column[0]) if column.size else None)
    return profile


def density(grid):
    """Fraction of the level that is solid."""
    return float(_solid_mask(grid).mean())


def gaps(grid):
    """Widths of every run of columns with no floor at all."""
    profile = ground_profile(grid)
    out, run = [], 0
    for height in profile + [0]:
        if height is None:
            run += 1
        elif run:
            out.append(run)
            run = 0
    return out


def linearity(grid):
    """
    How much the ground height varies, in tiles.

    0 means perfectly flat. Higher means more vertical movement demanded.
    """
    heights = [h for h in ground_profile(grid) if h is not None]
    return float(np.std(heights)) if heights else 0.0


def enemy_count(grid):
    return int((grid == ENEMY).sum())


def leniency(grid):
    """
    How forgiving the level is. Lower = harsher.

    Each gap and each enemy counts against it, normalised by level width.
    """
    width = grid.shape[1]
    hazards = sum(gaps(grid)) + enemy_count(grid)
    return 1.0 - min(1.0, hazards / width)


def all_metrics(grid):
    g = gaps(grid)
    return {
        "width": int(grid.shape[1]),
        "density": density(grid),
        "linearity": linearity(grid),
        "leniency": leniency(grid),
        "gap_count": len(g),
        "widest_gap": max(g) if g else 0,
        "enemies": enemy_count(grid),
    }