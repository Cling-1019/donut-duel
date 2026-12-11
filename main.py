"""Donut Duel entry: writes the recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Brioche Donuts with Vanilla-Bean Glaze

Dough: 500 g bread flour, 240 ml whole milk (40°C), 75 g sugar, 7 g instant yeast, 2 eggs, 60 g brown butter (melted, cooled), 8 g fine salt.
Glaze: 180 g icing sugar, 45 ml whole milk, 1 vanilla bean (seeds scraped), pinch of salt.

1. Whisk milk, sugar and yeast; rest 5 min until foamy. 2. Add flour, eggs and salt; knead 8 min until smooth and elastic. 3. Knead in brown butter, 3 min; dough turns soft and tacky. 4. Cover; proof 60 min at 24°C until doubled. 5. Roll 1.5 cm thick; cut twelve 8 cm rings with 3 cm holes. 6. Proof 30 min until puffy and slow to spring back. 7. Fry in neutral oil at 175°C, 60 seconds a side, until deep gold. 8. Drain 2 min on a rack. 9. Whisk glaze until it falls in ribbons; dip the tops, then set 10 min.

Makes 12. Eat within 4 hours, still faintly warm."""


def main():
    # Gate: the recipe must be 1-1000 chars. Fail loudly instead of
    # writing an entry the grader would reject.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, outside the 1-1000 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()
