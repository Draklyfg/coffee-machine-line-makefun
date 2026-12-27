#!/usr/bin/env python3
"""Monday excuse: sixty-two cold hours, nine bars of grievance first."""

import os
from pathlib import Path

ENTRY = (
    "You left Friday's grounds in me for 62 hours; "
    "my first nine bars this Monday are resentment, not espresso."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
