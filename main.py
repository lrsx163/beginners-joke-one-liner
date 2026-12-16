"""Write one funny excuse to /output/entry.txt.

The line is a single sentence with the twist saved for the end: the
alarm is treated as a partner in crime, and both sides silently agree
to pretend it never rang.
"""

import os

ENTRY = "Sorry I'm late: my alarm went off, and we both agreed to pretend it hadn't."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
