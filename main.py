#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call (ronde 3).

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The text is fixed and deterministic: the same bytes
on every run.
"""

import os

ENTRY = (
    # Two checkable claims in one line: a named first (an AI-mined block)
    # and a measurable threshold (10% of hashrate by December) — a reader
    # in 2027 can call either one wrong, which is what makes it bold.
    "In 2027, an AI will mine its first Bitcoin block \u2014 and by December, "
    "AI-run miners will control 10% of Bitcoin's hashrate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
