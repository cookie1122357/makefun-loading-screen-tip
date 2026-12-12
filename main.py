"""One line: the loading-screen tip real life should have shown."""

import os
from pathlib import Path

ENTRY = (
    "Tip: real life has no autosave, the tutorial lied, and the final "
    "boss is an email marked urgent; drink water and check your "
    "inventory before Monday."
)
LIMIT = 160


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
