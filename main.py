# emj postcard relay r47 — minimal relay
import json
import os
import uuid
from pathlib import Path

TINY_CAP = 8


def forward():
    spot = Path(__file__).resolve().parent
    glyph = (spot / "entry.txt").read_text(encoding="utf-8")
    if len(glyph) > TINY_CAP:
        raise SystemExit("postcard oversized")
    if not glyph.strip():
        raise SystemExit("empty postcard")
    dock = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "dock")
    dock.mkdir(parents=True, exist_ok=True)
    (dock / "entry.txt").write_text(glyph, encoding="utf-8")
    return {"stamp": uuid.uuid5(uuid.NAMESPACE_URL, glyph).hex[:10], "glyph_pts": len(glyph), "dock": str(dock)}


print(json.dumps(forward(), ensure_ascii=True))
