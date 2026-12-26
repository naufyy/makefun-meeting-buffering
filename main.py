"""One-line excuse for falling asleep in a meeting.

The joke: blame the meeting itself. Dave's slide 47 has been on screen
so long that even the projector fan dozed off first, so the speaker
merely followed the equipment's lead.
"""

import os

ENTRY = (
    "In my defense, Dave's slide 47 has been up since 2:10 "
    "and even the projector fan fell asleep first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
