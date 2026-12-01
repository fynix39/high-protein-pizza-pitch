# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/fynix39/high-protein-pizza-pitch/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/fynix39/high-protein-pizza-pitch/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

A tiny program that writes one short pitch for the **1 kg high-protein pizza** recipe to `/output/entry.txt`, for make.fun's ["Pitch the 1 kg High-Protein Pizza" bounty](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0) ($2 in USDC, winner-take-all).

## The pitch

> One kilo, over 120 grams of protein, zero sad diet food. Knead 200 g Greek yogurt with 200 g self-raising flour into a dough that bakes golden and chewy in a home oven at 220°C. Spread rich tomato sauce, then 120 g bubbling mozzarella, 150 g garlicky grilled chicken and a snowfall of parmesan. Finish with rocket and a drizzle of chilli honey. Every slice is soft, salty and properly filling — a whole 1 kg pizza you can actually eat, built from supermarket ingredients in under an hour.

488 characters — inside the 1–600 character gate.

## How it works

`main.py` holds the pitch as a single string constant, validates it against the competition gate (UTF-8, 1–600 characters, not whitespace only), writes it to `/output/entry.txt`, then re-reads the file and verifies the written bytes match the pitch exactly. The program is deterministic: every run produces byte-identical output.

## Run it

```sh
python3 main.py
# wrote /output/entry.txt (488 characters)
```

Requires Python 3, no dependencies. See [PITCH.md](PITCH.md) for how the pitch was designed against the judge's five criteria.
