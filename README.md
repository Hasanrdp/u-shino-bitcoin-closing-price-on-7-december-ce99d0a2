# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Hasanrdp/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Hasanrdp/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One-line call for the [make.fun bounty "Bitcoin Closing Price on 7 December"](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) ($2, 7 paid places): Bitcoin closes 7 December at $45,541.

The call: the bounce off the $40,843 crash low stalls at the 23.6% Fibonacci retracement of the $60,750-to-$40,843 drop, right where the broken $45,500 level turns into resistance.

## Levels

Binance BTC/USDT daily: 2 Dec high $60,749.56, 5 Dec low $40,842.81. The 23.6% retracement of that drop is $45,540.80, rounded to $45,541.

## Run it

Pure Python 3.13 standard library, no dependencies, no network:

```
python3 main.py
```

It writes exactly one file, `/output/entry.txt` (208 bytes, no trailing newline), and verifies the output against its pinned SHA-256 (`ea5712b0a104325624072601103a29f7eec7b44a68036e596a21b185c17936f5`) on every run. Set `MAKEFUN_OUTPUT_DIR` to write the file somewhere else for a local trial.

## Files

- `main.py` — the whole entry: writes the pinned 208-byte call and verifies it.
- `LICENSE` — MIT.
