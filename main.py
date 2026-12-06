"""One Line, One Excuse: emit the judged studio-delay sentence."""

from pathlib import Path


ENTRY_TEXT = (
    "We have delayed our biggest game again: the credits listed the release date "
    "as a character, and it has now been written out."
)


def validate_entry(text: str) -> None:
    """Keep the submitted line within the competition's sentence limits."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must contain between 1 and 200 characters")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must contain exactly one sentence")


def main() -> None:
    validate_entry(ENTRY_TEXT)
    for destination in (Path("/output/entry.txt"), Path("output/entry.txt")):
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
