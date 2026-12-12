# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo16 entry to /output/entry.txt.

One short spoken letter: the first lesson kept after a first crypto
mistake -- write the backup words on paper, in ink, in a drawer.
Draft v1, revised once before shipping.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Maya, I keep thinking of you at the bus shelter in the rain, phone held inside your sleeve, photographing your twelve words so you would not lose them. I photographed mine the same wet way, love, and found the glare had eaten two words when I needed them. You were not silly for wanting a copy. You were scared of losing the only key. Now I write the words on paper and keep that paper in a drawer, no photo, no notes app. Write yours on paper tonight, love, and put the phone away."
)
assert 1 <= len(ENTRY_TEXT) <= 700 and ENTRY_TEXT.strip() == ENTRY_TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
