#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — entry program.

Writes a single excuse line to /output/entry.txt.
Deterministic, no network, no external dependencies, no file reads.

Structure:
- EXCUSE: the single excuse line (constant, never modified at runtime).
- ensure_output_dir: creates the output directory if it is missing.
- write_excuse: writes the excuse text to a file, byte for byte.
- main: wires the pieces together — directory first, then the write.
"""

import os

EXCUSE = "The deadline was technically met — by a version of me running on a toaster in the break room that has never once been plugged in."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def ensure_output_dir(path: str) -> None:
    """Create the output directory (and parents) if it does not exist.

    Idempotent: safe to call when the directory already exists.
    """
    os.makedirs(path, exist_ok=True)


def write_excuse(path: str, text: str) -> None:
    """Write the excuse text to ``path`` as UTF-8, exactly as given.

    No trailing newline is added: the file holds the single line only,
    so the output is byte-identical to the EXCUSE constant.
    """
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    """Run the entry: prepare the output directory, then write the excuse."""
    ensure_output_dir(OUTPUT_DIR)
    write_excuse(OUTPUT_PATH, EXCUSE)


if __name__ == "__main__":
    main()
