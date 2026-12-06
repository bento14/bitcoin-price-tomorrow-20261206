#!/usr/bin/env python3
"""Bitcoin Price Tomorrow v2 — one-number BTC call.

Produces the entry for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026: one exact price plus one sentence of reasoning, written
to /output/entry.txt. Fully deterministic — no network, no input files,
no third-party dependencies.
"""
import os
import sys

# --- Entry text, assembled from named parts -------------------------------

CALL = "Bitcoin closes at $45,120 on Binance at 00:00 UTC on 7 December."
SETUP = "Buyers defended the $40,833 Saturday low and reclaimed $44,000,"
THESIS = "so the oversold bounce extends to just under the $45,275 overnight high."

EXPECTED_LENGTH = 201
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Join the call, setup and thesis into the single entry line."""
    return " ".join([CALL, SETUP, THESIS])


def gate_check(entry: str) -> None:
    """Refuse to write anything that is not exactly the reviewed entry."""
    if len(entry) != EXPECTED_LENGTH:
        sys.exit(f"entry length {len(entry)} != {EXPECTED_LENGTH}")
    if not entry.startswith("Bitcoin closes at $45,120"):
        sys.exit("entry does not start with the reviewed call")
    if entry.count(".") != 2:
        sys.exit("entry must be exactly two sentences")


def write_entry(path: str = OUTPUT_PATH) -> str:
    entry = build_entry()
    gate_check(entry)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    return entry


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
