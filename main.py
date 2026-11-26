#!/usr/bin/env python3
"""Entry for 'The Funniest Excuse for Skipping a Meeting'.

Writes one single-line excuse (at most 200 characters, no trailing
newline) to entry.txt in the output directory.
"""

import os
from pathlib import Path

# The line is 80 characters: one concrete detail (on hold with IT) and
# the twist in the last words -- missing the meeting while trying to join
# it. Deadpan, no setup, no stock excuse (no wifi, no cat, no dentist).
LINE = "I spent the whole meeting on hold with IT about why I couldn't join the meeting."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
