"""Daily Solana Research Formula entry generator (stdlib only).

Writes the entry text to /output/entry.txt and nowhere else.
Entry verified at 591 characters (gate: 1-600).
"""

import os

ENTRY = """Daily Solana Research Formula — run 07:00 UTC.
1. Pull: Birdeye price + 24h volume, Helius tx count + new-token mints, Santiment social volume, Dune TVL.
2. Score: 0.4·|24h Δprice| + 0.3·volume z-score + 0.2·new-address growth + 0.1·sentiment delta; flag ≥7.
3. Filter: ignore moves <2% or volume <$5M; require ≥2 independent signals.
4. Alert: Telegram bot, one per token per 6h, dedupe by token+signal hash; quiet 02:00–06:00 UTC unless SOL ±8%.
5. Log alerts to SQLite; review weekly and retune thresholds.
On quiet days the same loop runs; no signal means no alert — silence is a result."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
