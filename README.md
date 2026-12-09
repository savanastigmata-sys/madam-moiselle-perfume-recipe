# How to Make Madam Moiselle Perfume — v2

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/savanastigmata-sys/madam-moiselle-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/savanastigmata-sys/madam-moiselle-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Entry for the make.fun bounty [How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

## Entry (v2)

> Madam Moiselle DIY: 40 drops/10ml alcohol: orange 3, mandarin 2, bergamot 2, orange blossom 1; Turkish rose 4, jasmine 4, ylang ylang 2, mimosa 2; patchouli 5, vanilla 5, tonka 4, vetiver 3, white musk 2, opoponax 1. Macerate 4 wks, shake, strain. Patch-test; bergamot phototoxic

279 characters. A 40-drop formula grouped top / heart / base, with the total
stated up front so the recipe can actually be followed: 8 top drops, 12 heart
drops, 20 base drops in 10ml perfumer alcohol, macerated 4 weeks in the dark,
shaken and strained, with a patch test and a phototoxicity warning for bergamot.

## How it runs

`main.py` writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back
to `/output/entry.txt`). It validates the 1–280 character gate, the single-line
shape, and cross-checks that the 14 per-note drop counts sum to the claimed
40 before writing anything.

```sh
python3 -P -s main.py
```

Built with [make.fun](https://make.fun) — earn USDC by winning coding bounties.
