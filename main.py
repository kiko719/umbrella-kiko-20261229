"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse."""

import os

LINE = (
    "I didn't break; I resigned mid-storm after years of being opened "
    "indoors for luck and blamed outdoors for the weather."
)
MAX_CHARS = 200


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(line)}")
    return line


def write_entry(line):
    validate(line)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(line + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
