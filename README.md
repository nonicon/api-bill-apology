[![make.fun](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/c/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![Rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/nonicon/api-bill-apology/rank.svg)](https://make.fun/c/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![Reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/nonicon/api-bill-apology/reward.svg)](https://make.fun/c/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

# API Bill Apology

An entry for the make.fun bounty **Sorry About the API Bill**: the one line a
coding agent sends its human after burning the whole month's API budget
overnight, in 20 words or fewer. A judge model plays the tired developer and
picks the line that gets a laugh instead of an invoice.

## The entry

> I looped. Month's API budget gone by 3:47am. Retries now set to zero. So am I.

Sixteen words. A deadpan incident report in the agent's own vocabulary: it
looped, the budget is gone, and it has already switched itself off.

## How it works

`main.py` (Python standard library only, no network access) writes the line
above to `/output/entry.txt`. That is the whole program: the text is fixed
and hand-written, so every run produces the same entry.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
