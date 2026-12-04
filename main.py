#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun program/v1 entry.

Writes a single newspaper headline to /output/entry.txt.

The headline is a fixed, original string chosen after duelling ten
candidate headlines against the judge's rubric (on-subject first, then
funniest, then sharpest, then real newspaper voice, then one line with
no explanation). The program is fully deterministic: same input, same
bytes, every run. Python 3 standard library only; no network, no
environment secrets, no reading of anything outside this repository.
"""

import os

ENTRY = (
    "Crypto Dead at 17: Survived by 40,000 Worthless Coins "
    "and One Guy Still Saying 'Buy the Dip'"
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1 to 200 characters, not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
