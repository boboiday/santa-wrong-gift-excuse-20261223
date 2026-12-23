"""Santa's excuse for the wrong gift, delivered from the sleigh."""

from pathlib import Path

EXCUSE = (
    "Ho ho — sorry, lad! The elves printed my list so tiny "
    "that 'puppy' looked exactly like 'plunger'."
)


def main() -> None:
    # Even a flustered Santa must fit his apology on one gift tag,
    # so the line and its trailing newline together stay within
    # the 200-character limit the judges allow him.
    assert 1 <= len(EXCUSE) + 1 <= 200, (
        "This excuse will not fit on the gift tag, "
        "and the reindeer are already stamping to leave!"
    )

    payload = EXCUSE + "\n"
    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(payload, encoding="utf-8")
    except OSError:
        # No writable /output here (local run): drop the tag beside
        # this script instead of losing it down a chimney.
        fallback_path = Path(__file__).resolve().parent / "entry.txt"
        fallback_path.write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
