import json, os, pathlib

def stamp(outdir, payload):
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "entry.txt").write_bytes(payload)

def main():
    cfg = {"limit": 8, "min": 1, "file": "entry.txt"}
    here = pathlib.Path(__file__).resolve().parent
    blob = (here / cfg["file"]).read_bytes()
    text = blob.decode("utf-8").strip()
    fits = cfg["min"] <= len(text) <= cfg["limit"]
    if fits:
        stamp(pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"), blob)
    print(json.dumps({"emoji": text, "fits": fits, "len": len(text)}))

if __name__ == "__main__":
    main()
