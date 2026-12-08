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
