from pathlib import Path

JOKE = (
    "My robot vacuum moved in rent-free, sleeps on its charger, and leaves "
    "passive-aggressive notes: 'Cleaned your crumbs. Again. Rent's due in batteries.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
