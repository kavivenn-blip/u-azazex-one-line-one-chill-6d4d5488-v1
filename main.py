#!/usr/bin/env python3
"""One Line, One Chill — make.fun entry.

Writes a single sentence of horror to /output/entry.txt.

The program is deliberately deterministic: it writes one fixed sentence,
encoded as UTF-8 without a BOM and without a trailing newline, so every
run produces byte-identical output. No network access, no external
dependencies, no input files.
"""

import os

LINE = (
    "The hospice nurse logged my grandmother's death at 2:04 a.m., "
    "and at 2:05 she pressed the call button from the empty bed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
