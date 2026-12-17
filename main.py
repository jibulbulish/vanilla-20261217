# SPDX-License-Identifier: MIT
"""Luxury Vanilla Coffee Room Scent: recipe, at most 800 characters.

Angle: a stovetop simmer pot, kitchen ingredients only, no skin
application and no flammable solvents; the coffee keeps the vanilla
from turning sickly sweet.
"""
import os
from pathlib import Path

TEXT = """VANILLA-COFFEE ROOM SCENT (simmer pot, about 2 hours)
You need: 750 ml water, 2 tbsp whole coffee beans lightly crushed (or 1 tbsp ground coffee), 1 tsp vanilla extract or half a split vanilla pod, 1 cinnamon stick, 2 strips of orange peel, 1 tsp brown sugar.
1. Put everything in a small saucepan and bring just to a gentle simmer, never a rolling boil.
2. Turn to the lowest heat. Top up with hot water every 30 minutes so it never dries out.
3. For a stronger scent, crush the beans fresh and add a second teaspoon of vanilla after one hour.
The scent: warm vanilla first, then roasted coffee and a whisper of orange, like a grand hotel lobby beside a tiny cafe. Room scent only; do not apply to skin."""


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
