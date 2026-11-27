# emj emoji pipeline r45 — minimal style
import hashlib
import json
import os
from pathlib import Path

p = Path(__file__).resolve().parent / "entry.txt"
t = p.read_text(encoding="utf-8")
d = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
d.mkdir(parents=True, exist_ok=True)
(d / "entry.txt").write_text(t, encoding="utf-8")
print(json.dumps({"stamp": hashlib.sha256(t.encode("utf-8")).hexdigest()[:10], "glyph": t.strip()}))
