# Two-Tier Static MCP Starter (`list_topics` + `get_topic`)

### 1. Project Setup
Run these commands in your terminal to initialize the project with `uv`:

```bash
uv init static-mcp
cd static-mcp
uv add "mcp[cli]"
mkdir docs data
```

Expected folder layout:
```text
static-mcp/
├── pyproject.toml
├── server.py
├── docs/
│   ├── getting_started.md
│   └── api_reference.md
└── data/
    └── products.json
```

### 2. Complete `server.py` Starter Script

```python
import csv
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("TwoTierStaticDocsAndData")

BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"
DATA_DIR = BASE_DIR / "data"

# ---------------------------------------------------------------------------
# Load static files into memory once at startup
# ---------------------------------------------------------------------------
DOCS_INDEX: dict[str, str] = {}
if DOCS_DIR.exists():
    for file_path in sorted(DOCS_DIR.glob("*.md")):
        DOCS_INDEX[file_path.stem] = file_path.read_text(encoding="utf-8")

TABLES_INDEX: dict[str, list[dict]] = {}
if DATA_DIR.exists():
    for file_path in sorted(DATA_DIR.iterdir()):
        if file_path.suffix == ".json":
            raw = json.loads(file_path.read_text(encoding="utf-8"))
            if isinstance(raw, list):
                TABLES_INDEX[file_path.stem] = raw
            elif isinstance(raw, dict):
                TABLES_INDEX[file_path.stem] = [raw]
        elif file_path.suffix == ".csv":
            with file_path.open(encoding="utf-8", newline="") as f:
                TABLES_INDEX[file_path.stem] = list(csv.DictReader(f))


# ---------------------------------------------------------------------------
# TIER 1: Discovery (Get the main list first)
# ---------------------------------------------------------------------------
@mcp.tool()
def list_topics() -> dict:
    """
    Step 1: Returns the main index of all available documentation topics
    and data tables (including column names and row counts).
    Call this first before fetching specific content.
    """
    tables_summary = {}
    for name, rows in TABLES_INDEX.items():
        columns = list(rows[0].keys()) if rows else []
        tables_summary[name] = {
            "row_count": len(rows),
            "columns": columns,
        }

    return {
        "documentation_topics": list(DOCS_INDEX.keys()),
        "data_tables": tables_summary,
    }


# ---------------------------------------------------------------------------
# TIER 2: Iterative Drill-Down (Fetch specific doc or query specific table)
# ---------------------------------------------------------------------------
@mcp.tool()
def get_topic(topic_name: str) -> str:
    """
    Step 2a: Retrieves the full Markdown content for a specific documentation topic
    returned by `list_topics`.
    """
    if topic_name not in DOCS_INDEX:
        available = ", ".join(DOCS_INDEX.keys()) or "none"
        return f"Topic '{topic_name}' not found. Available topics: {available}"
    return DOCS_INDEX[topic_name]


@mcp.tool()
def query_table(
    table_name: str,
    column: str | None = None,
    search_value: str | None = None,
    limit: int = 25,
) -> list[dict] | str:
    """
    Step 2b: Queries a specific JSON or CSV table returned by `list_topics`.
    Optionally filters by `column` containing `search_value` (case-insensitive).
    """
    if table_name not in TABLES_INDEX:
        available = ", ".join(TABLES_INDEX.keys()) or "none"
        return f"Table '{table_name}' not found. Available tables: {available}"

    rows = TABLES_INDEX[table_name]

    if search_value:
        needle = search_value.lower()
        if column:
            rows = [
                r for r in rows
                if needle in str(r.get(column, "")).lower()
            ]
        else:
            rows = [
                r for r in rows
                if any(needle in str(v).lower() for v in r.values())
            ]

    return rows[:limit]


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### 3. Test Locally with MCP Inspector

```bash
npx @modelcontextprotocol/inspector uv run server.py
```

---

> is this free to serve such python? for example flask serving is not free and public anymore, the few which exist need reccurring login and enabling the site.

**Yes, you can host a static Python MCP server publicly for free on serverless providers like Vercel or Google Cloud Run without recurring login renewals or manual "wake-up" buttons.** Because your MCP server is stateless and read-only, it fits serverless request-response architectures much better than traditional always-on Flask containers.

### Why Serverless Works Better Than PythonAnywhere/Render Free Tiers
Traditional container hosts (like PythonAnywhere, Render, or SnapDeploy) keep a background process running, so their free tiers either require you to log in periodically to renew the app or put the container to sleep after 15 minutes of inactivity—causing a 60-second cold-start delay or timeout on the next request. 

In contrast, a static MCP server using **Streamable HTTP** (`stateless_http=True`) only executes when an AI client sends a JSON-RPC POST request, making it compatible with scale-to-zero serverless platforms:

* **[Vercel (Hobby Tier)](https://vercel.com "Deploy MCP servers to Vercel").** Supports deploying Python and MCP servers for free with automatic HTTPS and zero recurring login renewals. Because serverless functions spin up on demand per HTTP request and spin down immediately after responding, there is no "disabled site" countdown like PythonAnywhere.
* **[Google Cloud Run (Free Tier)](https://medium.com "Deploy Your MCP Server to Google Cloud Run (For Free)").** Offers 2 million free requests per month, automatic HTTPS URLs, and fast sub-second cold starts for lightweight Python containers without any manual dashboard renewals. *(Note: Requires a billing account on file for identity verification, though it stays \$0 within free limits).*
* **[MCP Hosting (`mcphosting.io`)](https://mcphosting.io "MCP Hosting - Deploy Remote MCP Server for Free").** A specialized MCP hosting platform with a \$0/month free tier (up to 2 projects and 500 requests/month) built specifically for Python `FastMCP` repositories on GitHub.
* **Oracle Cloud Always Free VM.** According to multiple commenters on [Reddit](https://reddit.com "Looking for a free Flask hosting alternative to PythonAnywhere"), Oracle Cloud's Always Free tier provides full Linux virtual machines that stay online 24/7 with no sleep timers, provided you are comfortable configuring a basic Linux server and do not leave the account completely idle.

### Required Code Change for Serverless Hosting
To host your Python `FastMCP` server on Vercel or Cloud Run instead of locally, switch from `stdio` to stateless HTTP at the bottom of your script:

```python
# Replace mcp.run(transport="stdio") with:
if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
```

For Vercel specifically, you expose the FastMCP ASGI app (`app = mcp.streamable_http_app()`) inside an `api/index.py` file so Vercel routes incoming MCP client requests directly to your Python tools without keeping a background daemon alive.
