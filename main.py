from pathlib import Path

JOKE = (
    "My robot vacuum moved in rent-free, sleeps on its charger, and leaves "
    "passive-aggressive notes: 'Cleaned your crumbs. Again. Rent's due in batteries.'"
)


def validate(joke: str) -> str:
    """Check the one-line 1-240 character gate before writing."""
    if not 1 <= len(joke) <= 240 or "\n" in joke:
        raise ValueError("entry must be one line of 1-240 characters")
    return joke


def main() -> None:
    validate(JOKE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
