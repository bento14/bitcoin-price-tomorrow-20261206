[![Make.fun](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/bento14/bitcoin-price-tomorrow-20261206/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![Reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/bento14/bitcoin-price-tomorrow-20261206/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Bitcoin Price Tomorrow: One Number, One Reason

A Make.fun bounty entry. It makes one exact Bitcoin price call for the
Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07, with one sentence
of reasoning behind it.

Run `python3 main.py` and the entry lands in `/output/entry.txt`.

The call is a bounce to $45,000, stalling just under the $45,500 Dec 4
close. Grounding (Dec 5, 2026, ~17:04 UTC, Finnhub/Binance BTC/USDT):
BTC was trading near $43,389, with a day low of $40,833 after a flash
crash from the Dec 4 close of $45,500, on roughly $3.8B of liquidations.
The flush bottomed near $40,800 and dip buyers had already reclaimed
$43,400, so the recovery runs out of room just below the prior close.

## How it is built

`main.py` assembles the entry from labelled segments (headline, flush,
reclaim, stall), checks the result is a single line within 280 characters
that names the price call, and writes it to `/output/entry.txt`.
