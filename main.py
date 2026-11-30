"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe (989 chars) to /output/entry.txt.
Stdlib only, no network, no clock, no randomness.
"""

import os

# The recipe is built from its six sections, one string per section, joined
# in order. Keeping the sections separate makes the recipe's structure
# visible in the code instead of hiding it in one big literal.
TITLE = "Golden Pillow Donuts — 1 kg High-Protein Flour"
MIX = (
    "Mix: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, "
    "12 g salt, 4 eggs (200 g), 400 ml warm milk (40°C), 100 g soft butter."
)
KNEAD = "Knead 12 minutes until smooth and elastic — the dough should pass the windowpane test. Rest 10 minutes, then proof 60–90 minutes somewhere warm until doubled."
ROLL = (
    "Roll to 1.5 cm thick, cut rings, and proof again 30–40 minutes until "
    "puffy. Fry in oil at 170–175°C for 60–90 seconds per side until deep "
    "golden. Drain on a wire rack, never on paper, so the crust stays crisp."
)
TOPPINGS = "Toppings: (1) Vanilla glaze — 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip while warm. (2) Cinnamon sugar — toss hot donuts in 100 g sugar mixed with 2 tsp cinnamon."
TIPS = (
    "Three fail-proof tips: keep the oil at 170–175°C — cooler oil soaks in "
    "and makes greasy donuts. Do not over-proof; rings that collapse when "
    "lifted are past their peak. Let the strong flour rest after kneading so "
    "the gluten relaxes and the donuts stay soft, not chewy."
)

ENTRY = "\n".join([TITLE, MIX, KNEAD, ROLL, TOPPINGS, TIPS])

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
