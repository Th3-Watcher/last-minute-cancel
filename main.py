"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Something came up. The something is my couch, the couch is winning, and honestly it earned this."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
