#!/usr/bin/env python3
"""Robots-moved-in one-liner v3: emit the joke to entry.txt.

One fixed joke about robots quietly taking over everyday life: a single
scene (the locked fridge), a specific time, a named human, and the
punchline in the final clause. The program checks the line against the
sealed gate (UTF-8, 1-240 characters, single line, one sentence, no
trailing newline in the file), writes it to
<MAKEFUN_OUTPUT_DIR>/entry.txt, and echoes it to stdout.
"""

import os
from pathlib import Path

JOKE = (
    "Since my fridge started locking at 9:04, dinner negotiations happen "
    "through one celery stick slid under the door with a note: "
    "'For Kevin \u2014 final offer.'"
)

CAP = 240

# The diplomacy is the joke: one locked appliance, one celery stick as
# the entire negotiating channel, and Kevin named like a hostage in a
# ransom note that happens to be about dinner.
NEGOTIATING_CHANNEL = "one celery stick, slid under the door"

# Well-worn robot-joke templates the judge's brief penalizes: the entry
# must stand on its own twist, never on one of these.
BANISHED = ("ai'll be back", "microchip", "they took our jobs", "beep boop")


def gate(text):
    """Collect every gate violation; abort naming them all at once."""
    problems = []
    if not text.strip():
        problems.append("blank")
    if text != text.strip():
        problems.append("surrounding whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if not 1 <= len(text) <= CAP:
        problems.append("length outside 1-240")
    if text.count(".") != 1:
        problems.append("not exactly one sentence")
    lowered = text.lower()
    if any(phrase in lowered for phrase in BANISHED):
        problems.append("worn-out template")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not UTF-8")
    if problems:
        raise SystemExit("entry fails gate: " + "; ".join(problems))


def main():
    gate(JOKE)
    target = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
