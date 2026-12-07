#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — reasoned BTC forecast for 25 Dec 2026.

Writes the forecast text to ``entry.txt`` inside the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (``/output``
when the variable is unset). Standard library only; no network, no
input files, no secrets.
"""

import os
from pathlib import Path

# Four paragraphs: the evidence, the flow picture, the falsifier, then
# the call itself last, exactly as the brief asks for.
FORECAST_PARAGRAPHS = [
    "Why: 5 Dec was the climax. BTC printed $40,833, lowest since Jan 2024, "
    "then closed 6 Dec at $47,201. CoinGlass: $4.37bn liquidated 5 Dec, "
    "5th-largest day ever, 85% longs. Glassnode: record $4bn realised "
    "losses 4 Dec. Fear & Greed hit 6/100 on 3 Dec; RSI ~13.",
    "The overhang is finite: US spot ETFs lost $1.80bn that week, but the "
    "10-session $4.18bn outflow streak ended with a $190.2m inflow on "
    "2 Dec, and IBIT's $420.4m outflow on 4 Dec was its largest ever — "
    "forced selling peaks at the bottom. Post-halving issuance is 450 "
    "BTC/day; the $52,900 realised price is the first magnet above.",
    "Wrong if: a daily close below $40,800, or ETF outflows above $500m "
    "3 days running. Either opens $36,000.",
    "Christmas Day 2026 call: Bitcoin $58,500. Range $50,000–$64,000. "
    "Confidence 55%.",
]

ENTRY_TEXT = "\n".join(FORECAST_PARAGRAPHS)


def resolve_output_dir() -> Path:
    """Output directory from the environment, defaulting to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1 to 800 characters.
    if not 1 <= len(ENTRY_TEXT) <= 800:
        raise ValueError(
            f"entry text is {len(ENTRY_TEXT)} characters; must be 1-800"
        )
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
