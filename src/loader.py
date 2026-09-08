"""
Loading VGLC level files into numpy grids, and back again.

A level is stored as a 2D uint8 array of shape (height, width). Row 0 is the
TOP of the level; the last row is the ground. Indexing is grid[row, col],
i.e. grid[y, x].
"""

from pathlib import Path
import numpy as np

from tiles import CHAR_TO_INT, INT_TO_CHAR

# Project root = parent of src/. Keeps paths working regardless of where you
# run the script from.
ROOT = Path(__file__).resolve().parent.parent
MARIO_DIR = ROOT / "data" / "VGLC" / "Super Mario Bros" / "Processed"


def load_level(path):
    """Read one VGLC .txt level into a uint8 numpy grid."""
    path = Path(path)
    lines = [ln for ln in path.read_text().splitlines() if ln.strip()]

    if not lines:
        raise ValueError(f"{path.name} is empty")

    widths = {len(ln) for ln in lines}
    if len(widths) != 1:
        raise ValueError(
            f"{path.name} has ragged rows: widths {sorted(widths)}"
        )

    unknown = {ch for ln in lines for ch in ln} - set(CHAR_TO_INT)
    if unknown:
        raise ValueError(
            f"{path.name} contains characters not in the legend: {sorted(unknown)}"
        )

    return np.array(
        [[CHAR_TO_INT[ch] for ch in ln] for ln in lines],
        dtype=np.uint8,
    )


def to_text(grid):
    """Convert a grid back to the VGLC text format."""
    return "\n".join(
        "".join(INT_TO_CHAR[int(v)] for v in row) for row in grid
    )


def save_level(grid, path):
    """Write a grid out as a VGLC-format .txt file."""
    Path(path).write_text(to_text(grid) + "\n")


def level_paths(directory=MARIO_DIR):
    """All .txt level files in a directory, sorted."""
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(
            f"Level directory not found: {directory}\n"
            "Did the VGLC clone land somewhere else?"
        )
    return sorted(directory.glob("*.txt"))


def load_all(directory=MARIO_DIR):
    """Load every level in a directory. Returns {filename: grid}."""
    out = {}
    for p in level_paths(directory):
        try:
            out[p.stem] = load_level(p)
        except ValueError as e:
            print(f"  skipped {p.name}: {e}")
    return out
