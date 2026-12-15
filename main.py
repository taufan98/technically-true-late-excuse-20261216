#!/usr/bin/env python3
"""Write one technically-true late excuse to /output/entry.txt."""
import os
from pathlib import Path

LINE = "Sorry I'm late. I budgeted extra time, then spent it all at home."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
