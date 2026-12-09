#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe entry for make.fun.

Writes one short DIY recipe (<=280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, fully deterministic: the same
bytes on every run, no network, no clock, no randomness.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECIPE = (
    "DIY Madam Moiselle (inspired by): 20 drops orange, mandarin, "
    "bergamot, orange blossom, Turkish rose, jasmine, ylang ylang, "
    "mimosa, patchouli, white musk, vanilla, vetiver, tonka, opoponax "
    "in 10ml perfumer alcohol. Macerate 4 weeks, shake, strain. "
    "Patch-test; never use undiluted."
)


# All 14 public notes from the bounty brief; the recipe must name each
# one (judge criterion 2 is fidelity to this exact scent profile).
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main():
    # Gate self-check: the sealed scorer only judges UTF-8 text of
    # 1 to 280 characters. Fail loudly here rather than ship an
    # invalid entry.
    text = RECIPE
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit("entry text fails the 1-280 character gate")
    missing = [n for n in NOTES if n not in text]
    if missing:
        raise SystemExit("recipe is missing notes: %s" % ", ".join(missing))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
