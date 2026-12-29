"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse."""

import os

LINE = (
    "I didn't break; I resigned mid-storm after years of being opened "
    "indoors for luck and blamed outdoors for the weather."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
