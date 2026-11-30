import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import loader, solver
from tiles import CHAR_TO_INT

EMPTY_T = CHAR_TO_INT["-"]
SOLID_T = CHAR_TO_INT["X"]


def test_all_real_levels_are_solvable():
    levels = loader.load_all()
    assert len(levels) >= 15
    for name, grid in levels.items():
        assert solver.is_solvable(grid), f"{name} should be solvable"


def test_wide_pit_is_not_solvable():
    grid = loader.load_level(loader.MARIO_DIR / "mario-1-1.txt")
    grid[:, 100:118] = EMPTY_T
    assert not solver.is_solvable(grid)


def test_full_height_wall_is_not_solvable():
    grid = loader.load_level(loader.MARIO_DIR / "mario-1-1.txt")
    grid[:, 100] = SOLID_T
    assert not solver.is_solvable(grid)


def test_small_gap_is_solvable():
    grid = loader.load_level(loader.MARIO_DIR / "mario-1-1.txt")
    grid[:, 100:103] = EMPTY_T
    assert solver.is_solvable(grid)


def test_round_trip_is_exact():
    for path in loader.level_paths():
        grid = loader.load_level(path)
        original = "\n".join(
            ln for ln in path.read_text().splitlines() if ln.strip()
        )
        assert loader.to_text(grid) == original, path.name