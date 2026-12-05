#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry for @nai-one.

Writes one tight, committed Bitcoin price call to /output/entry.txt:
a single sentence naming direction, level and timeframe, with the read
behind it. Deterministic: the entry text is fixed in this file.
"""

import os

ENTRY = (
    "Bitcoin cracks $41,500 and slides to $40,000 by Monday: the $44,000 "
    "bounce died on ETF outflows, and $3.7B of flushed longs means every "
    "rally gets sold."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
