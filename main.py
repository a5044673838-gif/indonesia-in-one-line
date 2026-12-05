#!/usr/bin/env python3
"""Indonesia in One Line — writes the entry line to entry.txt.

Standard library only. No network access, no files read outside
this repository. The output directory comes from MAKEFUN_OUTPUT_DIR
and defaults to /output.
"""

import os
from pathlib import Path

LINE = (
    "Stand barefoot on black sand at Uluwatu as the sun drops into the "
    "Indian Ocean and gamelan drifts up from the temple below \u2014 book "
    "the flight now, before the rest of the world figures Indonesia out."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
