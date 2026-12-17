"""Cold-Email Subject Line Formula — entry program.

Writes a short formula plus one concrete example (under 40
words total) to /output/entry.txt, where the bounty gate
reads it. Plain text, no markdown, no preamble.
"""

import os

ENTRY = (
    "Formula: [specific observation] + [costly problem] + [tiny "
    "ask], under seven words, no hype. Example: Saw your checkout "
    "lost mobile buyers — 15 minutes?"
)


ENTRY_WORDS = len(ENTRY.split())
assert ENTRY_WORDS < 40, ENTRY_WORDS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Cold-email formula kept under forty words including the example.
# Subject-line example stays concrete and hype-free.
