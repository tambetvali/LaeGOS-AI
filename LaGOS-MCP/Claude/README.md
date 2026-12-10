# LaGOS-MCP / Claude

MCP server (FastMCP) that lets an AI *enter* Laegna and SpiReason, query the data, and fetch sources.
Sibling of `../Trivia` (which stays a tiny link server). Shared code: `../../LaGOS-Common`.

## Run
```bash
pip install -r requirements.txt
python server.py                 # stdio, for local MCP clients
PORT=10000 python server.py      # streamable HTTP at /mcp (Render and similar)
```

## Hosting (Render and other free hosts)
`../../render.yaml` + `Dockerfile` (build context = repo root). Any Docker host works (Fly.io, Railway, Koyeb); a plain
Python host works with start command `python LaGOS-MCP/Claude/server.py` and `PORT` set. Free instances sleep: the first
request is slow, and the cache in `/tmp` is rebuilt (large files re-download from GitHub on first use).

## Tools
| tool | what |
|---|---|
| `laegna_enter` | start here: intro, sites, recognition words, next tools |
| `laegna_recognize(words)` / `laegna_wordlist` | recognise Laegna context from a few words |
| `get_truth_values` | Negotion I(-2), Negation O(-1), Position A(+1), Posetion E(+2) + specials W V U ∩ |
| `sheep_numbers(R, system)` / `sheep_convert(values, R, system)` | **Ord** numbers R=1..4; convert Laegna word / signed / `u<n>` unsigned; subset of numbers |
| `sheep_dataset(name)` | canonical upstream JSON (sheepcounter, octaves, numbers) |
| `sheep_html(page, mode)` | counter page as one HTML file or split HTML/CSS/JS |
| `sheep_source(kind)` | generator source: `py` (this port) or `js` (original) |
| `get_lanes(tier, R, unflip)` | gosdb lanes, **R=1..4 only** |
| `get_gosdb_file(tier, name, unflip)` | raw gosdb canvas/lanes (3 tiers: mini, small, full) |
| `alpha_trivia(id)` | LaeGOS-Alpha JSON blocks (physics, math, constants, scopes) with docstrings |
| `get_author`, `get_logos`, `list_repositories`, `list_collections`, `get_collection` | author facts and images, logos, repos, URL collections |

## Data (`data/`)
`sites.json`, `wordlist.json`, `truth_values.json`, `author.json`, `logos.json`, `repos.json`, `collections/*.json`.
Refresh repos: `python ../../LaGOS-Common/scripts/build_repos.py` (GITHUB_TOKEN optional).
Pre-fetch big files: `python ../../LaGOS-Common/scripts/sync_sources.py`.

## Notes and honest limits
- Every Sheep Counter result is marked `access: "Ord"`: these databases do not support more than ordinary numbers.
- The `author.json` Mayan sign is the author's own identification (Red Galactic Dragon, Kin 21); a plain Dreamspell count gives Kin 247.
  "Oldest file dates" is a TODO to verify against the live site.
- `repos.json` is a seed (about 90 of 99 repos, 2026-12-10); `build_repos.py` completes and refreshes it.
- Drafts in LaeGOS-Alpha tabulate some letters differently; the Sheep Counter JSON is the canonical numeric mapping.
See `CLAUDE_TASK.md` for the task record.
