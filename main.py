"""One Pound, One Perfect Banana Cake.

Writes a classic banana cake recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

RECIPE = """One Pound, One Perfect Banana Cake

Heat oven to 350F (175C). Grease and line a 9x5-inch loaf pan.

Beat 1 lb (454 g) butter with 1 lb (454 g) sugar until pale and fluffy. Beat in 1 lb (454 g) eggs, about 8, then 1 tsp vanilla. Mash 1 lb (454 g) very ripe bananas; stir in.

Whisk 1 lb (454 g) flour with 1 tsp baking soda and 1/2 tsp salt. Fold in, just until no dry flour shows. Scrape into the pan and bake 55-65 minutes, until a skewer in the centre comes out clean.

Cool 15 minutes in the pan, then lift out onto a rack. Slice thick and serve warm.

Variations: 1) Chocolate swirl: fold chocolate chips into half the batter and marble both halves in the pan. 2) Spiced crumble: scatter brown sugar, flour, butter and cinnamon crumbs on top.

Tips: 1) Use black-spotted bananas: ripe starch turned to sugar keeps the crumb moist. 2) Stop folding once the flour disappears, for an even rise and tender crumb. 3) Mash the bananas smooth and rest the batter 5 minutes, so flavour reaches every bite."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
