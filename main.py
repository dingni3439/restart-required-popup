"""One-line entry for make.fun bounty u-bryanphan-restart-required-to-update-the-honest-one-38780de7 (max 199 characters).

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The line is 146 characters, inside the
competition's 1-199 character gate, and a single line.
"""

import os

LINE = 'Restart required: your 40 unsaved tabs, half-written email and that one form from 2019 will now close so we can install a font you will never use.'

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE == LINE.strip(), "line must fit the 1-199 gate on one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
