"""Entry runner for the make.fun alarm clock resignation letter competition.

Reads the single-line entry from ``line.txt`` alongside this script and writes
its exact UTF-8 bytes deterministically to ``entry.txt`` inside the directory
configured by ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with ``0644``
permissions.
"""

import os
from pathlib import Path


def _resolve_output_dir() -> Path:
    """Return the configured output directory path, falling back to ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` verbatim to ``entry.txt`` in the configured output directory."""
    # Anchor the input path to this script so any caller working directory works.
    source = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source.read_bytes()

    output_dir = _resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_bytes(entry_bytes)
    # Ensure world-readable permissions regardless of the process umask.
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
