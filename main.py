"""One-line mosquito entry: writes the line to /output/entry.txt."""

from pathlib import Path

LINE = "3:07 a.m., behind your left curtain rod: I bit the mole on your ankle—room service, no tip needed."


def main() -> None:
    # Gate checks: one line, at most 100 characters, naming the time
    # (3:07 a.m.), the place in the room (left curtain rod) and the
    # bite spot (the mole on your ankle).
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    for anchor in ("3:07 a.m.", "curtain rod", "mole on your ankle"):
        assert anchor in LINE, anchor
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
