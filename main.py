#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy (make.fun).

Writes the entry, one line, a cat's hotel review of its human, to
/output/entry.txt. The line is 1-159 UTF-8 characters, as the gate requires.
No network, no secrets, no input files.
"""

import os

ENTRY = "Food on time, bed warm, staff lovely, but the chef ate bacon in front of me. Rude. Two stars."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
