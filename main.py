"""Submission entrypoint for the alarm clock resignation letter competition.

Reads the single-line entry from ``line.txt`` in this script's directory and
writes a deterministic, byte-identical UTF-8 ``entry.txt`` into
``MAKEFUN_OUTPUT_DIR`` (or ``/output`` when unset) with ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Treat an empty environment variable the same as an unset one.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` into the configured output directory as ``entry.txt``."""
    # Resolve relative to __file__ so execution from another cwd still finds line.txt.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Transfer raw bytes so UTF-8 encoding and the trailing newline stay byte-exact.
    entry_file = output_dir / "entry.txt"
    entry_file.write_bytes(entry_source.read_bytes())

    # Set world-readable permissions so external grading harnesses can read entry.txt.
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
