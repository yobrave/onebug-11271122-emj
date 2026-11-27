# emj emoji courier - u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35
# round 1127-1122: one symbol, no spaces, staged for the judge's tray.
import json, os, sys

DEN = os.path.dirname(os.path.abspath(__file__))


def scoop():
    with open(os.path.join(DEN, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def looks_single(t):
    if not t:
        return "empty"
    if any(c.isspace() for c in t):
        return "whitespace inside"
    if all(ord(c) < 128 for c in t):
        return "plain ascii, no symbol"
    return None


def set_down(t):
    spot = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(spot, exist_ok=True)
    path = os.path.join(spot, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t + "\n")
    return path


def main():
    t = scoop()
    flaw = looks_single(t)
    if flaw:
        print(json.dumps({"ok": False, "flaw": flaw}))
        return 1
    path = set_down(t)
    print(json.dumps({"ok": True, "pick": t, "path": path,
                      "bounty": "u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35",
                      "kind": "one emoji", "round": "1127-1122"}))
    return 0


sys.exit(main())
