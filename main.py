#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson (v3).

Writes a single letter to /output/entry.txt. Deterministic, stdlib only.
"""
import os
import sys

ENTRY = (
    "Dear future me \u2014 Remember the 11-second voice note from Daniel, "
    "2:14 a.m., his voice cracking: "
    "he had just lost $7,830 on 20x leverage, money for his daughter's "
    "first term at school? "
    "You keep it saved, not to pity him, but because you almost copied "
    "his trade that same night. "
    "Before every buy now, you play those 11 seconds. Keep the note. "
    "His voice is the only margin call you answer."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
