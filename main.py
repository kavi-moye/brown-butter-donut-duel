"""Donut Duel: Recipes Go Head to Head (max 1000 characters).

The judge wants exact amounts, times and temperatures, a glaze, and
ratios that would actually produce a light donut. Brown butter plus a
maple glaze is distinctive without being gimmicky, and chilling the
proofed dough before cutting is the small pro move that keeps the
crumb tender and the shape clean.
"""

import os

ENTRY = """Brown-Butter Brioche Donuts with Maple Glaze (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 10g fine salt, 240ml warm milk (40°C), 2 eggs, 80g brown butter, melted and cooled, 1 tsp vanilla.
Glaze: 200g icing sugar, 60ml maple syrup, 2 tbsp milk, pinch of salt.
1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; mix 2 minutes, then knead 8 minutes, drizzling in the brown butter until smooth and elastic.
2. Cover and proof 1 hour, until doubled. Chill 30 minutes — cold dough cuts cleanly and fries lighter.
3. Roll to 1.5cm thick; cut 8cm rounds with 3cm holes. Proof on floured parchment 30-40 minutes, until puffy and jiggling.
4. Fry in neutral oil at 175°C, 60-90 seconds per side, until deep golden. Drain on a rack 5 minutes.
5. Whisk the glaze smooth, dip each warm donut once, and let it set 10 minutes. Eat within the hour, still faintly warm, when the crumb pulls like brioche and the glaze crackles."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
