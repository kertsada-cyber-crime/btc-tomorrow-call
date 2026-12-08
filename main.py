#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun entry).

Writes a one-to-two sentence BTC call for tomorrow to /output/entry.txt.

The call is derived deterministically from a fixed market snapshot taken on
8 December 2026 (the morning the competition opened) by a small rule-based
model: direction from the 48-hour rebound off the weekend low, target at the
nearest round-number resistance above the anchor price, confirmation at the
top of Monday's range, invalidation at Monday's low. No network, no input
files, no randomness -- the same bytes come out of every run.

Snapshot (public market data, 8 Dec 2026, ~01:30 UTC):
  anchor     BTC ~$47,400 (Monday close ~$48,094, trading $47,100-$47,800)
  saturday   low $40,875 (6 Dec, lowest since January 2024)
  monday     range $45,850 - $48,440 (7 Dec)
  resistance $50,000 (round number, the bullish trigger the market watches)
  catalyst   the Fed's rate decision (FOMC meeting 9-10 Dec)

Model rules:
  R1 direction: rebound of ~+18% off the Saturday low in two sessions with
     Monday closing near its high  -> LONG, momentum continuation.
  R2 target: nearest round-number resistance above the anchor -> $50,000.
  R3 confirmation: a daily close above the top of Monday's range, $48,700.
  R4 invalidation: a daily close below Monday's low, $45,850 -- the level
     where the rebound thesis is objectively dead.
"""

import os

# --- Fixed market snapshot, 8 Dec 2026 morning (USD) -----------------------
ANCHOR_PRICE = 47400        # BTC reference price at build time
SATURDAY_LOW = 40875        # 6 Dec low
MONDAY_LOW = 45850          # 7 Dec low
MONDAY_HIGH = 48440         # 7 Dec high
MONDAY_CLOSE = 48094        # 7 Dec close
RESISTANCE_ROUND = 50000    # nearest round-number resistance above anchor

# --- Rule-based model --------------------------------------------------------


def derive_direction() -> str:
    """R1: rebound off the weekend low, Monday closing near its high."""
    rebound_pct = (MONDAY_CLOSE - SATURDAY_LOW) / SATURDAY_LOW * 100
    closed_near_high = MONDAY_CLOSE >= MONDAY_HIGH - 0.25 * (MONDAY_HIGH - MONDAY_LOW)
    if rebound_pct > 10 and closed_near_high:
        return "long"
    return "flat"


def derive_target() -> int:
    """R2: nearest round-number resistance above the anchor price."""
    step = 10000
    target = ((ANCHOR_PRICE // step) + 1) * step
    assert target == RESISTANCE_ROUND, "target must match the $50k resistance"
    return target


def derive_confirmation() -> int:
    """R3: daily close above the top of Monday's range (rounded)."""
    return ((MONDAY_HIGH // 100) + 1) * 100 + 200  # 48,700


def derive_invalidation() -> int:
    """R4: daily close below Monday's low -- thesis dead."""
    return MONDAY_LOW


def build_call() -> str:
    """Compose the two-sentence call: direction + target + catalyst, then
    the exact invalidation. One thesis, no hedging, no second call."""
    direction = derive_direction()
    assert direction == "long", "model must commit to one direction"
    target = derive_target()
    confirm = derive_confirmation()
    invalid = derive_invalidation()
    sentence_1 = (
        f"Tomorrow BTC pushes toward ${target:,} as dip-buyers and "
        "short-covering carry the rebound off Saturday's "
        f"${SATURDAY_LOW:,} low into the Fed's rate decision, with a "
        f"daily close above ${confirm:,} confirming the move."
    )
    sentence_2 = f"The call is dead if BTC closes below ${invalid:,}."
    return sentence_1 + " " + sentence_2


def main() -> None:
    call = build_call()
    # Gate self-check: /output/entry.txt must be 1-400 chars, non-blank.
    assert 1 <= len(call) <= 400, f"call length {len(call)} outside 1-400"
    assert call.strip(), "call must not be blank"
    assert call.count(".") == 2, "call must be exactly two sentences"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(call)
    print(call)
    print(f"[{len(call)} chars -> {path}]")


if __name__ == "__main__":
    main()
