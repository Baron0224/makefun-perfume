#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

The recipe is an original "inspired by" recreation built from the
perfume's public notes: a bright citrus top, a floral heart and a
warm musky base, blended as drops of fragrance oil in perfumer's
alcohol and left to macerate. Standard library only; the output is
fully deterministic.

The entry must pass the competition gate: UTF-8 text of 1 to 280
characters, not only whitespace. The text below is 278 characters.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "Madam Moiselle: 30ml perfumer's alcohol, drops: top bergamot 6, "
    "orange 5, mandarin 4, orange blossom 3; heart Turkish rose 5, "
    "jasmine 4, ylang-ylang 3, mimosa 2; base patchouli 3, vanilla 3, "
    "white musk 2, vetiver 2, tonka 1, opoponax 1. Macerate 4 weeks. "
    "Patch-test; never neat."
)


def main():
    """Write ENTRY to /output/entry.txt with the required permissions."""
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(ENTRY))
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as handle:
        if handle.read() != ENTRY:
            raise ValueError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
