#!/usr/bin/env python3
"""One Funny Line — make.fun bounty entry (program/v1, stdlib only).

Writes a single original one-liner to /output/entry.txt.

The line:
    I told my therapist my smart speaker is always listening;
    she said, 'At least someone is,' and charged me for the hour.

Setup: confiding a modern privacy anxiety to a therapist.
Payoff: the therapist reframes surveillance as being heard —
then bills for the hour. Two beats, one sentence, 119 characters.
"""

import os

LINE = (
    "I told my therapist my smart speaker is always listening; "
    "she said, 'At least someone is,' and charged me for the hour."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not whitespace only.
    # The file must hold exactly the line: no trailing newline, so the
    # judged text is byte-identical to LINE.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be whitespace only"
    assert len(LINE.encode("utf-8")) <= 200, "line must fit 200 bytes"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
