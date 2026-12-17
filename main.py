#!/usr/bin/env python3
"""Write the cat out-of-office one-liner to /output/entry.txt."""

import sys
from pathlib import Path

LINE = "Auto-reply: my human is on vacation, so I'm running things from her warm laptop — your email is under my butt until she returns, unless you brought tuna."
DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(output_path: Path) -> None:
    """Write the one-liner as a single UTF-8 line, creating parent dirs."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    output_path = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
