"""Refresh LaGOS-MCP/Claude/data/repos.json from the GitHub API (set GITHUB_TOKEN to avoid rate limits).
Keeps existing short summaries when GitHub has no description."""
import json, os, sys, urllib.request
from pathlib import Path
data = Path(__file__).resolve().parents[2] / "LaGOS-MCP/Claude/data/repos.json"
old = {r["name"]: r for r in json.loads(data.read_text(encoding="utf8"))["repos"]}
out, page = [], 1
while True:
    req = urllib.request.Request(f"https://api.github.com/users/tambetvali/repos?per_page=100&page={page}&sort=created&direction=asc")
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    batch = json.load(urllib.request.urlopen(req))
    if not batch: break
    for r in batch:
        prev = old.get(r["name"], {})
        out.append({"name": r["name"], "url": r["html_url"], "created": r["created_at"][:7],
                    "summary": r["description"] or prev.get("summary", "")})
    page += 1
doc = json.loads(data.read_text(encoding="utf8")); doc["repos"] = out
data.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf8")
print(len(out), "repos written", file=sys.stderr)
