#!/usr/bin/env python3
"""Write one dog text message to /output/entry.txt (max 160 characters)."""

import os
import sys

# Final line, sharpened after drafting: three concrete dog grievances
# (cat, squirrel, dinner) escalating to a household coup. The absurdly
# precise "four minutes late" is the dog-voice tell.
LINE = (
    "hi. the cat took my bed, a squirrel is living in the bird feeder, "
    "and dinner is four minutes late. I am losing control of this house."
)
MAX_CHARS = 160


def validate(line):
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main(argv):
    line = validate(LINE)
    args = [a for a in argv[1:] if a != "--check"]
    if "--check" in argv[1:]:
        print(f"{len(line)}/{MAX_CHARS} chars, {len(line.encode('utf-8'))} bytes")
        print(line)
        return 0
    out = args[0] if args else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
