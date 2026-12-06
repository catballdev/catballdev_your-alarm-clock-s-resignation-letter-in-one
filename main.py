"""Entrypoint for the make.fun alarm clock resignation letter submission.

Copies the single-line entry from ``line.txt`` alongside this script into
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (or ``/output``) with ``0o644``
permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` to ``entry.txt`` deterministically."""
    # Anchor to __file__ so runs from outside the repo still locate line.txt.
    entry_source = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_dest = output_dir / "entry.txt"
    # Write raw UTF-8 bytes directly so line endings and encoding stay exact.
    entry_dest.write_bytes(entry_source.read_bytes())
    # Ensure world-readable permissions for downstream grading steps.
    entry_dest.chmod(0o644)


if __name__ == "__main__":
    main()
