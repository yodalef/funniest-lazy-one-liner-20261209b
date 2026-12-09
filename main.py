"""One-line entry: a lazy person's robot vacuum backfires.

The program keeps a single sentence, confirms it fits the competition
limit, and writes it out for the scorer to read.
"""

import os

# The joke is that the labour-saving device created a new chore.
ENTRY_LINE = (
    "I bought a robot vacuum so I'd never have to clean again \u2014 now "
    "I spend my weekends cleaning the robot vacuum."
)

CHAR_LIMIT = 200


def validate_entry(entry):
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {CHAR_LIMIT}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch in entry for ch in ("\n", "\r", "\x0b", "\x0c", "\u2028", "\u2029")):
        raise ValueError("entry must be a single line")


def main():
    validate_entry(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    with open(target, encoding="utf-8") as handle:
        if handle.read() != ENTRY_LINE + "\n":
            raise ValueError("written entry does not match the validated entry")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
