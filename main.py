"""Empty Mug, 3 PM: The Refill Text — make.fun entry.

Writes one witty text (at most 159 characters) from an empty desk mug
begging its owner for an afternoon refill to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

TEXT = (
    "It's 3 PM. I'm an empty mug and my ring stain looks like a sad "
    "crop circle. Please refill me before your spreadsheet notices "
    "I've given up."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 159 characters, not only white space.
    assert 1 <= len(TEXT) <= 159 and TEXT.strip(), len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
