"""Deterministic one line entry writer."""

from pathlib import Path


class Entry:
    def __init__(self, fragments):
        self.text = " ".join(fragments)

    def validate(self):
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("entry must be a single line")
        if not 1 <= len(self.text) <= 200:
            raise ValueError("entry length must be between 1 and 200 characters")
        return self.text


FRAGMENTS = (
    "Auntie's beef rendang tastes like home:",
    "she lets it catch on the pot bottom until dark and oily,",
    "scrapes that caramelised crust back in,",
    "then eats the last spoonful as quality control.",
)


def main():
    line = Entry(FRAGMENTS).validate()
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
