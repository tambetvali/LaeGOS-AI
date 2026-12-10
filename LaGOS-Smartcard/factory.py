"""Smartcard factory: builds compact cards (JSON / Markdown / HTML) from the same
catalog and Sheep Counter code the MCP server uses (LaGOS-Common).

  python factory.py truth_value A
  python factory.py number +2 --R 2
  python factory.py repo LaeLane --format md
  python factory.py logo spibody --format html
  python factory.py author
"""
import argparse, html, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "LaGOS-Common"))
from laegna_common import catalog, sheep


def card(kind, key="", R=1, system="frequential"):
    if kind == "truth_value":
        v = next(x for x in catalog.get("truth_values")["values"] if key.upper() in (x["letter"], x["name"].upper()))
        return {"kind": kind, "title": f'{v["name"]} ({v["letter"]})', "summary": v["description"],
                "facts": {"signed": v["signed"], "unsigned": v["unsigned"], "access": "Ord"}, "links": []}
    if kind == "number":
        n = sheep.convert(key, R, system)
        return {"kind": kind, "title": f'{n["laegna"]} (R={R}, {system})', "summary": f'signed {n["signed_text"]}, unsigned {n["unsigned"]}',
                "facts": {k: n[k] for k in n if k in ("complex", "kind", "access")}, "links": []}
    if kind == "repo":
        r = next(x for x in catalog.get("repos")["repos"] if x["name"].lower() == key.lower())
        return {"kind": kind, "title": r["name"], "summary": r["summary"], "facts": {"created": r["created"]}, "links": [r["url"]]}
    if kind == "logo":
        d = catalog.get("logos")
        url = d["primary"].get(key.lower()) or next(x["url"] for x in d["logos"] if key.lower() in x["id"])
        return {"kind": kind, "title": f"{key} logo", "summary": "Laegna logo gallery", "facts": {}, "links": [url], "image": url}
    if kind == "author":
        a = catalog.get("author")
        return {"kind": kind, "title": a["name"], "summary": a["relation_to_laegna"],
                "facts": {k: a[k] for k in ("birth_date", "western_zodiac", "ruling_planet", "star")}, "links": a["images"][:1],
                "image": a["images"][0]}
    raise SystemExit(f"unknown kind {kind}")


def render(c, fmt):
    if fmt == "json":
        return json.dumps(c, ensure_ascii=False, indent=1)
    facts = "\n".join(f"- **{k}**: {v}" for k, v in c["facts"].items())
    if fmt == "md":
        img = f'![{c["title"]}]({c["image"]})\n\n' if c.get("image") else ""
        return f'# {c["title"]}\n\n{img}{c["summary"]}\n\n{facts}\n' + "".join(f"\n<{u}>" for u in c["links"])
    e = html.escape
    img = f'<img src="{e(c["image"])}" alt="" style="max-width:100%">' if c.get("image") else ""
    li = "".join(f"<li><b>{e(k)}</b>: {e(str(v))}</li>" for k, v in c["facts"].items())
    return (f'<article style="font:16px sans-serif;border:1px solid #ccc;border-radius:12px;padding:1em;max-width:28em">'
            f'<h2>{e(c["title"])}</h2>{img}<p>{e(c["summary"])}</p><ul>{li}</ul></article>')


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind"); ap.add_argument("key", nargs="?", default="")
    ap.add_argument("--R", type=int, default=1); ap.add_argument("--system", default="frequential")
    ap.add_argument("--format", default="json", choices=["json", "md", "html"])
    a = ap.parse_args()
    print(render(card(a.kind, a.key, a.R, a.system), a.format))
