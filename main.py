#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entrypoint.

Writes a single short explanation to /output/entry.txt.
Deterministic: static text, no randomness, no clock, no network,
no file or environment reads.
"""

TEXT = (
    "On make.fun, your grandchild and a clever friend inside the computer, "
    "who never sleeps, never gets tired, and never complains, build a handy "
    "little tool together, enter it in a prize contest, everyone watches "
    "it judged out in the open, and the best one gets paid."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
