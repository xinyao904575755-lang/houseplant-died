#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse (make.fun entry).

Writes a single-sentence excuse from a houseplant that died while its
owner was on holiday to /output/entry.txt, UTF-8, 1-200 characters,
not only whitespace.

The line (135 chars) was picked over seven other drafts: it is the
plant's own voice, petty and absurdly dignified — the owner's note said
"water sparingly", the neighbour read that as "never", and the plant's
response is to file a formal complaint with the compost bin. Concrete
details (the note, the neighbour, the misreading), a sharp twist at the
end, no stock plant puns, no pun on dying, one clean sentence that
lands its joke fast.
"""

import os
import sys

LINE = (
    "You left a note saying 'water sparingly', which the neighbour "
    "read as 'never', so I have filed a formal complaint with the "
    "compost bin."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} characters, must be 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
