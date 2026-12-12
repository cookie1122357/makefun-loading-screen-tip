"""One line: the loading-screen tip real life should have shown."""

import os
from pathlib import Path

ENTRY = (
    "Tip: adulthood is mostly answering emails while your back makes "
    "dial-up noises; save often, hydrate, and never trust a progress "
    "bar that says 'almost there'."
)
LIMIT = 160


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
