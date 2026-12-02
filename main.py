#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun program/v1 entry.

Writes one complete classic banana cake recipe to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic, no network, no third-party dependencies.
"""

import os
from pathlib import Path

RECIPE = """Banana Cake

Heat oven 350F (175C); grease and line a 9x5 loaf pan. Beat 1 lb (454 g) butter and 1 lb (454 g) sugar pale and fluffy, 3 minutes. Beat in 1 lb (454 g) eggs, about 8, one by one. Mash 1 lb (454 g) very ripe bananas, skins black, with 1 tsp vanilla. Fold in 1 lb (454 g) flour, 1 tsp baking soda, 1/2 tsp salt, just combined. Bake 55-65 min until deep golden; a skewer comes out clean. Cool 15 min in pan, then on a rack. Tender, moist crumb; caramelised-banana crust; every bite deep ripe banana.

Variations: 1) Chocolate: fold in 100 g dark-chocolate chunks. 2) Crumble top: rub 50 g flour, 50 g brown sugar, 50 g cold butter, 1 tsp cinnamon; scatter on top.

Tips: 1) Moist crumb: black-skinned bananas only; their sugar keeps the crumb damp, underripe fruit bakes dry. 2) Even rise: cream butter and sugar until pale and fold flour gently; overmixing sinks the loaf. 3) Banana flavour: mash bananas well, rest batter 10 minutes so flavour spreads through."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
