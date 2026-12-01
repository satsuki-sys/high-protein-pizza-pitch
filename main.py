#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. The text is fixed: the same bytes on every run.
"""

import os

PITCH = (
    "One kilo of pizza. 116 grams of protein. No compromise anywhere. The "
    "base is 200 g strong flour kneaded with 200 g Greek yogurt - 40 g of "
    "protein before a topping touches it, no yeast, no proving, just a soft "
    "dough that bakes crisp and golden in a home oven. Then 120 g rich "
    "tomato passata, 150 g torn mozzarella that bubbles and browns (33 g "
    "protein), 100 g sliced chicken breast (31 g), and a snowfall of 30 g "
    "Parmesan (11 g). Every slice pulls, every bite tastes like real "
    "pizza, because it is. Roll it out, top it, bake at 220\u00b0C for 15 "
    "minutes. Dinner for two - or one very happy lifter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
