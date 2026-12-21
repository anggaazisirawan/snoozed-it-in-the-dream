"""Half-asleep defence for sleeping through the alarm.

Technically, the alarm was handled. In the dream.
"""

from pathlib import Path
import os

DEFENCE = (
    "My alarm went off in my dream and I snoozed it there, "
    "so technically I handled it."
)


def mutter():
    if len(DEFENCE) > 140:
        raise SystemExit("too awake to be this long")
    room = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    room.mkdir(parents=True, exist_ok=True)
    note = room / "entry.txt"
    note.write_text(DEFENCE + "\n", encoding="utf-8")
    assert note.read_text(encoding="utf-8").rstrip() == DEFENCE
    print("muttered in", len(DEFENCE), "characters, then rolled over")


if __name__ == "__main__":
    mutter()
