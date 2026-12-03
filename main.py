#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Recipe: "The 9-Minute Fridge-Raid Scramble" -- a one-pan, high-protein
breakfast built entirely from basic-fridge staples (eggs, bread, cheddar,
frozen veg, Greek yogurt). Costs about $2.50 of a $5 budget, takes 9
minutes, and lands roughly 42 g of protein per serving. The entry text is
a fixed string, so both runs produce byte-identical output.
"""

import os

ENTRY = """The 9-Minute Fridge-Raid Scramble
One pan, one plate, no washing-up guilt. About $2.50, 9 minutes, roughly 42 g protein per serving.

INGREDIENTS (1 serving)
- 2 large eggs -- $0.60
- 2 slices bread -- $0.30
- 30 g cheddar, grated -- $0.35
- 1/2 cup frozen mixed veg (peas, sweetcorn, peppers) -- $0.30
- 1 tbsp butter -- $0.10
- 150 g Greek yogurt -- $0.80
- Hot sauce, salt and pepper -- $0.07
TOTAL: $2.52 (well inside the $5 budget)

METHOD
1. Melt the butter in a pan over medium heat. Fry the frozen veg 2 minutes until hot and sizzling.
2. Crack in the eggs, season well, and scramble gently for 2 minutes until just set and glossy.
3. Off the heat, fold in the cheddar; the leftover heat melts it into the eggs.
4. Toast the bread while the eggs rest -- toaster, or the same pan.
5. Pile the scramble onto the toast. Dollop the yogurt on the side, hot sauce on top.

TIPS: Swap the veg for frozen spinach or leftover beans. Stir oats into the yogurt for a second course. Serves 1.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Keep the entry file at mode 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
