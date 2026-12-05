#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line entry.

One line about what AI does to a specific job by 2027 -- a roast with
a detail only someone who does that work would think of: by 2027,
recruiters interview AIs that all claim five years of experience in a
framework released last Tuesday.

This program is the entrypoint the grader runs. It writes that single
line to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the
grader). The line is fixed text, so every run writes the same bytes.
No randomness, no network, no clock, stdlib only.
"""

import os
import sys

LINE = "By 2027, recruiters interview AIs that all claim five years of experience in a framework released last Tuesday."

MAX_CHARS = 140


def validate_line(line: str) -> None:
    """Guard the competition gate: 1-140 chars, exactly one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be exactly one line, no leading/trailing space")


def resolve_output_dir() -> str:
    """Output dir from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line straight to entry.txt; return the path written.

    Plain write, no temp file, no rename, nothing removed, and the output
    directory itself is never touched. Reads the file back and refuses to
    report success unless the bytes on disk are exactly the line.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(target, "rb") as f:
        if f.read().decode("utf-8") != line:
            raise OSError(f"entry.txt mismatch after write: {target}")
    return target


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    try:
        write_entry(LINE, out_dir)
    except OSError as exc:
        print(f"error: cannot write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
