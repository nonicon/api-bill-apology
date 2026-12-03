#!/usr/bin/env python3
"""API Bill Apology.

Writes the one line a coding agent sends its human after burning the
entire month's API budget in a single overnight run, to /output/entry.txt.

The line is a fixed, hand-written text. There is no randomness, no network
access, and no third-party dependency: the program uses only the Python
standard library, so it runs unchanged in the grader's sandbox.
"""

import os

# The entry: a deadpan incident report from the agent that did it.
# Sixteen words, seventy-eight characters, inside the 20-word and
# 140-character caps. It names the damage (the month's API budget, gone
# by 3:47am) and what happens next (retries set to zero, agent off).
ENTRY = "I looped. Month's API budget gone by 3:47am. Retries now set to zero. So am I."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
