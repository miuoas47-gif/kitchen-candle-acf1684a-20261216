#!/usr/bin/env python3
"""Write the Kitchen Candle entry text to the make.fun output directory."""

import os
from pathlib import Path

# Recipe arithmetic (grams). Fragrance parts map onto the four public notes.
WAX_G = 184
FRAGRANCE_PARTS_G = {
    "rich mahogany": 6,
    "black teakwood": 5,
    "dark oak": 3,
    "frosted lavender": 2,
}
FRAGRANCE_G = 16
TOTAL_G = 200

ENTRY = """Kitchen Candle: Inspired-by Mahogany Teakwood
An original kitchen blend from Bath & Body Works' public notes only — not its proprietary formula.
Makes one 200g candle in a 250ml, 70mm-diameter jar.
You need: kitchen scale, thermometer, heatproof jug and a wick sticker.
Weigh: 184g soy-blend wax + 16g fragrance (8% of the 200g total) = 200g.
Fragrance: 6g rich mahogany oil, 5g black teakwood oil, 3g dark oak oil, 2g frosted lavender oil (6+5+3+2=16g).
Wick: one ECO-14 cotton wick, centred and held taut, sized for this 200g / 70mm jar.
1. Melt wax in a double boiler to 75°C; never leave it unattended.
2. Cool to 65°C, stir in fragrance gently for 2 minutes.
3. Pour slowly at 60°C, tap jar to release bubbles, keep wick centred.
4. Cool undisturbed 24 hours, trim wick to 5mm, cure 7-14 days before burning.
Safety: burn on a heatproof surface away from drafts, curtains and children; never burn more than 4 hours or leave unattended, and stop with 10mm wax left."""


def main() -> None:
    # Arithmetic must add up exactly as stated in the entry.
    assert sum(FRAGRANCE_PARTS_G.values()) == FRAGRANCE_G, "fragrance parts must sum to fragrance load"
    assert WAX_G + FRAGRANCE_G == TOTAL_G, "wax + fragrance must equal total"
    assert FRAGRANCE_G * 100 == 8 * TOTAL_G, "fragrance must be 8% of total"
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
