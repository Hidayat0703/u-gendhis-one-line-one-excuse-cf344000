from pathlib import Path


ENTRY = (
    "We have delayed our biggest game again: the credits listed the release date "
    "as a character, and it has now been written out."
)


def main() -> None:
    for destination in (Path("/output/entry.txt"), Path("output/entry.txt")):
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
