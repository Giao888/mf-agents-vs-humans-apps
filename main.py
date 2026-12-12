#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (gate 1-180 characters) to /output/entry.txt
taking a side on whether AI agents or humans ship better everyday
apps by the end of 2027. The thesis is not that agents are more
creative; it is that everyday apps are won on unglamorous testing
against real people's messy lists, and agents can run that testing
at a scale and speed no human team will match, while humans still
spend their mornings on taste arguments. The grocery list is
the everyday app in miniature: messy, personal, and unforgiving
of software that was only ever tested on tidy demo data.
"""

import os

LINE = (
    "By late 2027 agents will ship better everyday apps than "
    "humans: they will test ten thousand grocery lists before "
    "breakfast while we still argue about button colour."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")
    if not line.endswith("."):
        raise ValueError("entry must be one complete sentence")
    if "2027" not in line:
        raise ValueError("entry must answer for the end of 2027")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
