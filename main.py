"""Name the Final Boss — entry writer.

Writes the chosen final-boss name to entry.txt inside the output
directory. Pure standard library only; deterministic output.
"""

import os
import sys

NAME = "The Hollow Choir"


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
