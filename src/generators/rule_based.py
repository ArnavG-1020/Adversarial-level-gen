"""
Hand-written level generator. No machine learning.

Exists as the baseline every later generator must beat. If an LSTM can't
outperform a few lines of loops and randomness, that is worth knowing.
"""

import random
import numpy as np
from tiles import CHAR_TO_INT

EMPTY = CHAR_TO_INT["-"]
GROUND = CHAR_TO_INT["X"]

HEIGHT = 14
GROUND_ROW = 12          # ground starts at this row, fills to the bottom

"""Adding elevations"""
MIN_GROUND = 5     #Comparison1 -- 8    # highest the floor can go (small row = high)
MAX_GROUND = 12          # lowest
STEP_CHANCE = 0.22       # chance per column of changing height
MAX_STEP = 3             # tiles a single step can move

"""Adding Gaps/pits"""
GAP_CHANCE = 0.02       # chance per column of starting a gap
MIN_GAP, MAX_GAP = 2, 5
SAFE_START = 8           # no gaps in the first N columns
SAFE_END = 6             # or the last N

"""Adding enemies and coins"""
ENEMY = CHAR_TO_INT["E"]
COIN = CHAR_TO_INT["o"]

ENEMY_CHANCE = 0.14           # per column, on flat ground
COIN_CHANCE = 0.08
MIN_ENEMY_SPACING = 2      


def generate(width=100, seed=None,
             gap_chance=0.04, enemy_chance=0.14,
             step_chance=0.22, max_step=3, max_gap=5):
    """Produce a level grid of the given width."""
    rng = random.Random(seed)
    grid = np.full((HEIGHT, width), EMPTY, dtype=np.uint8)

    height = GROUND_ROW
    col = 0

    while col < width:
        in_safe_zone = col < SAFE_START or col > width - SAFE_END

        if not in_safe_zone and rng.random() < gap_chance:
            gap = rng.randint(MIN_GAP, max_gap)
            col += gap
            continue

        if col > 4 and rng.random() < step_chance:
            step = rng.randint(1, max_step) * rng.choice([-1, 1])
            height = max(MIN_GROUND, min(MAX_GROUND, height + step))

        grid[height:, col] = GROUND
        col += 1

    # second pass: enemies and coins
    profile = [
        int(np.flatnonzero(grid[:, c] == GROUND)[0])
        if (grid[:, c] == GROUND).any() else None
        for c in range(width)
    ]

    last_enemy = -MIN_ENEMY_SPACING
    for col in range(SAFE_START, width - SAFE_END):
        h = profile[col]
        if h is None:
            continue

        if col - last_enemy >= MIN_ENEMY_SPACING and rng.random() < enemy_chance:
            grid[h - 1, col] = ENEMY
            last_enemy = col

        if rng.random() < COIN_CHANCE:
            drop = rng.randint(2, 4)
            if h - drop > 0 and grid[h - drop, col] == EMPTY:
                grid[h - drop, col] = COIN

    return grid


def generate_varied(width=100, seed=None):
    """Roll random parameters, then generate. Produces a spread, not a clump."""
    rng = random.Random(seed)
    return generate(
        width, seed,
        gap_chance=rng.uniform(0.01, 0.08),
        enemy_chance=rng.uniform(0.02, 0.25),
        step_chance=rng.uniform(0.10, 0.35),
        max_step=rng.randint(2, 5),    #Comparision1 -- (1,4)
        max_gap=rng.randint(2, 6),
    )