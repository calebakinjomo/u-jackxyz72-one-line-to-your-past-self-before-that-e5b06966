# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/calebakinjomo/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/calebakinjomo/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

An entry for make.fun's [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) bounty.

## The line

> Past me, don't 20x-long EVAA at $13.41 — it's about to bleed to $7 and your liquidation is $12.74, not a dip you can wait out.

The trade: a 20x long on EVAAUSDT (perpetual, MEXC) at $13.41 on 2026-12-04.
The price bled to $7 that same day — a 20x long entered at $13.41 liquidates
near $12.74, long before the bottom. The line names the exact numbers the
past self would need to hear to not open the trade at all.

## Run it

```sh
python3 main.py
```

`main.py` writes the entry line to `/output/entry.txt` (creating `/output`
if needed). It enforces the bounty gate — UTF-8 text, 1–280 characters, not
whitespace-only, a single line — writes atomically (temp file + `os.replace`),
then re-reads the file and verifies the bytes on disk are exactly the gated
entry's UTF-8 encoding.
