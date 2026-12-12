"""Entry program for the honest restart-popup one-liner bounty.

Running this file saves the joke to entry.txt inside the folder named
by MAKEFUN_OUTPUT_DIR (falling back to /output) and echoes it.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required: your 40 unsaved tabs, half-written email and "
    "that one form from 2019 will now close so we can install a font "
    "you will never use."
)
MAX_CHARS = 199


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must stay on a single line, unpadded")


def write_entry(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
