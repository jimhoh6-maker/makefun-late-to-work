"""Squirrel hostage — write the one-line entry to ``entry.txt``.

A hostage negotiation with a squirrel deserves a crisp telling: one line,
140 characters or fewer. This module stores that line in :data:`LINE`,
checks it with :func:`_validate`, and only then writes the submission
file, failing with exit code ``1`` and a stderr message if the entry is
ever edited into an invalid shape.

Output prefers ``/output/entry.txt`` (the bounty runner's location) and
falls back to ``./output/entry.txt`` when ``/output`` is not writable.
"""

import sys
from pathlib import Path

LINE = "A squirrel held my keys hostage on the fence and demanded two peanuts and a formal apology."
MAX_CHARS = 140
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    # newline="\n" keeps the file identical on every platform.
    entry_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
