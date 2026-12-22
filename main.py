"""Boarding Pass or 2FA.

One line about a phone at 3% forced to choose between a boarding pass, a
2FA code, and the flashlight, written to the entry file.
"""

from pathlib import Path

MESSAGE = (
    "3% left: I can show your boarding pass or your 2FA code, but the "
    "flashlight you just turned on has chosen violence."
)
LIMIT = 140
OUTBOX = Path("/output/entry.txt")


def guard(text: str) -> None:
    """Reject anything that is not one tidy line within the limit."""
    if not text.strip():
        raise ValueError("the line is empty")
    if len(text) > LIMIT:
        raise ValueError(f"line runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("line has stray edge whitespace")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise ValueError("line must stay on one line")
    if "  " in text:
        raise ValueError("line has a double space")


def send() -> None:
    """Write the line to the entry file and read it back to verify."""
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored line does not match the source")
    print(f"line stored: {len(MESSAGE)} of {LIMIT} chars, {len(MESSAGE.split())} words")


if __name__ == "__main__":
    send()  # one line, verified on read-back
