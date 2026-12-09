"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.

The joke: deadpan understatement. One variable renamed, 214 files
touched, nothing changed, ship it anyway. Pure standard library,
deterministic: the same line on every run.
"""

import os
import sys

# The commit message. One line, well inside the 1-140 character gate.
LINE = "refactor: renamed one variable; 214 files changed, 0 behaviour changed, ship it"


def main() -> int:
    text = LINE.strip()
    if not text or "\n" in text or not 1 <= len(text) <= 140:
        print("entry line fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read back what was written: the file must hold exactly this line.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text + "\n":
            print("entry file mismatch", file=sys.stderr)
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
