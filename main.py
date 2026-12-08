#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins - make.fun entry.

Writes a single committed 24-hour BTC price call to /output/entry.txt.
Deterministic, standard library only, no network or user input.
"""

import os
import re

# The call: direction + target, one catalyst, exact invalidation.
# Based on live facts checked 2026-12-08 ~08:50 WIB: BTC near $46,820
# after bouncing from a Saturday low near $40,800, extreme fear, and
# heavy US spot BTC ETF outflows the prior week. The single catalyst
# is Wednesday's Fed rate decision, with a quarter-point hike almost
# fully priced, so guidance rather than the hike itself drives flows.
ENTRY = (
    "BTC will close tomorrow above $49,500 as Wednesday's fully-priced "
    "Fed rate hike triggers short-covering after extreme-fear "
    "capitulation and washed-out ETF outflows; a 1-hour close below "
    "$45,850 invalidates this call."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def sentence_count(text):
    """Count sentence-ending punctuation marks."""
    return len(re.findall(r"[.!?]", text))


def prices(text):
    """Extract every whole-dollar price mentioned in the entry."""
    return [int(value.replace(",", "")) for value in re.findall(r"\$([\d,]+)", text)]


def validate(text):
    """Assert the entry satisfies every bounty constraint."""
    assert text == text.strip() and "\n" not in text, "entry must be one clean line"
    assert 1 <= len(text) <= 400, f"length {len(text)} outside 1-400"
    count = sentence_count(text)
    assert 1 <= count <= 2, f"sentence count {count} outside 1-2"
    assert "BTC" in text, "entry must mention BTC"
    found = prices(text)
    assert len(found) >= 2, "entry needs a target price and an invalidation price"
    target, invalidation = found[0], found[-1]
    assert target > invalidation, "bullish target must sit above invalidation"
    assert "invalidates" in text.lower(), "entry must state invalidation"
    hedges = ("might go up or down", "either way", "could go either")
    assert not any(phrase in text.lower() for phrase in hedges), "no hedging both ways"


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {sentence_count(ENTRY)} sentence)")


if __name__ == "__main__":
    main()
