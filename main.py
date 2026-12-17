#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Gate: /output/entry.txt is UTF-8 text of 1 to 800 characters.
A short English recipe for a vanilla-coffee room scent made only
from ordinary kitchen ingredients, with exact quantities, simple
steps and a scent description. Room use only, never on skin, and
no flammable solvents: a gentle stovetop simmer pot, so the aroma
comes from warm steam rather than anything sprayed or applied.
Ground coffee and vanilla carry the luxury base, brown sugar
rounds the roast, and cloves with orange peel add a bright lift
so no single note overwhelms the rest. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Vanilla Coffee Room Scent (room use only, never on skin). "
    "Ingredients: 250 ml water, 2 tablespoons ground coffee, "
    "1 teaspoon vanilla extract, 1 teaspoon brown sugar, "
    "2 whole cloves, 1 strip orange peel. "
    "Steps: 1) Add everything to a small pan. "
    "2) Bring just to a simmer, then keep on the lowest heat for "
    "20 minutes, topping up water so it never boils dry. "
    "3) Turn off, let steam scent the room for 10 more minutes; "
    "strain and discard, never leave unattended. "
    "Scent: warm espresso softened by vanilla, brown sugar and a "
    "bright orange-clove lift, like a quiet hotel lobby at breakfast."
)
assert 1 <= len(ENTRY) <= 800, len(ENTRY)
assert ENTRY.strip()
assert "room use only" in ENTRY
assert "never on skin" in ENTRY
assert "never leave unattended" in ENTRY
for banned in ("alcohol", "vodka", "perfume oil", "apply to skin"):
    assert banned not in ENTRY.lower(), banned


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
