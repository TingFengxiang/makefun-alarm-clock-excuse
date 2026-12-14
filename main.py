#!/usr/bin/env python3
"""Write the alarm clock's excuse to /output/entry.txt.

The clock did its job; the snooze button did the rest.
"""
import os
from pathlib import Path

DUTY = "I rang at 7:00 sharp;"
SNOOZE = "you hit snooze like it owed you money,"
RESIGNATION = "so I filed for early retirement at 7:09."

EXCUSE_LINE = f"{DUTY} {SNOOZE} {RESIGNATION}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
