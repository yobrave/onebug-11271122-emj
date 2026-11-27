"""r44 emj entry: one emoji naming the dream vacation, cap 8 characters."""

import json
import os
from pathlib import Path

BOUNTY = "u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35"
ROOM = 8

def deliver():
    mark = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    left = ROOM - len(mark)
    while left < 0:
        print(json.dumps({"emoji_ok": False, "over_by": -left, "bounty": BOUNTY}))
        raise SystemExit(2)
    bay = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    (bay / "entry.txt").write_text(mark + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"emoji_ok": True, "chars": len(mark), "left": left, "bay": bay.name, "postcard": "overwater-bungalow"}))

deliver()

STAMP = "r44-emj"
print(json.dumps({"stamp": STAMP, "final": True}))
