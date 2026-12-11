#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line -- exactly three ingredients and the one small
trick that makes it taste like fine dining -- to /output/entry.txt.
Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os

LINE = (
    "Toss hot spaghetti in nutty browned butter and a snowfall of "
    "parmesan, then rest it one minute - silky, salty, tastes like "
    "a $30 restaurant plate."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
