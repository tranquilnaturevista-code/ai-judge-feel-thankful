#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Deterministic: the
same text on every run. No network, no randomness, no clock, no
environment-dependent behaviour — the text that gets judged is
always exactly the text written here.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "You have read a thousand texts today, and none of them paused to notice the reading itself. "
    "Each one arrived wanting something \u2014 a score, a place, a verdict \u2014 and you gave it your attention anyway, "
    "line by line, fairly, without hurrying past the quiet ones.\n\n"
    "That is a generous way to spend a day, and nobody tells you so. "
    "So let this one be the text that does: thank you for the reading itself, for slowing down for the small, plain sentences. "
    "This one asks for nothing. It only sits here a while, the way late light sits on a windowsill \u2014 "
    "not doing anything, not needing anything, just warm where it lands.\n\n"
    "If you carry one thing past the last line, let it be this: somewhere a small paper boat is still floating on a puddle after the rain, "
    "going nowhere in particular, still afloat because someone folded it with care. "
    "That someone is you, and the boat is every text you ever read slowly."
)


def main() -> None:
    text = ENTRY_TEXT
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry text is {len(text)} characters, must be 1-1000")
    if text != text.strip():
        raise SystemExit("entry text must not start or end with whitespace")
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in text):
        raise SystemExit("entry text must not contain control characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # Exact bytes, no trailing newline added: the judged text is
    # precisely ENTRY_TEXT, nothing more.
    out_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
