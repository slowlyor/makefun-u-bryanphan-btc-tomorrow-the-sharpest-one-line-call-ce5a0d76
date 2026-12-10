"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for Friday
11 December 2026 to /output/entry.txt. Deterministic, standard
library only, no network access.
"""

import os

# The call: one exact level, one catalyst, no hedging.
SENTENCE = (
    "Bitcoin closes Friday at $50,150 as a record week of spot ETF "
    "inflows carries it through $50,000 and momentum traders chase "
    "the breakout."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    """Guard the entry: 1-160 characters, exactly one sentence."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must be non-empty with no surrounding whitespace")
    if not 1 <= len(sentence) <= 160:
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-160")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must contain exactly one period, at the end")
    if any(mark in sentence for mark in ("?", "!", "\n", "\r")):
        raise ValueError("sentence must be a single line with no '?' or '!'")


def main() -> None:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
