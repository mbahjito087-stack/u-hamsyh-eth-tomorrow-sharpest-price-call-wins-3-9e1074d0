#!/usr/bin/env python3
"""ETH Tomorrow forecast entry for make.fun.

Writes a single short ETH price forecast to /output/entry.txt.
The forecast is a fixed text: one price call for tomorrow (7 Dec 2026),
the mechanism behind it, and a concrete invalidation level.
"""

import os

ENTRY_TEXT = (
    "ETH closes tomorrow near $1,290. The $3.5B liquidation flush cleared "
    "weak longs, but the tape is not washed out: perp funding is still "
    "positive and longs outnumber shorts 4.3 to 1, so the crowd keeps "
    "paying to stay long into a falling market. Spot ETF outflows have run "
    "14 straight sessions (~$957M since Nov 16), removing the buyer that "
    "used to catch these dips. With thin Sunday liquidity, the path of "
    "least resistance is one more leg down to test the $1,284 floor "
    "beneath the $1,313 low. Wrong if ETH closes above $1,430 \u2014 that "
    "would show real dip buyers, not short-covering, absorbing supply."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_ok(text):
    """Check the sealed scorer's gate plus the entry's own shape rules.

    Sealed gate: UTF-8 text, 1-600 characters, not only whitespace.
    Own shape: the forecast must carry a price call ("$1,290") and a
    checkable invalidation level ("Wrong if ... $1,430"), so a truncated
    or mangled constant can never slip through as a valid entry.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= 600:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if "$1,290" not in text or "Wrong if" not in text or "$1,430" not in text:
        return False
    return True


def main():
    if not gate_ok(ENTRY_TEXT):
        raise SystemExit(
            "gate failed: entry must be 1-600 non-blank UTF-8 characters "
            "(got %d)" % len(ENTRY_TEXT)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
