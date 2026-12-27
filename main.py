#!/usr/bin/env python3
"""Make.fun entry: My Houseplant Died, One Sentence: Its Funniest Excuse.

The houseplant speaks for itself, petty and absurdly dignified: the
owner's note said "water sparingly", the neighbour read that as
"never", and the plant's response is to file a formal complaint with
the compost bin. Concrete details, a sharp twist at the end, no stock
plant puns, no pun on dying — one clean sentence that lands its joke
fast. This line (135 characters) was picked over seven other drafts.

The program writes exactly that one sentence to /output/entry.txt:
UTF-8, a single line, 1-200 characters, not only whitespace.
"""

import os
import sys

# The entry: one sentence, 135 characters.
ENTRY = (
    "You left a note saying 'water sparingly', which the neighbour "
    "read as 'never', so I have filed a formal complaint with the "
    "compost bin."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(entry: str) -> str | None:
    """Return an error message if `entry` breaks the gate, else None."""
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if not entry.strip():
        return "entry must not be only whitespace"
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        return (
            f"entry is {len(entry)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return None


def write_entry(entry: str, path: str) -> None:
    """Write `entry` plus a trailing newline to `path` as UTF-8."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    # The scorer reads this file as another user, so make it world-readable.
    os.chmod(path, 0o644)


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    write_entry(ENTRY, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
