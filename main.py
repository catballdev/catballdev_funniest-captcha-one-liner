"""Emit the Funniest CAPTCHA One-Liner competition entry deterministically.

Reads line.txt next to this module and writes an identical entry.txt file
into MAKEFUN_OUTPUT_DIR (defaulting to /output) with 0644 permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Treat an empty MAKEFUN_OUTPUT_DIR the same as unset.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt alongside this script and write it verbatim to entry.txt."""
    # Resolve relative to __file__ because evaluators may invoke from another cwd.
    line_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # Copy exact bytes so output is deterministic and encoding/newlines stay intact.
    entry_path.write_bytes(line_path.read_bytes())
    # Explicitly set 0644 so the file stays world-readable regardless of process umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
