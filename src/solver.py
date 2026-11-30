"""
Playability solver

It ignores stomping and treats enemies as hazards,
so it may reject a level a skilled player could beat, but it will never
call an impossible level solvable.
"""

import numpy as np
from tiles import SOLID_INTS

#Same as play.py
from physics import TILE, GRAVITY, JUMP_SPEED, PLAYER_SPEED

PLAYER_TILES_TALL = 2


def _solid(grid, row, col):
    """Is this cell solid? Out of bounds counts as empty."""
    rows, cols = grid.shape
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False
    return grid[row, col] in SOLID_INTS


def standable(grid):
    """
    Every cell the player could stand on.

    A cell qualifies if it is not solid, the cell below IS solid, and there
    is headroom above for the player's height.
    """
    rows, cols = grid.shape
    out = set()

    for row in range(rows):
        for col in range(cols):
            if _solid(grid, row, col):
                continue
            if not _solid(grid, row + 1, col):
                continue
            headroom = all(
                not _solid(grid, row - h, col)
                for h in range(1, PLAYER_TILES_TALL)
            )
            if headroom:
                out.add((row, col))

    return out

from collections import deque

MAX_JUMP_UP = 4        # tiles the player can rise
MAX_JUMP_ACROSS = 7    # tiles cleared horizontally in one jump
MAX_FALL_ACROSS = 8    # horizontal drift while falling


def _clear_h(grid, row, c0, c1):
    """Horizontal run along one row, inclusive."""
    for c in range(min(c0, c1), max(c0, c1) + 1):
        if _solid(grid, row, c):
            return False
    return True


def _clear_v(grid, col, r0, r1):
    """Vertical run along one column, inclusive."""
    for r in range(min(r0, r1), max(r0, r1) + 1):
        if _solid(grid, r, col):
            return False
    return True


def neighbours(grid, spot, spots):
    """Standable cells reachable from `spot` in one move."""
    row, col = spot
    out = []

    # walk
    for d in (-1, 1):
        if (row, col + d) in spots:
            out.append((row, col + d))

    # jump: rise at the source column, then move across
    for dr in range(-MAX_JUMP_UP, 1):
        for dc in range(-MAX_JUMP_ACROSS, MAX_JUMP_ACROSS + 1):
            target = (row + dr, col + dc)
            if target not in spots:
                continue
            if _clear_v(grid, col, row, row + dr) and \
               _clear_h(grid, row + dr, col, col + dc):
                out.append(target)

    # fall: move across at the source row, then drop
    rows = grid.shape[0]
    for dr in range(1, rows):
        for dc in range(-MAX_FALL_ACROSS, MAX_FALL_ACROSS + 1):
            target = (row + dr, col + dc)
            if target not in spots:
                continue
            if _clear_h(grid, row, col, col + dc) and \
               _clear_v(grid, col + dc, row, row + dr):
                out.append(target)

    return out


def reachable(grid, start=None):
    """Every standable cell reachable from the start, via BFS."""
    spots = standable(grid)
    if not spots:
        return set(), spots

    if start is None:
        leftmost = min(c for _, c in spots)
        start = max((r, c) for r, c in spots if c == leftmost)

    seen = {start}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for nxt in neighbours(grid, current, spots):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)

    return seen, spots


def is_solvable(grid):
    """Can the player reach the far right of the level?"""
    seen, spots = reachable(grid)
    if not seen:
        return False
    goal_col = grid.shape[1] - 2
    return any(c >= goal_col for _, c in seen)