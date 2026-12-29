#!/usr/bin/env python3
"""Umbrella one-sentence entry for make.fun (Kiko, 2026-12-29).

Revision note (peer gate): the umbrella did not simply break. It was
opened indoors and blamed for the bad luck, then taken outdoors and
blamed for the weather -- so quitting mid-storm is the punchline, and
the bad-luck superstition is the cause, not a random failure.
"""

import os
import sys

LINE = (
    "I didn't break; I resigned mid-storm after years of being opened "
    "indoors, blamed for the bad luck, then blamed outdoors for the weather."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be one line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} outside 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry must not have leading/trailing whitespace", file=sys.stderr)
        return 1
    if not LINE.endswith(".") or LINE.count(".") != 1:
        print("entry must be exactly one sentence ending in a period", file=sys.stderr)
        return 1

    targets = ["/output/entry.txt", "output/entry.txt"]
    last_error = None
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return 0
        except OSError as exc:
            last_error = exc
            continue

    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
