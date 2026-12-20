#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "I remembered at 3 a.m., wrote it on my hand, "
    "then washed my hands like a responsible adult."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> None:
    assert line, "an excuse must actually be offered"
    assert line == line.strip(), "no padding around the apology"
    assert "\n" not in line and "\r" not in line, "one line of shame"
    assert "  " not in line, "no double spaces in a confession"
    assert line[-1] in ".!?", "end the excuse like an adult"
    assert "remembered" in line, "the excuse needs the remembering"
    assert "washed my hands" in line, "the evidence must be destroyed"
    assert "3 a.m." in line, "the 3 a.m. remembering is the alibi"
    assert "responsible adult" in line, "the self-own is the punchline, keep it"
    assert len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
