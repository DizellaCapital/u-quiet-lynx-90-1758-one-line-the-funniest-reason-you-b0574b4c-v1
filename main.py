"""Late Today v1: the luggage institution.

Deterministic: one fixed line, no randomness, clock, network, or input.
Kindness-trap scene: two bags, 9:58 to 10:40, flat institutional ending.
108 bytes, inside the 1-200 character gate, tight for the size tie-break.
Packaging revision: output proof re-verified in an empty directory,
entry text unchanged byte for byte.
"""

import os
from pathlib import Path

EXCUSE = (
    "I offered to watch a stranger's 2 bags at 9:58 for one minute; "
    "it's 10:40 and I'm now a luggage institution."
)
LIMIT = 200


def cleaned(line):
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) > LIMIT or len(line.encode("utf-8")) > LIMIT:
        raise ValueError("excuse over limit")
    if "\n" in line or "\r" in line or line != line.strip() or "  " in line:
        raise ValueError("excuse must be one clean line")
    return line


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(cleaned(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
