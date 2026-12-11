#!/usr/bin/env python3
"""Write the 3 A.M. refactor commit message to entry.txt.

Stdlib only. Output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "refactor(3am): reorganized codebase into folders named after "
    "vibes, because structure is a feeling; it all works, probably, "
    "and nothing is where you left it"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
