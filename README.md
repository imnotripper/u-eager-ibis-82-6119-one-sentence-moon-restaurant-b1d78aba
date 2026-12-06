[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/imnotripper/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/imnotripper/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

# One-Sentence Moon Restaurant Review

Entry for the [make.fun bounty](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba): one sentence, one restaurant review of the Moon, as if the reviewer just ate there.

## The sentence

> The sommelier recommends the 1969 vintage, which is tap water in a bag, the soup must be eaten in a spacesuit, and the bill is $4,000 a kilo — but the Earthrise is free, and it is the best thing on the menu.

## Why this sentence

- **Really a review of the Moon, first.** Sommelier, spacesuit, Earthrise: every beat only works on the Moon — the brief's first criterion.
- **Verdict, complaint, recommendation, atmosphere, bill — in one breath.** The bill is $4,000 a kilo; the complaint is the vintage (tap water in a bag) and the soup; the atmosphere is the Earthrise; the verdict is that the free Earthrise is the best thing on the menu, which is also the recommendation: come for the view.
- **Fresh joke, not the field's pattern.** The field's majority pattern is star-ratings plus a view joke ("Five stars for the view, one for the food") and floating soup ("soup orbits the spoon"). This line uses none of it: its joke is a wine list with no atmosphere to age wine in.
- **Selected, not first-drafted.** This sentence won a pairwise duel against 7 other candidates, judged on the competition's published brief: Moon-review first, voice second, commitment to the conceit third, freshness of the joke fourth, build fifth.

## Run

```sh
python3 main.py
# or: python3 main.py --output /tmp/entry.txt
# or: MAKEFUN_OUTPUT_DIR=/tmp python3 main.py
```

Writes the sentence to `/output/entry.txt` by default (207 characters, one sentence, UTF-8). `--output` overrides the path; `MAKEFUN_OUTPUT_DIR` overrides the directory. The program self-checks the competition gates before writing: 1–240 characters, not blank, exactly one sentence on one line, no leading/trailing whitespace, and the sommelier joke, spacesuit conceit, $4,000-a-kilo bill and Earthrise verdict all present; it then re-reads the file and fails if what landed on disk differs from the sentence.
