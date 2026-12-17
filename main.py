#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single deadpan excuse to /output/entry.txt. Five candidates
were sparred head-to-head on funny, specific, surprising, and short;
the coffee-name draft won because nobody else's excuse turns on a
stranger who sounds more employable than the speaker, and its twist
lands in the final three words.

Stdlib only. Deterministic: same text every run, no network, no
input files, no randomness.
"""

import os

CANDIDATES = (
    "Sorry I'm late \u2014 my elevator stopped at every floor, and by "
    "the ninth I was emotionally invested in everyone's morning.",
    "Sorry I'm late. I took a shortcut through a farmers market and "
    "left with sourdough, flowers, and a new personality.",
    "Sorry I'm late: I put my phone on Do Not Disturb and, for once, "
    "it worked on me too.",
    "Sorry I'm late \u2014 I nodded along to a stranger's story on the "
    "train and got promoted to best man.",
    "Sorry I'm late. My coffee got called under a name so confident "
    "I waited to meet him.",
)

# Winning line, tightened after sparring: "the barista called" puts a
# person in the scene, "stayed" admits the speaker chose this, and
# "the man" gives the imaginary stranger a promotion the speaker
# clearly has not earned yet this morning.
LINE = (
    "Sorry I'm late \u2014 the barista called my coffee under a name so "
    "confident, I stayed to meet the man."
)

MAX_CHARS = 160


def validate(text):
    """Check the assembled entry against the one-line gate."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-160 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be one line")


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
