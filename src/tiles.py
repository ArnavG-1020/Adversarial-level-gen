"""
Tile definitions for Super Mario Bros. levels in the VGLC.

The character set and the solid/passable tags come from the VGLC legend file
(Figure 1 of the VGLC paper). Colours are ours, chosen so a rendered level is
readable at a glance.

Everything downstream -- physics, solver, generators -- reads tile properties
from here rather than hardcoding characters. Adding a tile means editing this
file only.
"""

TILES = {
    "-": {"name": "empty",          "solid": False, "color": (110, 170, 255)},
    "X": {"name": "ground",         "solid": True,  "color": (150,  75,  40)},
    "S": {"name": "breakable",      "solid": True,  "color": (200, 120,  60)},
    "?": {"name": "question_full",  "solid": True,  "color": (245, 200,  60)},
    "Q": {"name": "question_empty", "solid": True,  "color": (170, 140,  60)},
    "E": {"name": "enemy",          "solid": False, "color": (220,  50,  50)},
    "<": {"name": "pipe_top_left",  "solid": True,  "color": ( 60, 180,  90)},
    ">": {"name": "pipe_top_right", "solid": True,  "color": ( 60, 180,  90)},
    "[": {"name": "pipe_left",      "solid": True,  "color": ( 40, 150,  70)},
    "]": {"name": "pipe_right",     "solid": True,  "color": ( 40, 150,  70)},
    "o": {"name": "coin",           "solid": False, "color": (255, 230, 100)},
    "B": {"name": "bullet_top",     "solid": True,  "color": ( 90,  90,  90)},
    "b": {"name": "bullet_body",    "solid": True,  "color": ( 60,  60,  60)},
}

# Stable ordering. Index into these lists IS the integer encoding of a tile.
CHARS = list(TILES.keys())
CHAR_TO_INT = {c: i for i, c in enumerate(CHARS)}
INT_TO_CHAR = {i: c for c, i in CHAR_TO_INT.items()}

COLORS = [TILES[c]["color"] for c in CHARS]
SOLID_INTS = {CHAR_TO_INT[c] for c, t in TILES.items() if t["solid"]}

EMPTY = CHAR_TO_INT["-"]
GROUND = CHAR_TO_INT["X"]


def is_solid(value):
    """True if an integer tile value blocks movement."""
    return value in SOLID_INTS
