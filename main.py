# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo16 entry to /output/entry.txt.

One short spoken letter: the first lesson kept after a first crypto
mistake -- write the backup words on paper, in ink, in a drawer.
Draft v1, revised once before shipping.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Maya, I keep thinking of you at the bus shelter in the rain, sleeve pulled over your hand so the screen would not wet, photographing your twelve words just in case. I photographed mine the same wet way, love, and found the glare had eaten two words when I needed them back. You were not silly for wanting a copy. You were scared of losing the only key. The words live on paper now, in ink, in my kitchen drawer beside the passports. Write yours on paper tonight, Maya. Phone can go back in your pocket."
)
assert 1 <= len(ENTRY_TEXT) <= 700 and ENTRY_TEXT.strip() == ENTRY_TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
