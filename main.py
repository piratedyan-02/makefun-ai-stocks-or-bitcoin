#!/usr/bin/env python3
"""Entry for make.fun bounty "AI Stocks or Bitcoin: One Line, One Year Out" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'Bitcoin will beat AI stocks over the next 12 months: AI profits must justify sky-high prices, but Bitcoin only needs scarce supply meeting relentless new demand.'
def main():
    assert 1 <= len(TEXT) <= 180
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
