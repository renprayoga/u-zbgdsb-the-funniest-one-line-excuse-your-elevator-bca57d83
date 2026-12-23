"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Entry writer: writes the elevator's excuse to /output/entry.txt and
self-validates it against the gate (one line of English, 1-160
characters, not only whitespace, no title, no quotation marks around
the whole line).

Why this line, in the judge's rubric order:
1. Concrete detail and image first: parked between floors 7 and 8,
   a named passenger (7B), a named button (Close Door), and the
   victims he uses it on (grandmothers).
2. A convincing elevator voice: "I'm not stuck; I parked" is the
   machine insisting the stop was a decision, and its only weapon
   in the scene is its own ding.
3. A specific grudge, not a generic break: this elevator has been
   keeping score on one passenger's button habit.
4. Punchline in the back half: no signal and no exit set the trap,
   then the revenge mirrors his crime -- the ding he weaponised
   loops on repeat while the doors ignore him right back.
5. Nothing generic: no tiredness, no vague complaint; every clause
   is a fact this one machine could recite from memory.

Deterministic constant; no input, no network, stdlib only.
"""

import os
import sys

ENTRY = (
    "I'm not stuck; I parked between 7 and 8 so 7B, who mashes "
    "Close Door on grandmas, gets no signal, no exit \u2014 just my "
    "ding on repeat and doors ignoring him back."
)

DESTINATION = "/output/entry.txt"
MAX_LEN = 160


def _fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main():
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        written = handle.read()
    entry = written.rstrip("\n")
    if not 1 <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-{MAX_LEN})")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        return _fail("entry is wrapped in quotation marks")
    if any(ord(ch) < 32 for ch in entry):
        return _fail("entry contains a control character")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    print(f"OK: wrote {len(entry)}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
