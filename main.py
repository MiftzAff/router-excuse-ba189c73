"""A router has so few pleasures.

Entry for the make.fun bounty: the router explains, in one line,
why the Wi-Fi always drops at 99 percent.
"""

import os

LINE = "I carried you to 99% so you'd feel it. A router has so few pleasures."
MAX_CHARS = 180
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line entry to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
