#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

The excuse gives the lateness an absurd employer (a six-year-old), an
absurd job (the tooth fairy's getaway driver), and a final twist in the
payment terms (loose change and secrets). Writes the line to
/output/entry.txt and prints it to stdout.
"""

import os

ENTRY = (
    "Sorry I'm late—a six-year-old hired me as the tooth fairy's "
    "getaway driver; she pays in loose change and secrets."
)
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate.

    The gate accepts UTF-8 text of 1 to 200 characters, not only white
    space; this entry is one line and one sentence, 113 characters.
    """
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-200 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.endswith(".") and entry.count(".") == 1, "one sentence only"
    assert "!" not in entry and "?" not in entry, "one sentence only"
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
