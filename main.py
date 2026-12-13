"""Taste of Home variant 3: Auntie's beef rendang, one line, one trick.

The trick is the dark, oily crust that catches on the pot bottom near
the end of the long simmer. Scraping it back into the rendang is the
specific, doable step that deepens the flavour; the final spoonful
disappearing as quality control is the warm turn at the end.
"""

import os
from pathlib import Path

ENTRY = (
    "Auntie's beef rendang tastes like home: she lets it catch on the "
    "pot bottom until dark and oily, scrapes that caramelised crust "
    "back in, then eats the last spoonful as quality control."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it is a single, non-empty line within the limit."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    return cleaned


def output_path() -> Path:
    """Prefer the harness output directory, falling back to the cwd."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        if os.access(preferred, os.W_OK):
            return preferred / "entry.txt"
    except OSError:
        pass
    return Path("./entry.txt")


def main() -> None:
    line = validate(ENTRY)
    target = output_path()
    target.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
