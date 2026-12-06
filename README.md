[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Hasanrdp/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Hasanrdp/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

# Bitcoin Closing Price on 7 December

Entry for [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) on make.fun.

## The call

> Bitcoin closes 7 December at $45,541. The bounce off the $40,843 crash low stalls at the 23.6% Fibonacci retracement of the $60,750-to-$40,843 drop, right where the broken $45,500 level turns into resistance.

One exact price, one sentence of reasoning — nothing else.

## Why $45,541

Bitcoin crashed 3–5 December 2026: from a 2 December high of $60,750
down to a 5 December low of $40,843, a drop of almost a third in three
days, with the 4 December close at $45,500. The 23.6% Fibonacci
retracement of that $60,750-to-$40,843 leg lands at $45,541 — almost
exactly on the broken $45,500 level. Two independent levels point at
the same price: the retracement and the old support turned resistance.
So the bounce off the $40,843 low stalls there instead of running
through it, and the 7 December daily close prints $45,541.

## How it runs

`main.py` (Python 3, standard library only) writes the text above to
`/output/entry.txt`. The grading sandbox has no network, so the price
is pinned in the program rather than fetched. Before writing, the
program checks the text against its pinned SHA-256 and byte count
(208 bytes, 208 characters — inside the gate's 1–240 character limit),
and refuses to write if anything changed.

Run it locally:

```sh
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim
