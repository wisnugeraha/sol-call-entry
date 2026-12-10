#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (11 Dec 2026) plus the single catalyst behind it.

The call: SOL closes at $58.40 on Dec 11. The catalyst is Solana's
epoch-boundary unstake unlock: SOL unstaked during the month-long
selloff (SOL -26% over the past month) becomes liquid at the epoch
boundary, and that fresh supply is sold into thin bids below $60.
No network access; the call is a fixed, deliberate judgement.
"""

import os

os.umask(0o022)

LEVEL = "$58.40"
DAY = "Dec 11"
CATALYST = (
    "the epoch-boundary unstake unlock frees SOL unstaked during "
    "the selloff, and that fresh supply hits thin bids below $60"
)

SENTENCE = f"SOL closes at {LEVEL} on {DAY} as {CATALYST}."


def main() -> None:
    sentence = SENTENCE.strip()
    # Gate: one sentence, 1-160 UTF-8 characters. The decimal point in
    # the price level (e.g. $58.40) is not a sentence break, so strip
    # the level before counting terminal punctuation.
    probe = sentence.replace(LEVEL, "")
    assert probe.count(".") == 1 and probe.endswith("."), "must be one sentence"
    assert "\n" not in sentence, "must be a single line"
    assert 1 <= len(sentence.encode("utf-8")) <= 160, "sentence out of gate bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(sentence)


if __name__ == "__main__":
    main()
