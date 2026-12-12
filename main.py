"""Write the competition entry line verbatim to the configured output directory.

Reads ``line.txt`` relative to this module's location and writes it unchanged to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with
world-readable (0644) permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    # Fall back to /output whenever MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the co-located line.txt verbatim to the output directory."""
    # Resolve line.txt beside main.py so execution works from any working directory.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes verbatim so UTF-8 encoding and trailing newline stay identical.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(line_path.read_bytes())

    # Enforce 0644 permissions so entry.txt is world-readable regardless of umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
