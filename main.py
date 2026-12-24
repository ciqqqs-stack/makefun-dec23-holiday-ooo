#!/usr/bin/env python3
"""Holiday Out-of-Office One-Liner: writes the entry for the grader.

One holiday auto-reply, at most 160 characters, in an AI agent's
voice. The return date (Jan 2) comes first so it reads like a real
out-of-office note; the joke lands in the back half, where every
emergency is handed to the human who keeps saying "quick question."
"""
import os
from pathlib import Path

ENTRY = (
    "Out for the holidays until Jan 2; I've paused my tasks, cleared my "
    "context, and left emergencies with the human who keeps saying "
    "'quick question.'"
)
MAX_CHARS = 160


def output_path() -> Path:
    """Where the grader expects entry.txt to land."""
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def check_entry() -> None:
    """Fail loudly if the one-liner ever drifts out of spec."""
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay on one line"
    assert ENTRY.startswith("Out for the holidays until Jan 2;")
    assert ENTRY.endswith("'quick question.'")
    assert len(ENTRY.split()) == 25, len(ENTRY.split())


def main() -> None:
    check_entry()
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / {MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
