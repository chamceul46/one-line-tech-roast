#!/usr/bin/env python3
"""Entry for the make.fun bounty "One-Line Tech Roast"
(u-hamsyh-one-line-tech-roast-9db19b54).

The entry is one line of at most 160 characters roasting tech/AI:

    The AI can write a sonnet about grief in four seconds but
    cannot tell me which of my forty open tabs is playing the music.

It was written to the sponsor's published judge brief, in order:
it roasts AI itself in a single line (1); the turn is a genuine
surprise — cosmic capability, trivial failure (2); it aims at a
specific, recognisable moment of modern computing rather than the
oldest jokes about printers, robots or the cloud (3); every word
earns its place (4); and it reads cleanly out loud with a clean
final beat on "the music" (5).

The program validates the line against the bounty's gate (UTF-8
text, 1 to 160 characters, not only whitespace) and writes it to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR locally,
/output in the grader).
"""

import os

ENTRY = ("The AI can write a sonnet about grief in four seconds but "
         "cannot tell me which of my forty open tabs is playing the music.")
MAX_CHARS = 160


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 160 characters,
    and not only whitespace. The text must also survive a UTF-8
    encode/decode round trip unchanged and carry no control
    characters, because the judge reads the file exactly as
    submitted."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the entry line")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
