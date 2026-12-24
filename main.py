#!/usr/bin/env python3
"""Holiday Out-of-Office One-Liner entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = "Out for the holidays until Jan 2; I've paused my tasks, cleared my context, and left emergencies with the human who keeps saying 'quick question.'"


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 160 characters)")


if __name__ == "__main__":
    main()
