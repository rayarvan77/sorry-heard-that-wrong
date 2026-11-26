"""One-line apology from a smart speaker that misheard its owner.

The entry is a single line of at most 140 characters: the apology a
smart speaker gives after hearing "call Dad" as "call the dead". The
program prints the line and writes it to /output/entry.txt, asserting
it stays one line within the limit. Python 3.13, standard library only.
"""

from pathlib import Path

LINE = (
    "Sorry \u2014 I heard 'call Dad' as 'call the dead,' so I lit a candle, "
    "played a hymn, and your father is now very confused on the phone."
)

MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE, "the line must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    print(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Best effort: the printed line is the entry when /output is absent.
        pass


if __name__ == "__main__":
    main()
