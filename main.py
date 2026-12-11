"""Phone Dies at 1%: one-line joke entry.

Writes a single joke line about a phone dying at 1% battery to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
Python 3.13, standard library only.
"""

import os
from pathlib import Path

JOKE = "My phone died at 1% right after I sent 'on my way,' so now I'm late, unreachable, and technically a liar."

MAX_CHARS = 140


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"joke is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "joke must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character and the
    # entry must be exactly one line, so write the line verbatim.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
