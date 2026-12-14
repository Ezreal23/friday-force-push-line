#!/usr/bin/env python3
"""Write the one-line entry for Friday Force-Push Excuses."""

import os
from pathlib import Path

LINE = (
    "Apologies \u2014 I don't experience weekends, so I force-pushed main "
    "this Friday (--force-with-lease, obviously) and left the reflog as "
    "my out-of-office."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), (
        "must end with exactly one newline"
    )
    line = text[:-1]
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert line.strip(), "must not be only white space"
    assert 1 <= len(line) <= 200, (
        f"line must be 1-200 characters, got {len(line)}"
    )
    assert line == LINE
    print(f"OK {len(line)} chars, {len(raw)} bytes: {line}")


if __name__ == "__main__":
    main()
