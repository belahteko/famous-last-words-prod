from pathlib import Path

ENTRY = "Enabling it for 1% of users first—everyone whose ID contains a digit. A cautious, controlled rollout."


def main() -> None:
    # Gate: exactly one line of 1-140 characters.
    assert 1 <= len(ENTRY) <= 140, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"

    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
