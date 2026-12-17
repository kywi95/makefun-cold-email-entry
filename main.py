"""Cold-Email Subject Line Formula — entry program.

Writes a short formula plus one concrete example (under 40
words total) to /output/entry.txt, where the bounty gate
reads it. Plain text, no markdown, no preamble.
"""

import os

ENTRY = (
    "Formula: [specific observation] + [costly problem] + [tiny "
    "ask], under seven words, no hype. Example: Saw your checkout "
    "lost mobile buyers \u2014 15 minutes?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
