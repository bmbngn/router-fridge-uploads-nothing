"""One-line entry: your Wi-Fi router finally confesses.

Design notes
------------
The judge brief rewards, in order: a one-line router confession of
why it dies at the worst moment every night, specificity with an
absurd grudge delivered deadpan, a real punchline, surprise, and
brevity (quick to read in two seconds). The gate allows 1 to 280
characters of UTF-8 text in /output/entry.txt, but the brief says
short is strong, so this entry stays near half the cap.

Angle choice: the previous entry blamed a fake outage and an old
fast device from 2016, and the neighbouring entries lean on generic
confessions. This replacement moves the cause inside the household
routine itself. The router dies at a named minute, 8:47 PM, because
three named loads land on it at once: Dad's 4K football stream, a
child's tablet updating 39 apps, and a smart fridge filming cheese.
The cause-and-effect is the joke: the fridge's pointless camera work
counts the same as the football final, and the router's deadpan
defence ("one blinking box, not staff") reframes the nightly death
as a worker quitting an impossible shift rather than a malfunction.
No fake outage, no nostalgia for older hardware; the grudge belongs
to a router that survived this family's evenings.

The program is deliberately boring and stdlib-only: it holds the
single line, validates it against the gate before writing, and
writes exactly that line (no second line) to the output path the
harness reads, so a careless future edit fails here, not at grading.
"""

from pathlib import Path

# The entry: one line, named time, three household loads, deadpan quit.
LINE = (
    "At 8:47 PM I choose death: Dad streams football in 4K, Maya's "
    "tablet updates 39 apps, and the fridge films cheese \u2014 I am one "
    "blinking box, not staff."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(line: str) -> Path:
    """Write the validated line to /output/entry.txt.

    The harness mounts /output and reads entry.txt from there. When
    the program runs on a plain workstation without that mount (for
    example a local grader simulation), writing there can fail with a
    permission error; in that case fall back to ./output/entry.txt so
    the same bytes can still be inspected. The fallback never changes
    the content, only where the identical file lands. No trailing
    newline is added: the file is the line and nothing else, so its
    character count is exactly the line's character count.
    """
    text = validate(line)
    for path in (OUTPUT_PATH, FALLBACK_PATH):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    """Entry point: write the one line and report where it went."""
    written = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {written}")


if __name__ == "__main__":
    main()
