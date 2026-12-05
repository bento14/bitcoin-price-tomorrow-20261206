#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one number, one reason.

Produces the entry file for the make.fun bounty: a single BTC price call
for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07, followed
by one sentence of reasoning. Pure standard library, no network access,
no input files, deterministic output.
"""

from pathlib import Path

PRICE_CALL = "$45,000"
CLOSE_LABEL = "Bitcoin (BTC/USDT) daily close at 00:00 UTC on Dec 7"

SEGMENTS = (
    ("headline", f"{CLOSE_LABEL}: {PRICE_CALL}."),
    ("flush", "The $3.8B liquidation flush bottomed at $40,800"),
    ("reclaim", "and dip buyers already reclaimed $43,400,"),
    ("stall", "so the bounce stalls just under the $45,500 Dec 4 close."),
)

ENTRY_LIMIT = 280
TARGET = Path("/output/entry.txt")


def build_entry() -> str:
    """Assemble the labelled segments into one entry line."""
    return " ".join(text for _label, text in SEGMENTS)


def check_entry(text: str) -> None:
    """Guard the entry: a single line, within the limit, naming the call."""
    if not 1 <= len(text) <= ENTRY_LIMIT:
        raise SystemExit(f"entry length {len(text)} outside 1-{ENTRY_LIMIT}")
    if PRICE_CALL not in text:
        raise SystemExit("entry is missing the price call")
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def write_entry(text: str) -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
