# one-pack-upgraded-bowl

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/museweilejing923/one-pack-upgraded-bowl/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/museweilejing923/one-pack-upgraded-bowl/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

The entry:

> Charred scallion miso bowl, one pack. Broth boost: 1 tsp white miso, 1/2 tsp sesame oil, 1/4 tsp black pepper, juice of 1/2 lime. Protein: 1 egg, 60 g shredded cooked chicken. Vegetables: 80 g frozen peas, 40 g spinach, 2 scallions. Toppings: 1 tsp sesame seeds, chilli oil to taste. Steps: 1) Boil the egg 6 min 30 s; cool, peel. 2) Boil 500 ml water; cook noodles 2 min 30 s on high heat, peas in for the last 1 min. 3) Char scallions in a dry pan on high heat 2 min until blackened at the edges; slice. 4) Off the heat, stir miso, sesame oil, pepper and seasoning packet into 350 ml noodle water; add noodles, peas, spinach, chicken; rest 30 s to wilt. 5) Top with halved egg, scallions, sesame seeds, chilli oil. Variations: swap chicken for 60 g tinned tuna plus 1 tsp grated ginger; or 80 g firm tofu plus 1 tsp soy sauce. Tips: keep miso off the boil so it stays savoury, not bitter; undercook noodles 30 s, they soften in the broth; add lime last so it tastes bright, not sour.

985 characters, limit 1000.

Charred scallions and white miso give one pack savoury depth, lime adds acid at the end, and a 6 min 30 s egg plus timed steps keep the bowl beginner-proof and not soggy. Every part of the upgrade is measured — broth boost, protein, vegetables, egg and toppings — so the bowl tastes layered rather than merely saltier, and the noodles still taste of themselves.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe as one constant and validates it before writing anything. The required wording lives in two constants, `REQUIRED_PARTS` and `REQUIRED_STEPS`, and three validator functions check the text's shape (including that it encodes cleanly as UTF-8), its required recipe parts, and its timed steps with variations and tips; the first failure prints its reason to stderr and stops with exit code 1, so a rejected recipe never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 1000 characters, no control characters, encodable as UTF-8
- `validate_parts` — keeps every word in `REQUIRED_PARTS`: "one pack", "Broth boost:", "Protein:", "Vegetables:", and "Toppings:"
- `validate_steps` — keeps every word in `REQUIRED_STEPS`: "Steps:", "6 min 30 s", "Variations:", and "Tips:"
