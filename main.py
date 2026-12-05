"""One-line make.fun entry for "One Line on Next Week: Bitcoin and AI Agents".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 152 characters (152 bytes in UTF-8); the brief allows 1-280.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "Next week Bitcoin claws back to $50,000 while AI agents panic-sell "
ENTRY_TAIL = "their own portfolios, then buy the dip they just caused and call it autonomous alpha."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 152 bytes, no newline.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
