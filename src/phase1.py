"""
Phase 1 check. Run this to confirm loading and rendering work.

    python src/phase1.py

Success looks like: every level loads, every round-trip matches, and PNGs
appear in outputs/levels/.
"""

from pathlib import Path
from collections import Counter

import loader
import render
from tiles import CHARS, INT_TO_CHAR

OUT = loader.ROOT / "outputs" / "levels"


def main():
    paths = loader.level_paths()
    print(f"Found {len(paths)} level files in:\n  {loader.MARIO_DIR}\n")

    levels = {}
    for p in paths:
        try:
            levels[p.stem] = loader.load_level(p)
        except ValueError as e:
            print(f"  SKIPPED {p.name}: {e}")

    if not levels:
        print("No levels loaded. Check the path above.")
        return

    print(f"Loaded {len(levels)} levels.\n")

    # --- sizes -------------------------------------------------------------
    print("name                 height  width")
    for name, g in levels.items():
        h, w = g.shape
        print(f"  {name:<18} {h:>6} {w:>6}")

    heights = {g.shape[0] for g in levels.values()}
    print(f"\nDistinct heights: {sorted(heights)}")
    if len(heights) > 1:
        print("  (mixed heights -- worth knowing before phase 8)")

    # --- round trip --------------------------------------------------------
    print("\nRound-trip check (text -> grid -> text):")
    bad = []
    for name, g in levels.items():
        original = (loader.MARIO_DIR / f"{name}.txt").read_text()
        original = "\n".join(ln for ln in original.splitlines() if ln.strip())
        if loader.to_text(g) != original:
            bad.append(name)
    if bad:
        print(f"  MISMATCH in: {bad}")
    else:
        print(f"  all {len(levels)} levels match")

    # --- tile distribution -------------------------------------------------
    counts = Counter()
    for g in levels.values():
        counts.update(g.flatten().tolist())
    total = sum(counts.values())

    print(f"\nTile distribution across {total:,} tiles:")
    for value, n in counts.most_common():
        ch = INT_TO_CHAR[int(value)]
        print(f"  '{ch}'  {n:>7,}  {100 * n / total:5.1f}%")

    unused = set(range(len(CHARS))) - set(counts)
    if unused:
        print(f"  unused: {[INT_TO_CHAR[i] for i in sorted(unused)]}")

    # --- render ------------------------------------------------------------
    print(f"\nRendering to {OUT} ...")
    for name, g in levels.items():
        render.save_png(g, OUT / f"{name}.png")
    print(f"  wrote {len(levels)} PNGs")

    print("\nPhase 1 done. Open outputs/levels/mario-1-1.png and look at it.")


if __name__ == "__main__":
    main()
