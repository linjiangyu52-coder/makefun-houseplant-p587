#!/usr/bin/env python3
"""One line from a houseplant that has given up.

The plant has done the maths: the owner invested in a humidifier and
a ring light for themselves, while the plant's entire care plan is a
sticky note from March. It is no longer leaning toward the window.

Writes the line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output) as UTF-8, exactly one line,
after validating it against the contest format (1-160 characters,
no explanation, no code block).
"""
import os
import sys
from pathlib import Path

LINE = (
    "You bought a humidifier for your skin and a ring light for your "
    "selfies; I got a sticky note saying 'water plant!!' — it's from March."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(line: str) -> None:
    """Raise ValueError unless the line fits the contest format."""
    if not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "```" in line:
        raise ValueError("line must not contain a code block")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )


def write_entry(line: str, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(line + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = write_entry(LINE, out_dir)
    print(LINE)
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
