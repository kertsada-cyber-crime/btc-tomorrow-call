# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/kertsada-cyber-crime/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/kertsada-cyber-crime/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## About

Entry for the [make.fun](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
competition **BTC Tomorrow: Sharpest Price Call Wins** — a program that writes
a one-to-two sentence BTC call for tomorrow: direction, key catalyst, and an
exact invalidation level.

## The call

> Tomorrow BTC pushes toward $50,000 as dip-buyers and short-covering carry
> the rebound off Saturday's $40,875 low into the Fed's rate decision, with a
> daily close above $48,700 confirming the move. The call is dead if BTC
> closes below $45,850.

## How it works

`main.py` (Python 3, stdlib only, no network, no input files) derives the call
deterministically from a fixed market snapshot taken on the morning of
8 December 2026 by four rules:

1. **Direction** — LONG: BTC rebounded ~18% off Saturday's $40,875 low in two
   sessions and Monday closed near its high, so momentum continuation wins.
2. **Target** — $50,000: the nearest round-number resistance above the anchor
   price (~$47,400).
3. **Confirmation** — a daily close above $48,700, the top of Monday's range.
4. **Invalidation** — a daily close below $45,850, Monday's low: the level
   where the rebound thesis is objectively dead.

The same bytes come out of every run.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
