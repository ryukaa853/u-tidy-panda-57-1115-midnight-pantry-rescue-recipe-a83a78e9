#!/usr/bin/env python3
"""Write the midnight pantry rescue recipe card to the output directory."""

import os
from pathlib import Path

CARD = """MIDNIGHT PEANUT-CHILI NOODLES (serves 1, 10 minutes)
You need: 85g instant ramen or spaghetti; 1 egg; 80g frozen peas; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp chili crisp; 1 tsp vinegar; 1 tsp sugar; 1 small garlic clove, grated (or 1/2 tsp garlic powder).
1. Boil noodles in 750ml water. With 2 minutes left add peas; with 1 minute left crack in the egg, do not stir.
2. Meanwhile whisk peanut butter, soy, chili, vinegar, sugar and garlic in your eating bowl with 3 tbsp hot noodle water until glossy.
3. Drain noodles, peas and egg, saving 120ml of the cooking water. Tip everything into the bowl.
4. Toss for 30 seconds, loosening with saved water 1 tbsp at a time until the sauce clings like satin, never soup.
Pro tip: sauce first, noodles second — the bowl's heat blooms the garlic and chili, and starchy water turns peanut butter silky instead of clumpy. Finish with any crunchy thing: peanuts, fried onions or crushed crisps.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
