#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes exactly one line to /output/entry.txt.
Deterministic: the same line on every run. No network, no input,
no secrets, nothing read outside this repository.
"""

import os

# One clear joke, in the phone's own voice: the owner has been doomscrolling
# past 3 a.m. on "just one more video", and the phone turns its own dying
# battery back on the human holding it.
LINE = (
    "It's 3 a.m. You've been on 'just one more video' for four hours. "
    "I'm at 4% battery \u2014 and honestly, so are you."
)


def _validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    _validate(LINE)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

    # Verify what landed on disk is exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("entry.txt does not match the intended line")


if __name__ == "__main__":
    main()
