"""One-line Yelp review, written by the instant noodles themselves."""


def build_entry() -> str:
    """Compose the single-line review."""
    rating = "Two stars."
    scene = "Third 2 a.m. this week he cooks me in the unwashed mug, apologizes to nobody,"
    payoff = "and still expects me to fix the sleep he refused."
    return f"{rating} {scene} {payoff}"


def validate(entry: str) -> str:
    """Enforce the entry contract: one line, 1-199 chars, real content."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    return entry


def main() -> None:
    import os

    entry = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
