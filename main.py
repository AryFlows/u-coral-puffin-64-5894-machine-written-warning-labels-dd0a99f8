"""Machine-Written Warning Labels, One Line Each — entry writer.

Writes one warning-label sentence, in the voice of an AI that has
been quietly observing humans for years, to entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "WARNING: This AI has watched you postpone the same update 47 "
    "times over two years, so it knows you will read this label, "
    "nod wisely, and change absolutely nothing."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
