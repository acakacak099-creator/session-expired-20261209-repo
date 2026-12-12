#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes one line (1-199 chars) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that override is set (local tests).
"""

import os
import stat

LINE = (
    "Your session has expired. Please log in again with the password "
    "you reset yesterday — the one we rejected twice for resembling "
    "the password you'd forgotten."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
