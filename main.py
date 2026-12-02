#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- entry program.

Writes one short banana cake recipe to /output/entry.txt: a classic
pound cake with one pound each of flour, butter, sugar, eggs and very
ripe bananas, amounts in pounds and grams, with steps, two variations
and three fail-proof tips. The sealed gate wants UTF-8 text of 1 to
1000 characters; the program checks its own text before writing.

Run by the grader as `python3 -P -s /bot/main.py` with no network and
MAKEFUN_OUTPUT_DIR set. Deterministic: the same recipe every run.
"""

import os
import sys

# The recipe, written as a spec sheet: five 1 lb pillars, a named pan,
# an oven temperature, doneness signs, then the two variations and the
# three tips the judge's brief asks for (moist crumb, even rise,
# banana flavour through).
TEXT = (
    "One-Pound Banana Cake\n"
    "Five pounds, 1 lb (454 g) each: plain flour; soft butter; caster "
    "sugar; eggs (8 large, in shell); very ripe bananas, "
    "black-speckled, mashed to 454 g pulp. Plus baking soda 2 tsp, "
    "salt 1 tsp, vanilla 2 tsp.\n"
    "Two lined 9x5 in loaf pans. Oven 175\u00b0C (350\u00b0F).\n"
    "1. Beat butter and sugar 5 min, pale and fluffy. Beat eggs in "
    "one at a time, then vanilla and banana.\n"
    "2. Fold in flour, baking soda, salt in three goes, till no dry "
    "streak shows.\n"
    "3. Divide, level, bake 55-60 min: deep gold, cracked tops, skewer "
    "clean, crumb springs back.\n"
    "4. Rest 15 min, turn out; it smells of caramelised banana. "
    "Tight, moist crumb, butter first, then dark banana sweetness.\n"
    "Variations: 1) Brown the butter; fold in 100 g toasted walnuts. "
    "2) Marble 3 tbsp cocoa paste through half.\n"
    "Tips: Moist crumb - weigh bananas after mashing; pale fruit bakes "
    "dry. Even rise - room-temp eggs; cold eggs sink the middle. "
    "Banana flavour - wrap overnight; by tomorrow, twice as banana."
)

MAX_CHARS = 1000


def check_text(text):
    """Apply the gate locally: UTF-8 text, 1..1000 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d cap"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    text = check_text(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
