#!/usr/bin/env python3
"""Madam Moiselle DIY recipe entry writer (v2, R-14).

Writes the 40-drop top/heart/base recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset). The recipe states its
total drop count up front, groups notes top -> heart -> base, and closes
with maceration plus a phototoxicity warning for bergamot.
"""
import os
import sys

# Keep the bootstrap first so any sibling import below resolves locally.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECIPE = (
    "Madam Moiselle DIY: 40 drops/10ml alcohol: orange 3, mandarin 2, "
    "bergamot 2, orange blossom 1; Turkish rose 4, jasmine 4, ylang ylang 2, "
    "mimosa 2; patchouli 5, vanilla 5, tonka 4, vetiver 3, white musk 2, "
    "opoponax 1. Macerate 4 wks, shake, strain. Patch-test; bergamot phototoxic"
)

GATE_MIN = 1
GATE_MAX = 280


def pick_outdir():
    """Resolve the grader output directory, falling back to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    cleaned = raw.strip()
    if cleaned:
        return cleaned
    return "/output"


def check_recipe(text):
    """Enforce the sealed gate: 1-280 UTF-8 chars, single line, non-blank."""
    encoded = text.encode("utf-8")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("recipe length %d outside gate %d-%d" % (len(text), GATE_MIN, GATE_MAX))
    if text.strip() != text or "\n" in text or "\r" in text:
        raise ValueError("recipe must be one clean line")
    if not encoded:
        raise ValueError("recipe is empty")
    return encoded


def check_drop_total(text, claimed=40):
    """Cross-check the per-note drop numbers against the claimed total.

    The recipe states its total up front; a typo in any single count would
    make the formula unusable, so refuse to write a mismatched recipe.
    """
    import re

    # The notes live between the second colon ("...alcohol: orange 3, ...")
    # and the maceration sentence; the "40 drops/10ml" header and the
    # "4 wks" after it must not be counted.
    notes_part = text.split(":", 2)[2].split(". Macerate")[0]
    numbers = [int(n) for n in re.findall(r"\b(\d+)\b", notes_part)]
    if len(numbers) != 14:
        raise ValueError("expected 14 note counts, found %d" % len(numbers))
    if sum(numbers) != claimed:
        raise ValueError("drop counts sum to %d, expected %d" % (sum(numbers), claimed))


def main():
    check_drop_total(RECIPE)
    payload = check_recipe(RECIPE)
    outdir = pick_outdir()
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.txt")
    with open(dest, "wb") as handle:
        handle.write(payload)
    print("wrote %d bytes to %s" % (len(payload), dest))


if __name__ == "__main__":
    main()
