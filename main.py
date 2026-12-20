#!/usr/bin/env python3
"""One line: a Wi-Fi router confesses why it dies every night.

Gate: one line, 1-280 characters, written to /output/entry.txt.
Angle: not a vague grudge and not a staged outage. The router keeps
receipts -- hours of 4K, a counted crowd of connected devices, and one
printer stuck updating -- so the nightly death reads as rationing by
an overworked employee clocking out, delivered deadpan in two seconds.
"""

import os
import sys

ENTRY = (
    "I'm not dying nightly; I'm rationing bandwidth after 14 hours of "
    "4K, 23 connected devices, and one printer that's been updating "
    "since March."
)

MAX_CHARS = 280
# Angles already used by earlier versions / saturated neighbours.
BANNED = ("fake outage", "11:47", "2016", "finally confesses", "fridge")


def validate(entry: str) -> None:
    """Assert the gate limits and that no old angle sneaks back in."""
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert "\n" not in entry and entry.strip() == entry
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, phrase
    # The measurable receipts are the joke; keep all three numbers.
    for token in ("14 hours", "23 connected devices", "since March"):
        assert token in entry, token


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (20 Dec 2026, auto-resubmit): the previous version staged a
# fake outage at a specific time and the neighbouring field is full of
# generic "finally confesses" grudges, so this version changes the
# mechanism entirely -- the router is not confessing a feeling, it is
# presenting an itemised workload (14 hours, 23 devices, one printer
# updating since March) and calling its nightly death rationing. The
# numbers make it specific in the first read, the printer is the absurd
# final receipt, and validate() above asserts none of the old angles
# (fake outage, the old timestamp, the fridge, generic confession
# wording) can reappear if the line is ever edited.
