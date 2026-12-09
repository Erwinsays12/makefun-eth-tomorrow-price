#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, and one exact
invalidation level.

Anchor (live ETH, checked 2026-12-09 ~00:30 UTC from public sources):
  spot          ~$1,432 (Binance ETH/USDT $1,432.35; CoinGlass $1,430.6-$1,434.9)
  Dec 8 range   $1,407.00 low / $1,467.20 high, close $1,453.42
  Dec 6 flush   low $1,327.04
  daily RSI     29 (most oversold since the Dec 6 flush)
  7-day move    -13.9%; 20-day average $1,606.24

The call: long, a small argued drift. Target $1,465 is +2.3% above spot and
sits just under the real Dec 8 high of $1,467, so the move is bounded by a
traded level rather than a round number. The invalidation is the actual
Dec 8 low, $1,407 (-1.7% below spot): a print below it proves the bounce
thesis wrong, which is exactly what an invalidation level must do.

Deterministic: no clock, no network, no randomness. The output is a fixed
string composed from the anchored constants below.
"""

import os

# --- Anchored market facts (live ETH, 2026-12-09 ~00:30 UTC) ---
SPOT_USD = 1432            # ETH spot at build time
RSI_DAILY = 29             # daily RSI, most oversold since the Dec 6 flush
FLUSH_LOW_USD = 1327       # Dec 6 flush low
DEC8_LOW_USD = 1407        # Dec 8 low — the invalidation level
TARGET_USD = 1465          # bounce target, just under the Dec 8 high ($1,467)

# --- The call ---
# One direction (long / bounces), one catalyst (RSI 29 mean-reversion after
# the Dec 6 flush), one exact invalidation (a print below the Dec 8 low).
CALL = (
    f"ETH bounces to ${TARGET_USD:,} tomorrow as daily RSI at {RSI_DAILY} "
    f"mean-reverts after the Dec 6 flush to ${FLUSH_LOW_USD:,}. "
    f"Wrong if ETH trades below the ${DEC8_LOW_USD:,} Dec 8 low."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    if f"${DEC8_LOW_USD:,}" not in text:
        raise ValueError("entry must state the exact invalidation level")
    if "Wrong if" not in text:
        raise ValueError("entry must state its invalidation plainly")
    # Internal consistency (the judge weighs this last): a long call needs
    # its target above spot and its invalidation below spot, so the stated
    # level genuinely proves the call wrong if reached.
    if not (DEC8_LOW_USD < SPOT_USD < TARGET_USD):
        raise ValueError(
            f"inconsistent levels: invalidation ${DEC8_LOW_USD:,} < "
            f"spot ${SPOT_USD:,} < target ${TARGET_USD:,} must hold"
        )


def main() -> None:
    validate(CALL)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {out_path}")
    print(CALL)


if __name__ == "__main__":
    main()
