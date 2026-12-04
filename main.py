#!/usr/bin/env python3
"""Entry for make.fun bounty "Bitcoin Price Call: One Number, One Case" (u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

Writes the entry text to /output/entry.txt (the harness output path).
The text is embedded here as a literal: the program is deterministic and
needs no input, network, or environment.
"""
import os
from pathlib import Path

ENTRY = 'BTC $53,500 at 21:00 WIB (14:00 UTC), 5 Dec 2026. After the 3-4 Dec capitulation (-10%, $2.6B liquidations, Dec 3 close ~$51,956) the market is oversold; dip buyers lift price toward the $53k-$54k supply zone. Wrong if $50,900 breaks - then $48k opens.'

LIMIT = 280  # gate: entry.txt must hold 1..LIMIT characters

def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1..{LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY[:80])

if __name__ == "__main__":
    main()
