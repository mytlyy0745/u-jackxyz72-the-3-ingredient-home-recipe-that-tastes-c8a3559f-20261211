#!/usr/bin/env python3
"""Entry for "The 3-Ingredient Home Recipe That Tastes Expensive".

Judged on appetite, specificity and cookability. Three cheap
ingredients, one exact trick (simmer 45 minutes, throw the onion
away), and a transformation the reader can almost taste: tinny canned
tomatoes turned glossy by butter.
"""

import os

RECIPE = (
    "One onion, butter, canned tomatoes: halve the onion, simmer low 45 minutes, "
    "throw the onion away \u2014 butter turns tinny tomatoes into a glossy "
    "trattoria sauce."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS - 2, len(RECIPE)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
