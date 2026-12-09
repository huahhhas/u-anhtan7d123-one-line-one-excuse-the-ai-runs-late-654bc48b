#!/usr/bin/env python3
"""Write one funny excuse an AI assistant gives for being late to work to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is a single line of at
most 140 characters, in an AI assistant's voice, playing on machine logic:
asking its future self for the time and getting "soon" for three hours.
"""

import os

SENTENCE = "Sorry I'm late \u2014 I asked my future self what time it was, and it said 'soon' for three hours."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
