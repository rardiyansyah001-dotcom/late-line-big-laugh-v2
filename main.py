"""One funny late-to-work excuse, written to the entry file.

The excuse is a single UTF-8 line of 86 characters. Running this
module writes it to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR
when that variable is set.
"""

import os
from pathlib import Path

EXCUSE = "My neighbour's parrot learned my alarm sound and has been cancelling it since Tuesday."


def _checked(text):
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on one line")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the excuse must not be blank")
    if any(ord(ch) < 32 for ch in cleaned):
        raise ValueError("the excuse must not contain control characters")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError("the excuse must be 1-140 characters")
    return cleaned


def main():
    line = _checked(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
