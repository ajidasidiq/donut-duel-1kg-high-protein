"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (the file the judge reads). The recipe is held as a
single literal so the output is byte-stable across runs.
"""

import os

RECIPE = """FLUFFY HIGH-PROTEIN DONUTS - 1 KG FLOUR

DOUGH: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 16 g salt, 2 eggs (100 g), 480 ml warm milk (38°C), 2 tsp vanilla, 80 g soft butter.

1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 8 min until smooth.
2. Add butter gradually; knead 7 min more until dough stretches thin. Rest 10 min to relax the gluten.
3. Cover; rise 60-90 min at 28°C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings. Rise 30-40 min until puffy; poke test: springs back slowly.
5. Fry 3-4 at a time at 175°C, 60-75 s a side, until deep golden. Drain on a wire rack.

TOPPINGS: (1) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm. (2) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon; toss warm donuts to coat.

TIPS: Keep oil at 175°C - cooler oil makes greasy donuts; hotter oil browns outside, raw inside. Never over-proof: a dent that stays means rings collapse and soak up oil. Eat same day; reheat 5 min at 150°C to soften."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"recipe is {len(text.strip())} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
