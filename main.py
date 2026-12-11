"""Funniest Error Message for Real Life Wins — R2 entry.

Writes a single-sentence error message (one everyday problem, one
realistic deadpan error code that feeds the joke) to /output/entry.txt.
Stdlib only.
"""

import os

ENTRY = (
    "ERR_VEND_402: the vending machine took your dollar, kept your chips, "
    "and thanked you for the donation."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
