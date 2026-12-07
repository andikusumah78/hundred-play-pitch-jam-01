#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam - make.fun entry.

Writes one original four-line game pitch to /output/entry.txt:
Name, Hook, Core loop, Why replay. Pure standard library,
deterministic: the same bytes on every run.
"""

import os

PITCH_LINES = [
    "The Cartographer of Tides",
    "Every run, the sea redraws the map \u2014 and your ink only works while the tide is out.",
    "In the first thirty seconds you sprint across wet sand, sketching the shoreline before the rising water erases it.",
    "Each tide deals a new coastline, hidden coves, and a different rival cartographer racing the same shore, so no two maps \u2014 or races \u2014 ever repeat.",
]

# The bounty gate: UTF-8 text of 1 to 800 characters, and the brief asks
# for exactly four lines within 120 words or 800 characters.
PITCH_CHAR_LIMIT = 800
PITCH_WORD_LIMIT = 120
PITCH_LINE_COUNT = 4

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR if set.

    The grader may point the output elsewhere; anything else is the
    default /output/entry.txt. The directory is created if missing.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def validate_pitch(lines):
    """The gate accepts UTF-8 text of 1 to 800 characters; the bounty
    asks for exactly four lines within 120 words or 800 characters."""
    assert len(lines) == PITCH_LINE_COUNT, "pitch must be exactly four lines"
    text = "\n".join(lines)
    assert 1 <= len(text) <= PITCH_CHAR_LIMIT, "pitch must be 1-800 characters"
    assert len(text.split()) <= PITCH_WORD_LIMIT, "pitch must be at most 120 words"
    assert text == text.strip(), "pitch must not have leading/trailing whitespace"
    assert all(line.strip() for line in lines), "no line may be blank"
    return text


def main():
    path = resolve_output_path()
    text = validate_pitch(PITCH_LINES)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
