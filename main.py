#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Writes exactly the poem to /output/entry.txt. No network, no extra files.
"""

from pathlib import Path

POEM = """2:04 a.m., and the cursor blinks where your name ends.
Three grey dots bloom, then die, then bloom again.
I typed it all - I'm sorry, I was wrong, come home -
then watched the words go pale, the way a struck match
pales in the second before it burns the finger holding it.

I never sent it. The screen went dark. The room
kept its furniture, its ordinary light.
A rickshaw bell, a dog, a shutter pulled down.
Somewhere you slept, or didn't, while the night
folded my sentence like a letter with no address,
sealed with a thumbprint, and never posted.

Delete is a small mercy. It leaves no trace:
no seen, no silence you would have to answer.
But the draft still lives where thumbs have worn the glass,
a ghost that knows the route by heart - and waits.
The truest thing I ever wrote to you
is the one that never had to survive your reply.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
