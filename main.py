#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. One line, no lists, no hedges.
"""

import os

# The entry: one dated first, one concrete mechanism, one second-order twist.
# May 2027 — the first merger negotiated entirely by AI agents closes in
# stablecoins, and the humans who used to paper such deals find out last,
# from the chain itself. Ending tightened in revision 2: "find out" lands
# harder than "read about it" and keeps the line short and sharp.
ENTRY = (
    "In May 2027, the first merger negotiated entirely by AI agents will "
    "close in stablecoins \u2014 and the lawyers will find out from the "
    "blockchain."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
