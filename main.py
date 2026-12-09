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


def main():
    if not 1 <= len(ENTRY_LINE) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY_LINE)} characters; limit is {CHAR_LIMIT}"
        )
    if "\n" in ENTRY_LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
