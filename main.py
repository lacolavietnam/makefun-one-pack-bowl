#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - a make.fun program/v1 entry.

Writes the recipe text to /output/entry.txt and echoes it to stdout.
The recipe below is the whole entry: one pack of instant noodles turned
into a peanut-miso tantan-style bowl.
"""
import os
import sys

ENTRY = """TANTAN PEANUT-MISO BOWL, 1 PACK
Boost: 1 tsp lard, 1 tsp tomato paste, 1/2 sachet seasoning, 1 Tbsp peanut butter, 1 tsp miso, 1 tsp rice vinegar. Protein: 80 g minced pork. Veg: 100 g bok choy, 2 spring onions. Egg: 1. Top: 1 tsp chili crisp, 1 tsp sesame, 1 lime wedge.
1. Boil egg 6 min 30 s; chill, peel, halve.
2. Medium heat: fry paste + seasoning in lard 30 s till dark. Pork in; high heat, brown 3 min.
3. Add 500 ml water; boil. Whisk peanut butter + miso smooth in a ladle of broth; stir in.
4. Noodles 2 min (1 under pack time); bok choy last 60 s.
5. Off heat: vinegar in. Add egg, pork, toppings; squeeze lime over.
Variations: (1) Fire: +1/2 tsp Sichuan pepper at step 2, double chili crisp, black vinegar not lime. (2) Coconut: swap 200 ml water for coconut milk, +1 tsp curry powder at step 2.
Tips: (1) Undercook 1 min; noodles finish in broth, springy, not soggy. (2) Temper paste in hot water first or it clumps. (3) Acid last, off boil, stays bright; taste first: miso is salty."""


def check_gate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate.

    The gate takes UTF-8 text of 1 to 1000 characters, not only white
    space; an invalid entry is never judged, so refuse to write one.
    """
    n = len(text)
    if not 1 <= n <= 1000 or not text.strip():
        raise SystemExit(f"entry fails the gate: {n} characters")


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
