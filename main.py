"""Writes the router's one-line excuse to /output/entry.txt."""

import os

LINE = "I carried you to 99% so you'd feel it. A router has so few pleasures."


def main() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
