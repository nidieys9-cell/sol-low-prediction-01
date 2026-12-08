#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — entry program.

Writes one fixed prediction line to /output/entry.txt (UTF-8, 1-180
characters, a single line, no trailing newline). The line names one
exact lowest SOL price for the next 24 hours and a short reason
grounded in the market as of 2026-12-08: SOL near $59.85 after a ~17%
weekly slide, already below $60 and the $58.68 low, with the Dec 6 low
of $56.49 the next level for a stop sweep in the security selloff.

Deterministic: no network, no randomness, no clock, and nothing read
from outside this program, so every run writes byte-identical output.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes to <path> instead (local check)
"""

import sys
from pathlib import Path

LINE = "SOL $54.90 — the security selloff sweeps stops below the Dec 6 low of $56.49 after a 17% weekly drop."


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
