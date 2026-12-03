# SPDX-License-Identifier: MIT
"""Late Line, Big Laugh entry (Akun 1) — one funny late-for-work excuse.

Writes a single line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Pure stdlib, no network, no clock, no randomness: same bytes every run.

Why this line: first person, one concrete scene, three beats of
escalation (bus breaks, replacement breaks, driver gives up too), and
the twist lands on the last words — a deadpan reframe, no exclamation,
nothing after the punchline. 125 characters, inside the 1-140 gate.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — the bus broke down, the replacement bus broke down, and the driver is now walking with us out of solidarity."

MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d chars, got %d" % (MAX_CHARS, len(LINE)))
    if LINE.strip() == "":
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    target = out / "entry.txt"
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise RuntimeError("entry.txt on disk differs from the entry")


if __name__ == "__main__":
    main()
