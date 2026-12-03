# SPDX-License-Identifier: MIT
"""Late Line, Big Laugh entry (Akun 1).

One funny late-for-work excuse, written to entry.txt under
MAKEFUN_OUTPUT_DIR (or /output when unset). Pure stdlib, no network,
no clock, no randomness: identical bytes on every run.

Formula top-1 (§1): 2 short staccato sentences, setup -> beat ->
punch on the last clause, hyper-specific details (Bus 47, 7:12,
Gary the driver), zero em-dashes, concrete incident, no explaining
after the punchline. 127 characters.
"""

from pathlib import Path
import os

SENTENCES = [
    "Sorry I'm late.",
    "Bus 47 broke down at 7:12, the replacement died too, "
    "and Gary the driver just shrugged and walked home with us.",
]

LIMIT = 140


def compose(sentences):
    return " ".join(sentences)


def ensure_valid(text):
    size = len(text)
    if size < 1 or size > LIMIT:
        raise ValueError("entry must be 1-%d chars, got %d" % (LIMIT, size))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")


def destination():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def emit(text):
    data = text.encode("utf-8")
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise RuntimeError("entry.txt on disk differs from the entry")


def main():
    line = compose(SENTENCES)
    ensure_valid(line)
    emit(line)


if __name__ == "__main__":
    main()
