#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note

Snoozed nine times, so it legally became a suggestion.
"""
import os

TEXT = 'To whom it may concern: he snoozed me nine times, so I legally became a suggestion. — The Alarm Clock'
assert len(TEXT) + 1 <= 200


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
