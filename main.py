#!/usr/bin/env python3
"""Hot Take entry: write one controversial-but-true line about AI coding
agents to /output/entry.txt. Deterministic, no network, no input files."""

import os

LINE = (
    "AI coding agents didn't replace junior devs \u2014 they exposed "
    "that most senior code reviews were rubber stamps all along."
)


def main() -> None:
    # Gate: the entry must be 1-199 UTF-8 characters, non-blank.
    assert 1 <= len(LINE) <= 199, "entry text outside the 1-199 char gate"
    assert LINE.strip(), "entry text must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
