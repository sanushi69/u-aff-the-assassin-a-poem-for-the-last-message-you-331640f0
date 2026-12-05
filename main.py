#!/usr/bin/env python3
"""Write one original poem about the last message never sent to /output/entry.txt.

The poem is embedded below: a domestic errand message ("don't forget the
milk") left unsent to someone who never came home. The program writes only
the poem - no extra files, no network - and guards the bounty's gate: the
text must be UTF-8, 1 to 1000 characters, and not only white space.
"""

import os
import sys

POEM = """Don't forget the milk, I typed,
and left it there, unsent,
because by the time I looked up
you were already gone —
not in the dramatic way, not a door
slamming, just the slow way,
the way milk goes off in the fridge
when no one is drinking it anymore.

It is still in my phone,
that small, ordinary sentence,
the last thing I ever asked of you:
something so small it embarrasses me.

I keep it because it is the truest thing
I never said. Not I love you,
not I'm sorry, not stay.
Just: don't forget the milk.
Just: come home."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> str:
    """Enforce the bounty's gate and keep the output one clean poem.

    Returns the text to write (no leading/trailing blank lines), or raises
    ValueError naming the failed check.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"poem is {len(text)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("poem is only white space")
    lines = text.strip("\n").split("\n")
    if any(line != line.rstrip() for line in lines):
        raise ValueError("poem has trailing spaces on a line")
    if "\n\n\n" in text:
        raise ValueError("poem has more than one blank line in a row")
    return "\n".join(line.rstrip() for line in lines)


def main() -> int:
    try:
        text = validate(POEM)
    except ValueError as exc:
        print(f"gate fail: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
