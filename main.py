#!/usr/bin/env python3
"""One Emoji for the Market Today — entry writer.

Writes exactly one emoji (U+1F9E8 FIRECRACKER) to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). No trailing newline: the brief
requires exactly one emoji and nothing else.

The pick: Dec 5, 2026 the market was blown up by the quantum bomb —
NSA/Cloudflare post-quantum warnings, BTC -16.7% on the day to $42,494
after touching $40,833, ~$3.79B liquidated. A firecracker is the
quantum bomb itself: the cause, not just the effect.
"""

import os
import sys

EMOJI = "\U0001f9e8"  # FIRECRACKER — the quantum bomb that blew the market up


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate assertions: exactly one emoji, nothing else.
    assert len(EMOJI) == 1, f"entry must be exactly one character, got {len(EMOJI)}"
    assert 1 <= len(EMOJI) <= 280, "entry outside the 1-280 character gate"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    # Read-back verification: bytes and mode.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == EMOJI.encode("utf-8"), "entry bytes mismatch"
    assert b"\n" not in raw, "entry must contain no newline"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry mode is not 0644"
    print(f"wrote {path}: {EMOJI!r} ({len(raw)} bytes)")


if __name__ == "__main__":
    main()
