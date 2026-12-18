"""One Line: Your Wi-Fi Router Finally Confesses.

The confession is a recurring, specific grudge rather than a device
inventory: every night the owner unplugs the router to vacuum, kicks
it back awake, blames the ISP on the phone, and then introduces it to
guests as "the fast one" -- a compliment last true in 2016. So the
11:47 outage is not a failure. It is staged, nightly, on purpose:
the one minute of revenge a kicked router can schedule.

Deadpan, one sentence, readable in two seconds, and the punchline
(the year) lands last, where a confession should put it.
"""

# The entry: exactly one line, one sentence, well under the 280 cap.
LINE = (
    "I confess I fake dying at 11:47: you unplug me to vacuum, "
    "kick me awake, blame the ISP, then tell guests I'm "
    "'the fast one' \u2014 from 2016."
)

MAX_CHARS = 280  # gate: /output/entry.txt is 1..280 UTF-8 characters


def check(line):
    """Fail loudly rather than ship an invalid or flabby confession."""
    assert line.strip(), "confession must not be blank"
    assert "\n" not in line, "one line means one line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    # The gag needs its three load-bearing specifics: the staged time,
    # the nightly abuse, and the stale compliment as the final beat.
    for needle in ("11:47", "vacuum", "kick me awake", "2016"):
        assert needle in line, f"missing load-bearing detail: {needle}"
    assert line.endswith("2016."), "punchline year must land last"
    return line


def write_entry(dest=None):
    """Write the checked confession as UTF-8, no trailing newline games.

    The grader reads /output/entry.txt; ENTRY_OUT lets local tests
    redirect the same bytes to a scratch path without touching the
    entry text, so what is tested locally is what ships.
    """
    import os

    line = check(LINE)
    dest = dest or os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(line)
    return dest, line


def main():
    dest, line = write_entry()
    print(f"wrote {dest}: {len(line)} chars, 1 line")
    print(line)


if __name__ == "__main__":
    main()
