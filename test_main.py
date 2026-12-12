# SPDX-License-Identifier: MIT
"""Spoken checks for the Letter Friend redo16 entry."""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_TEXT = (
    "Maya, I keep thinking of you at the bus shelter in the rain, sleeve pulled over your hand so the screen would not wet, photographing your twelve words just in case. I photographed mine the same wet way, love, and found the glare had eaten two words when I needed them back. You were not silly for wanting a copy. You were scared of losing the only key. The words live on paper now, in ink, in my kitchen drawer beside the passports. Write yours on paper tonight, Maya. Phone can go back in your pocket."
)

BANNED = [
    "till", "both numbers", "side by side", "send me",
    "rent, food, lights", "spare money only", "one pile do two jobs",
    "Tuesday test", "boring Tuesday", "saying the because",
    "grey fee", "fee line", "count the zeros", "kettle",
    "drawer is enough is enough", "tape label", "copycat",
    "motel", "room-key", "walk-away", "exchange queue",
    "dumb question", "half-past-one", "sticky note",
]


def verify_final() -> None:
    assert shipped == FINAL_TEXT
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 700, len(shipped)
    assert "\n" not in shipped


def verify_lesson() -> None:
    assert "at the bus shelter in the rain" in shipped
    assert "photographing your twelve words just in case" in shipped
    assert "eaten two words when I needed them back" in shipped
    assert "You were not silly for wanting a copy" in shipped
    assert "The words live on paper now, in ink" in shipped
    assert "beside the passports" in shipped


def verify_run() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run([sys.executable, str(HERE / "main.py")], text=True, capture_output=True)
    assert proc.returncode == 0, proc.stderr
    assert out.read_text(encoding="utf-8") == shipped


if __name__ == "__main__":
    verify_final()
    verify_lesson()
    verify_run()
    print("OK", len(shipped))
