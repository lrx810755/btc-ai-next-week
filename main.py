"""make.fun entry: One Line on Next Week: Bitcoin and AI Agents.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The entry line: 152 characters, 152 bytes in UTF-8; the brief allows 1-280.
# Verified by running main.py: entry.txt matches LINE exactly, no trailing newline.
LINE = 'Next week Bitcoin claws back to $50,000 while AI agents panic-sell their own portfolios, then buy the dip they just caused and call it autonomous alpha.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
