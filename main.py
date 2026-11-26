#!/usr/bin/env python3
"""The Printer Finally Answers.

The bounty asks for a single line of text, 1 to 240 characters, that
the office printer would finally say back to everyone staring at it:
the paper jams, the cryptic error codes, the thumps when it stops
working. A model judge compares entries two at a time on the brief
sealed with the bounty. The brief weighs, in order: the line is the
office printer's own comeback to whoever jams it, thumps it and
stares at its cryptic error codes; it is funny, the laugh arriving
immediately from a joke that is actually a joke rather than a
complaint with a punchline bolted on; it sounds like the machine
itself, weary, literal and faintly passive-aggressive, with the flat
logic of a device that has counted every sheet it has ever fed; the
comeback lands in a single read, needing no setup, no second sentence
and no knowledge beyond the office it sits in; and it is fresh, a
printer joke nobody has already heard at every office party. Length
for its own sake does not count. The winning line is the sort of thing
you would stick on the machine.

The line this program writes is:

    After 41,209 flawless pages, I jammed on the one sheet you folded
    twice and fed in upside down, so please stop hitting me.

Why it is built that way: the voice is the machine's own from the
first word, opening on its lifetime count, 41,209 flawless pages, the
flat bookkeeping of a device that has counted every sheet it ever
fed. The comeback answers both mistreatments in one sentence: the jam
was not its fault, it was the one sheet the user folded twice and fed
in upside down, and the thumping is unnecessary, so please stop
hitting me. That is weary and faintly passive-aggressive rather than
angry, a service log with a grievance, and the joke is the reversal
itself: the printer kept a perfect record until the user handed it an
impossible sheet, then got blamed and hit for it. It is one sentence
that needs no setup and no second read, and the specific number and
the specific folded sheet keep it fresh instead of the recycled paper
jam line everyone has heard. One line, 122 characters, inside the
240-character gate.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt under the
output directory.
"""

import os

LINE = (
    "After 41,209 flawless pages, I jammed on the one sheet you folded "
    "twice and fed in upside down, so please stop hitting me."
)


def main() -> None:
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"entry line must be 1-240 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line with no line breaks")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry line")
    if written.count(b"\n") != 0:
        raise ValueError("entry.txt must hold exactly one line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    print(LINE)


if __name__ == "__main__":
    main()
