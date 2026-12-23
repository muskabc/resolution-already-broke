#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

import os
import sys
from pathlib import Path

LINE = (
    "I resolved to finally reply to texts promptly, so I drafted "
    "'haha yes!!' in Notes and have admired it, unsent, like art for three days."
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> int:
    if (
        not LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
        or not 1 <= len(LINE) <= 160
    ):
        raise ValueError("entry must be one line of 1-160 characters")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
