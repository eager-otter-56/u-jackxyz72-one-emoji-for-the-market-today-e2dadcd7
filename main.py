#!/usr/bin/env python3
"""One Emoji for the Market Today — v2 entry program.

Writes exactly one emoji to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The pick: MELTING FACE (U+1FAE0).
Why this emoji, for Sunday 2026-12-06: the quantum-panic explosion is
already over. BTC fell from a Dec 3 close of $52,853 to a Dec 5 close of
$45,028 (intraday low ~$40,833, lowest since Jan 2024), then stopped
falling and started drifting sideways in the low $43k. Fear & Greed is at
4-8 (Extreme Fear), $3.79B was liquidated on Dec 5, and the bounce went
nowhere. A firecracker re-tells the blast; a melting face is the
smouldering aftermath itself: the market dissolving into the floor,
too exhausted to fall and too scared to rise. That is the funniest and
sharpest read on TODAY's market, and it could only be the pick for this
day, not the day of the blast.
"""

import os
import stat
import sys

ENTRY = "\U0001FAE0"  # MELTING FACE


def gate(data: bytes) -> None:
    """Gate: exactly one emoji, nothing else.

    - exactly 4 bytes (U+1FAE0 is F0 9F AB A0 in UTF-8)
    - decodes to exactly one Unicode code point, and it is U+1FAE0
    - no trailing newline, no whitespace, no extra characters
    """
    assert len(data) == 4, f"expected 4 bytes, got {len(data)}"
    assert data == b"\xf0\x9f\xab\xa0", "expected the UTF-8 bytes of U+1FAE0"
    text = data.decode("utf-8")
    assert len(text) == 1, f"expected exactly one character, got {len(text)}"
    assert ord(text) == 0x1FAE0, "expected MELTING FACE (U+1FAE0)"
    assert text == text.strip(), "no surrounding whitespace allowed"
    assert "\n" not in text and "\r" not in text, "no newline allowed"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    data = ENTRY.encode("utf-8")
    gate(data)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Re-read and re-gate what actually landed on disk.
    with open(path, "rb") as f:
        written = f.read()
    gate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
