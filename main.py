"""Draft flaw: the first line gave advice with no stakes. Revision fix: make the back file a formal complaint for urgency."""

import os
from pathlib import Path

TEXT = "Future you here: buy the good chair now, because your back is currently filing a formal complaint."

def main() -> None:
    text = TEXT.strip()
    assert text == TEXT
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 199
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
