#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single one-line excuse to /output/entry.txt.
Output is exactly 115 characters, with no trailing newline.
No dependencies, stdlib only.
"""

import os

EXCUSE = "I deployed on Friday because the calendar promised it was a good day, and the database agreed \u2014 by deleting itself."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
