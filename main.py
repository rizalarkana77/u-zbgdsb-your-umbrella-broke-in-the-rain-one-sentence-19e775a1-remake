# SPDX-License-Identifier: MIT
"""One-sentence excuse from an umbrella that faked its snap.

The premise is a confession, not a weather report: a broken
umbrella gets carried home gently and dried by the door, while
a healthy one gets stuffed wet into a tote beside a bruised
banana. Petty, specific, and almost reasonable -- of course it
faked the snap outside the office.
"""

import os
import sys

LIMIT = 200

CONFESSION = "I faked that snap outside your office because"
BROKEN = "broken, I get carried home gently and dried by the door;"
HEALTHY = "healthy, I get stuffed wet into your tote"
PUNCHLINE = "beside a bruised banana."


def build_line():
    return " ".join([CONFESSION, BROKEN, HEALTHY, PUNCHLINE])


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and trimmed")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit {LIMIT}")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # One declarative sentence: the only sentence-ending mark is
    # the final full stop, and the confession opens the line.
    if line.count(".") != 1 or "!" in line or "?" in line:
        raise ValueError("entry must be exactly one sentence")
    if not line.startswith("I faked that snap outside your office"):
        raise ValueError("confession anchor missing")
    for anchor in ("carried home gently", "dried by the door",
                   "stuffed wet into your tote"):
        if anchor not in line:
            raise ValueError(f"specific detail missing: {anchor}")
    if not line.endswith("beside a bruised banana."):
        raise ValueError("punchline must land last")
    return line


def main():
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
