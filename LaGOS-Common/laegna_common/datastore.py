"""Resolve data files: local data dir first, then cached download from upstream.

Small curated JSON lives in LaGOS-MCP/Claude/data. Large upstream files (lanes,
gosdb, sheepcounter.json) are NOT duplicated in git; they are fetched from their
source repo on first use (or ahead of time with scripts/sync_sources.py).
Env: LAEGNA_DATA_DIR (curated data), LAEGNA_CACHE_DIR (downloads).
"""
import json, os, urllib.request
from pathlib import Path

RAW = "https://raw.githubusercontent.com/tambetvali/{repo}/main/{path}"
UPSTREAM = {
    "sheepcounter.json": ("Laegna-Sheep-Counters", "SheepCounter1/sheepcounter.json"),
    "sheepcounter.js": ("Laegna-Sheep-Counters", "SheepCounter1/sheepcounter.js"),
    "octaves.json": ("Laegna-Sheep-Counters", "OctaveCounter/octaves.json"),
    "numbers.json": ("Laegna-Sheep-Counters", "InferenceCounter/numbers.json"),
    "lanecounter_lanes.json": ("Laegna-Sheep-Counters", "LaneCounter/lanes.json"),
}
for tier in ("gosdb", "gosdb-small", "gosdb-mini"):
    for f in ("lanes", "lanes_unflip", "canvas", "canvas_unflip"):
        UPSTREAM[f"{tier}/{f}.json"] = ("LaeGOS-Drivers-LaeAutomate", f"{tier}/{f}.json")

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("LAEGNA_DATA_DIR", ROOT / "LaGOS-MCP" / "Claude" / "data"))
CACHE_DIR = Path(os.environ.get("LAEGNA_CACHE_DIR", Path.home() / ".cache" / "laegna"))


def path_for(name):
    local = DATA_DIR / name
    if local.exists():
        return local
    cached = CACHE_DIR / name
    if cached.exists():
        return cached
    if name not in UPSTREAM:
        raise FileNotFoundError(name)
    repo, rel = UPSTREAM[name]
    url = RAW.format(repo=repo, path=urllib.request.quote(rel))
    cached.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=60) as r:
        cached.write_bytes(r.read())
    return cached


def load_json(name):
    return json.loads(path_for(name).read_text(encoding="utf8"))


def load_text(name):
    return path_for(name).read_text(encoding="utf8")


def fetch(repo, path, ttl_name=None):
    """Download any file from a tambetvali repo (cached). Returns text."""
    name = ttl_name or f"_raw/{repo}/{path}"
    cached = CACHE_DIR / name
    if not cached.exists():
        url = RAW.format(repo=repo, path=urllib.request.quote(path))
        cached.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=60) as r:
            cached.write_bytes(r.read())
    return cached.read_text(encoding="utf8")
