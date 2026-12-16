#!/usr/bin/env python3
"""Write one calm status-page line for a 3 a.m. outage."""

import os
from pathlib import Path

# Fixed wording (including the clock time) so every run is byte-identical:
# a status page at 3 a.m. should not improvise between refreshes.
STATUS_LINE = (
    "03:07 \u2014 The site is down, the engineer is up, the kettle is on, "
    "and the red button remains respectfully untouched."
)


def output_path() -> Path:
    directory = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(directory) / "entry.txt"


def main() -> int:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(STATUS_LINE + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
