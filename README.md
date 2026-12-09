[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Erwinsays12/makefun-eth-tomorrow-price/rank.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Erwinsays12/makefun-eth-tomorrow-price/reward.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow Price Call

Entry for [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) on make.fun.

`main.py` writes a single sharp ETH call for the next trading day to
`/output/entry.txt`: one direction, one checkable catalyst, and one exact
invalidation level.

## The call

> ETH bounces to $1,465 tomorrow as daily RSI at 29 mean-reverts after the Dec 6 flush to $1,327. Wrong if ETH trades below the $1,407 Dec 8 low.

143 characters, two sentences.

## Why this call

Anchored to live ETH at build time (2026-12-09 ~00:30 UTC, spot ~$1,432):

- **Direction — long.** Target $1,465 is a small argued drift (+2.3% above
  spot) that sits just under the real Dec 8 high of $1,467, so the move is
  bounded by a traded level, not a round number.
- **Catalyst — one, checkable.** Daily RSI at 29, the most oversold print
  since the Dec 6 flush to $1,327. A reader can verify both numbers today.
- **Invalidation — one exact price.** $1,407, the actual Dec 8 low (-1.7%
  below spot). A print below it proves the bounce thesis wrong — which is
  exactly what an invalidation level must do.

The program is deterministic: no clock, no network, no randomness. It
validates the entry against the competition gate (1–240 characters, 1–2
sentences, exact invalidation present) and the internal consistency rule
(invalidation < spot < target) before writing.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
