"""One-line Yelp review from a tired but fond packet of noodles."""

from pathlib import Path


def rating() -> str:
    return "★★☆☆☆"


def tonight() -> str:
    return "2:17am, fourth packet this week:"


def wallet() -> str:
    return "he refreshed his bank app twice ($3.12), skipped the egg,"


def thrift() -> str:
    return "saved half my seasoning for tomorrow,"


def landing() -> str:
    return "then whispered 'payday Friday' like I needed hope."


def entry() -> str:
    parts = [rating(), tonight(), wallet(), thrift(), landing()]
    return " ".join(parts)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip() or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    return text


def main() -> None:
    text = validate(entry())
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
