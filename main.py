#!/usr/bin/env python3
"""Write one technically-true late excuse to /output/entry.txt."""
import os
from pathlib import Path

LINE = "Sorry I'm late. I budgeted extra time, then spent it all at home."


def check(line: str) -> str:
    """Gate self-check: one line, 1-180 UTF-8 chars, not only whitespace."""
    assert "\n" not in line and line.strip(), "must be one non-blank line"
    assert 1 <= len(line) <= 180, f"{len(line)} chars, gate is 1-180"
    line.encode("utf-8")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
