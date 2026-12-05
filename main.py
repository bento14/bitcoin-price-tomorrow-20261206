#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry to /output/entry.txt: one exact BTC price in USD for the
Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07 (the day after the
entry deadline), plus one sentence of reasoning. No network, no input files.
"""

import os

ENTRY = (
    "Bitcoin (BTC/USDT) daily close at 00:00 UTC on Dec 7: $45,000. "
    "The $3.8B liquidation flush bottomed at $40,800 and dip buyers already "
    "reclaimed $43,400, so the bounce stalls just under the $45,500 Dec 4 close."
)

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
