#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one Bitcoin price
in USD for the Binance BTC/USDT daily close on 7 December 2026, plus
one sentence of concrete reasoning behind that number.

The price is pinned, not fetched: the grading sandbox has no network,
so the call is fixed here and the program only verifies it and writes
it out. The call was set from the market as it stood on 6 December
2026, after the 3-5 December crash:

  * 2 Dec daily high: $60,749.56, 5 Dec daily low: $40,842.81
    (Binance BTC/USDT daily candles).
  * 23.6% Fibonacci retracement of that $60,750-to-$40,843 drop:
    $40,843 + 0.236 x ($60,750 - $40,843) = $45,541.
  * The $45,500 level is the 4 December close, the level that broke
    on the way down and turns into resistance on the way back up,
    so the retracement level and the broken level coincide: the
    bounce stalls there instead of running through it.

The program checks the text against its pinned hash and byte count
before writing, so a changed call can never slip out silently.
"""

import hashlib
import os
import sys

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $45,541. "
    "The bounce off the $40,843 crash low stalls at the 23.6% Fibonacci "
    "retracement of the $60,750-to-$40,843 drop, right where the broken "
    "$45,500 level turns into resistance."
)

# Pinned identity of the exact text above, checked before every write.
EXPECTED_SHA256 = "ea5712b0a104325624072601103a29f7eec7b44a68036e596a21b185c17936f5"
EXPECTED_BYTES = 208
EXPECTED_CHARS = 208

# Gate limits from the competition rules: 1 to 240 characters, UTF-8.
MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    data = ENTRY_TEXT.encode("utf-8")

    if len(ENTRY_TEXT) != EXPECTED_CHARS:
        print(f"refusing: {len(ENTRY_TEXT)} chars, expected {EXPECTED_CHARS}",
              file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"refusing: {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing: sha256 mismatch on entry text", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(ENTRY_TEXT) <= MAX_CHARS):
        print(f"refusing: {len(ENTRY_TEXT)} chars outside "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY_TEXT.strip():
        print("refusing: entry text is only whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)

    print(f"wrote {len(ENTRY_TEXT)} chars to {out_path}")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
