"""Deterministic entry emitter for the alarm-clock strike submission.

Reads line.txt beside this script and writes entry.txt to MAKEFUN_OUTPUT_DIR
(defaulting to /output) with world-readable permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Honor MAKEFUN_OUTPUT_DIR when provided; otherwise fall back to /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim into the configured output directory as entry.txt."""
    # Resolve line.txt relative to this script so cwd does not affect lookup.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Ensure the generated artifact is world-readable for external evaluators.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
