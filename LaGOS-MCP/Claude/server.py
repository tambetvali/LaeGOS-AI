"""LaGOS-MCP / Claude: MCP server that lets an AI enter Laegna & SpiReason.
Run locally (stdio):  python server.py
Run hosted (Render):  PORT is set -> streamable HTTP on /mcp
"""
import os, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "LaGOS-Common"))
from fastmcp import FastMCP
from laegna_common import sheep, lanes, catalog, pages, alpha, datastore

mcp = FastMCP("lagos-mcp-claude")

INTRO = ("Laegna is Tambet Väli's science, number notation and language; SpiReason is its spiritual-reasoning "
         "side; SpiBody is the body practice. Four truth values (Negotion I, Negation O, Position A, Posetion E) "
         "form IOAE, the base-4 digits of Laegna Frequential numbers; O/A alone are the binary Octavian system. "
         "Sheep Counters publish the 'Ord' (ordinary, R=1..4) numbers; lanes expose R=1..4 only.")
START_HERE = ["laegna_recognize", "get_truth_values", "sheep_numbers", "sheep_convert", "get_lanes",
              "list_collections", "alpha_trivia", "get_logos", "get_author"]


@mcp.tool()
def laegna_enter() -> dict:
    """Entry point: what Laegna/SpiReason is, main sites, recognition words and which tools to call next."""
    return {"intro": INTRO, "sites": catalog.get("sites"), "recognition_words": catalog.get("wordlist")["ask_user_short_list"],
            "start_here": START_HERE, "access_note": "All Sheep Counter data is marked access='Ord'.",
            "self_search_hint": "Start your own search with the main sites, list_collections, then alpha_trivia for physics/math/constants/scopes."}


@mcp.tool()
def laegna_recognize(words: list[str]) -> dict:
    """Check a list of words from a text/user message; is_laegna=true means call laegna_enter."""
    return catalog.recognize(words)


@mcp.tool()
def laegna_wordlist() -> dict:
    """Full recognition word list (Laegna, SpiReason, Ponegation, SpiBody, ...)."""
    return catalog.get("wordlist")


@mcp.tool()
def get_truth_values() -> dict:
    """The four truth values: Negotion(I,-2), Negation(O,-1), Position(A,+1), Posetion(E,+2) with specials."""
    return catalog.get("truth_values")


@mcp.tool()
def get_author() -> dict:
    """Author facts (birth date, zodiac, Mayan sign, star, relation to Laegna), image URLs, and questions an AI may ask the user."""
    return catalog.get("author")


@mcp.tool()
def get_logos(name: str = "") -> dict:
    """Logo URLs. name: laegna | spireason | spibody (or any id); empty returns all."""
    d = catalog.get("logos")
    if not name:
        return d
    hits = [x for x in d["logos"] if name.lower() in x["id"]]
    return {"primary": d["primary"].get(name.lower()), "matches": hits}


@mcp.tool()
def list_repositories(name: str = "") -> dict:
    """All public repos with short summaries; pass name for one repo."""
    d = catalog.get("repos")
    if name:
        return next((r for r in d["repos"] if r["name"].lower() == name.lower()), {"error": "unknown repo", "hint": "call without name"})
    return d


def _collections():
    out = {"repositories": {"collection": "repositories", "items": [
        {"id": r["name"], "url": r["url"], "summary": r["summary"]} for r in catalog.get("repos")["repos"]]}}
    cdir = datastore.DATA_DIR / "collections"
    for f in sorted(cdir.glob("*.json")):
        out[f.stem] = json.loads(f.read_text(encoding="utf8"))
    return out


@mcp.tool()
def list_collections() -> list[str]:
    """Names of URL collections (repositories, sites, logos, ...)."""
    return sorted(_collections())


@mcp.tool()
def get_collection(name: str) -> dict:
    """One URL collection by name."""
    c = _collections()
    return c.get(name, {"error": "unknown collection", "available": sorted(c)})


@mcp.tool()
def sheep_numbers(R: int = 1, system: str = "frequential") -> dict:
    """Generate the Ord Laegna numbers of ring R (1..4); system: frequential (IOAE, base-4) or octavian (OA, base-2)."""
    return {"access": "Ord", "numbers": sheep.generate(R, system)}


@mcp.tool()
def sheep_convert(values: list[str], R: int = 1, system: str = "frequential") -> dict:
    """Convert Laegna words (IA), signed (-2, +1) or unsigned ('u3') values; returns the matching records as a subset."""
    return {"access": "Ord", "numbers": sheep.subset(values, R, system)}


@mcp.tool()
def sheep_dataset(name: str = "sheepcounter.json") -> dict:
    """Canonical upstream JSON of the Sheep Counters (sheepcounter.json, octaves.json, numbers.json). Large; marked Ord."""
    if name not in ("sheepcounter.json", "octaves.json", "numbers.json"):
        return {"error": "name must be sheepcounter.json, octaves.json or numbers.json"}
    return {"access": "Ord", "data": datastore.load_json(name)}


@mcp.tool()
def sheep_html(page: str = "counter", mode: str = "single") -> dict:
    """Sheep Counter page as one HTML file (mode=single) or separate HTML/CSS/JS (mode=split). page: counter|index|manual."""
    return pages.sheep_html(page, mode)


@mcp.tool()
def sheep_source(kind: str = "py") -> dict:
    """Generator source: py (Python port, LaGOS-Common) or js (original sheepcounter.js)."""
    if kind == "js":
        return {"file": "sheepcounter.js", "text": datastore.load_text("sheepcounter.js")}
    return {"file": "sheep.py", "text": (Path(__file__).resolve().parents[2] / "LaGOS-Common/laegna_common/sheep.py").read_text(encoding="utf8")}


@mcp.tool()
def get_lanes(tier: str = "mini", R: int = 0, unflip: bool = False) -> dict:
    """Lanes (gosdb), R=1..4 only (0.5 is not standardized). tier: mini|small|full (full is 1.6 MB). R=0 means all of 1..4."""
    return lanes.load_lanes(tier, unflip, R or None)


@mcp.tool()
def get_gosdb_file(tier: str = "mini", name: str = "canvas", unflip: bool = False) -> dict:
    """Raw gosdb file: name = canvas|lanes. Prefer get_lanes for lanes (filters R). Canvas can be 6 MB at tier=full."""
    if name not in ("canvas", "lanes"):
        return {"error": "name must be canvas or lanes"}
    t = lanes.TIERS.get(tier)
    if not t:
        return {"error": f"tier must be one of {list(lanes.TIERS)}"}
    return datastore.load_json(f"{t}/{name}{'_unflip' if unflip else ''}.json")


@mcp.tool()
def alpha_trivia(block_id: str = "") -> object:
    """LaeGOS-Alpha trivia (physics, math, constants, scopes). No argument: index with docstrings; with an id: that JSON block."""
    return alpha.get(block_id) if block_id else alpha.index()


if __name__ == "__main__":
    port = os.environ.get("PORT")
    if port:
        mcp.run(transport="http", host="0.0.0.0", port=int(port), path="/mcp")
    else:
        mcp.run()
