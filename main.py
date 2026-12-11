#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY inspired-by recipe to /output/entry.txt.
Deterministic: standard library only, no network, no randomness,
no environment reads. The recipe is a fixed string; the program
checks it against the 1-1000 character gate before writing.
"""

import os

RECIPE = (
    "Rouge at Home \u2014 Baccarat Rouge 540, inspired-by "
    "(10 mL EDP, 20%). Concentrate, 100 drops = 2.00 mL "
    "(1 drop \u2248 0.02 mL): top \u2014 saffron 10% tincture 3, "
    "jasmine absolute 8; heart \u2014 amberwood 22, ambergris "
    "tincture 10 (or ambrette seed); base \u2014 fir balsam "
    "absolute 12, cedarwood 14, sugar cane absolute 8, "
    "ambroxan 10% 18, oakmoss 1% 5. Blend base first, then "
    "heart, then top; rest 24 h. Add 8.00 mL perfumer's "
    "alcohol (190 proof), shake, macerate 4 weeks in a cool "
    "dark place, shaking weekly; chill 24 h, filter, bottle "
    "in amber glass. Wear: patch-test, 2 sprays on pulse "
    "points. Store cool and dark; use within 12 months. "
    "Materials from Perfumer's Apprentice, Eden Botanicals "
    "or Hermitage Oils. Original inspired-by blend from the "
    "public notes, not the commercial formula. Ready when "
    "the sharp alcohol edge softens and the sweet amber "
    "drydown lasts 6+ hours on skin."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            "entry must be 1-1000 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
