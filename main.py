"""Entry runner for the make.fun Funniest CAPTCHA One-Liner competition.

Reads the competition line stored alongside this script in ``line.txt`` and
writes its exact bytes to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (or
``/output`` when unset), producing deterministic, world-readable output.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output both when unset and when set to an empty string.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim into the output directory as entry.txt."""
    # Anchor to __file__ rather than cwd so evaluators can invoke from any directory.
    line_path = Path(__file__).resolve().parent / "line.txt"
    # Read and write raw bytes verbatim to avoid newline translation across platforms.
    line_bytes = line_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(line_bytes)
    # Force 0o644 regardless of process umask so evaluators can always read entry.txt.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
