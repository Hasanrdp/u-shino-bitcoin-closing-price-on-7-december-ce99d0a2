#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

Writes one deterministic line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
and verifies the written bytes against the pinned hash and byte count before
printing anything, so a changed output is caught on every run.

Levels behind the call (Binance BTC/USDT daily): 2 Dec high $60,749.56,
5 Dec low $40,842.81; the 23.6% Fibonacci retracement of that drop is
$45,540.80, rounded to $45,541, where the broken $45,500 level turns into
resistance.
"""
import hashlib
import os
import sys

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $45,541. The bounce off the $40,843 crash "
    "low stalls at the 23.6% Fibonacci retracement of the $60,750-to-$40,843 "
    "drop, right where the broken $45,500 level turns into resistance."
)

EXPECTED_SHA256 = "ea5712b0a104325624072601103a29f7eec7b44a68036e596a21b185c17936f5"
EXPECTED_BYTES = 208


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: {len(data)} != {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} chars to {path}")
    print(ENTRY_TEXT)
    print(digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
