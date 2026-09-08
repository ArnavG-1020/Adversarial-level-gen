"""
Rendering level grids to PNG images.

Deliberately simple: one flat colour per tile, scaled up so it's visible.
No sprites. This exists so you can look at a level, not so it looks good.
"""

from pathlib import Path
import numpy as np
import matplotlib.image as mpimg

from tiles import COLORS


def to_rgb(grid, scale=8):
    """Grid of tile ints -> RGB image array, each tile a scale x scale block."""
    palette = np.array(COLORS, dtype=np.uint8)
    img = palette[grid]                       # (h, w, 3)
    img = img.repeat(scale, axis=0)           # stretch rows
    img = img.repeat(scale, axis=1)           # stretch columns
    return img


def save_png(grid, path, scale=8):
    """Render a grid and write it to a PNG file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    mpimg.imsave(path, to_rgb(grid, scale))
    return path
