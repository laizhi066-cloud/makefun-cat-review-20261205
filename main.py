"""One-star cat review entry: writes the review to /output/entry.txt."""

# 117 characters, about 20 words: inside the gate of 1-130 characters.

import os

TEXT = "One star. He moved my sunbeam for a standing desk, types during naps, and calls the keyboard his office. I live here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
