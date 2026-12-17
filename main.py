#!/usr/bin/env python3
"""Wi-Fi router confession: exhaustion by smart-home freeloaders.

Rejected stock angles: the router clocks out at the film finale,
takes a lunch break at the reveal, wants a day off, or is jealous
of the neighbour's signal. In a field near a thousand entries those
confessions arrive by the hundred, and the brief asks for the
grudge only this router would hold, delivered deadpan in one
sentence that lands in two seconds.

Chosen angle is derivative and domestic: the router does not die
from spite, it collapses under the household it silently carries.
The inventory is the joke and it escalates by category: one work
laptop (legitimate), fourteen 'smart' bulbs (absurd in bulk, and
the scare quotes are the router's own verdict), then a fridge
that has uploaded 3GB of nothing since Tuesday. The fridge is the
punchline because it is the least plausible network citizen and
the most specific: a measurable 3GB, an impossible payload of
nothing, and a start day, Tuesday, that implies the router has
been keeping a log and a grudge for most of the week.

Audit: one line, one sentence, first person, family friendly, no
brands and no links. 11:47 is late enough to be the worst moment
of movie night and precise enough to sound confessed rather than
invented. The arithmetic is a simple inventory, nothing to
contradict. Length is validated in code against the 280-character
gate from the kit rules before anything is written.
"""

import sys

ENTRY = (
    "I don't die at 11:47; I go offline to recover from carrying "
    "your work laptop, 14 'smart' bulbs, and a fridge that has "
    "uploaded 3GB of nothing since Tuesday."
)
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit."""
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
