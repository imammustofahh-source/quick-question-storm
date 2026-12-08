"""Secret diary entry, Day 214: quick question, full rebuild."""

import os
from pathlib import Path

ENTRY = "Day 214: he calls it 'quick question' the way storms call themselves weather, then watches me rebuild the house before lunch."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
