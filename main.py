# emj r3 — emoji gate, unicodedata style
import json
import os
import unicodedata

EMOJI_ROOM = 8


def board_passport():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    fd = open(src, encoding="utf-8")
    try:
        return fd.read().strip()
    finally:
        fd.close()


def weigh(passport):
    glyphs = [c for c in passport if not unicodedata.category(c) in ("Zs",)]
    return len(glyphs), len(passport)


def deliver(passport):
    land = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(land, exist_ok=True)
    with open(os.path.join(land, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(passport)


def main():
    p = board_passport()
    deliver(p)
    glyphs, units = weigh(p)
    print(json.dumps({"glyphs": glyphs, "bytes": units, "room": EMOJI_ROOM, "cleared": 0 < units <= EMOJI_ROOM}))


if __name__ == "__main__":
    main()
