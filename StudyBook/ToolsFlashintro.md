> Can you analyze the question given the task; analyze which tools are needed and how the implementation goes, also give the basic time esimations of programmer + AI, their percentages of total of such calculation, and explain what it means to get the main site list first, and continue interatively.

To build a simple, static MCP server in Python that serves documentation and answers questions from tables and JSON files, **the entire implementation typically takes 1.5 to 3 hours using a Programmer + AI workflow, with AI handling roughly 65% of the effort and the programmer handling 35%.**

### 1. Task Analysis & Required Tools
Because your data is static, read-only, and file-based, you do not need databases, authentication, or network hosting. The architecture requires only four core tools:
* **Project & Environment Manager (`uv`).** Creates an isolated Python environment and executes the server smoothly for MCP clients.
* **MCP Framework (`mcp` / `FastMCP`).** Wraps standard Python functions into `@mcp.resource()` endpoints (for static docs) and `@mcp.tool()` endpoints (for querying JSON/tables).
* **Data Layer (`json`, `pathlib`, and `pandas` or `duckdb`).** Loads your files into memory once at startup so queries execute instantaneously without disk I/O overhead.
* **Validation Tool (`MCP Inspector`).** Tests your tools and resources locally via a web UI before you connect an LLM client.

### 2. Implementation Workflow
1. **Initialize Project.** Run `uv init` and `uv add "mcp[cli]"` (plus `pandas` if using CSV/Excel files) to set up dependencies.
2. **Load Static Assets at Startup.** Read your Markdown docs and parse your JSON/table files into global variables at the top of `server.py`.
3. **Define MCP Primitives.** Expose documentation via `@mcp.resource("docs://...")` so the AI can read full context, and expose targeted search/filter functions via `@mcp.tool()` so the AI can look up specific rows or keys.
4. **Verify via Inspector.** Run `npx @modelcontextprotocol/inspector uv run server.py` to test edge cases and confirm clean JSON-RPC responses.
5. **Connect Client.** Add the `uv run` command to your client's config file (such as `claude_desktop_config.json` or Cursor's MCP settings).

### 3. Time Estimation & Effort Breakdown (Programmer + AI)
For a lightweight static MCP server, an AI-assisted workflow reduces boilerplate coding and debugging dramatically compared to manual coding:

| Phase | Programmer Role | AI Role | Estimated Time | Programmer % | AI % |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Setup & Scaffolding** | Run `uv` commands; organize `docs/` and `data/` folders. | Generate `pyproject.toml` and starter `server.py` boilerplate. | 15–20 mins | 40% | 60% |
| **2. Schema & Data Parsing** | Provide sample JSON/table headers and clarify edge cases. | Write file loaders, Pydantic schemas, and search/filter logic. | 30–60 mins | 25% | 75% |
| **3. Testing & Inspection** | Run MCP Inspector; verify real queries against actual data. | Diagnose traceback errors, `stdio` print leaks, or schema bugs. | 30–60 mins | 40% | 60% |
| **4. Client Integration** | Paste config JSON into client; run end-to-end prompt tests. | Generate exact client JSON config and refine tool docstrings. | 15–40 mins | 35% | 65% |
| **Total** | **Architecture, data verification, and testing.** | **Code generation, query logic, and debugging.** | **1.5 – 3 hours** | **~35%** | **~65%** |

### 4. "Get the Main Site List First, and Continue Iteratively"
In the context of building a documentation and data MCP, this phrase describes a **two-tier retrieval strategy** (also called progressive disclosure):
* **Get the Main Site List First (Discovery).** Instead of dumping every documentation page or massive JSON table into the AI's context window at once, your first resource or tool returns a lightweight index or table of contents (e.g., a list of available doc titles, file names, or table column headers).
* **Continue Iteratively (Targeted Drill-Down).** Once the AI sees the main list, it decides which specific item is relevant to the user's question and calls a second tool to fetch only that specific document section or filtered JSON row.
* **Why This Matters.** It prevents token bloat, lowers latency, and keeps the LLM focused on accurate data rather than getting lost in irrelevant files.

---

> Which tools would enable mcp development with python; given I want to create simple, static mcp which can only provide documentation and answer questions based on simple table and json files?

**For a small, read-only Python MCP server, use the official `mcp` Python SDK with its FastMCP API, `uv` for project management, and Python’s built-in `json`/`csv` modules. Expose documentation as MCP resources and expose table/JSON lookups as narrowly defined tools; you probably do not need a vector database, LangChain, or an LLM inside the server.**

## Bing AI

**For your simple, static Python MCP, compare tools by role rather than choosing a large framework stack. The strongest default is the official MCP Python SDK or FastMCP for the server, `uv` for project management, built-in Python modules for JSON/CSV, SQLite when queries become more complex, and MCP Inspector plus `pytest` for testing.**

### 1. MCP server framework

| Tool | Best for | Advantages | Trade-offs | Recommendation |
|---|---|---|---|---|
| Official `mcp` Python SDK | Standard MCP servers | Official protocol support, tools, resources, prompts, and transports | Slightly lower-level than FastMCP | Best long-term default |
| `FastMCP` | Fast, Pythonic development | Minimal boilerplate, automatic schemas, validation, and easy decorators | Adds a framework abstraction | Best for your first implementation |
| Starlette/FastAPI plus MCP integration | Existing web applications | Useful when MCP must share an HTTP application | More configuration than necessary for a static server | Use only if you already have a web API |
| Custom low-level MCP implementation | Specialized protocol behavior | Maximum control | More code and more opportunities for protocol mistakes | Not recommended for your use case |

**Recommended choice:** Start with `FastMCP` through the official Python SDK. Consider a more advanced framework only if you later need authentication, complex HTTP deployment, or application integration.

### 2. Python project and dependency management

| Tool | Best for | Advantages | Trade-offs | Recommendation |
|---|---|---|---|---|
| `uv` | New Python projects | Fast, manages environments and dependencies, supports lockfiles | Requires learning a newer command-line tool | Best default |
| `pip` plus `venv` | Traditional Python workflows | Familiar and widely available | More manual environment and dependency management | Good fallback |
| Poetry | Dependency and packaging workflows | Mature project management and lockfiles | Heavier than needed for a small MCP | Use if your organization already standardizes on it |
| Conda | Scientific or mixed-language environments | Strong environment management for native dependencies | Excessive for a small pure-Python MCP | Usually unnecessary |

**Recommended choice:** Use `uv init`, `uv add`, and `uv run`.

### 3. Reading static data

| Tool | Best for | Advantages | Trade-offs | Recommendation |
|---|---|---|---|---|
| `json` | JSON files | Built into Python and simple to use | Limited querying | Best for small JSON files |
| `csv` | CSV tables | Built into Python and adequate for simple rows | Manual filtering and type conversion | Best for small tables |
| `pandas` | Data analysis and complex transformations | Powerful filtering, grouping, and type handling | Larger dependency and memory footprint | Use only if transformations are substantial |
| SQLite | Structured querying | SQL filtering, sorting, joins, and indexes; no separate server | Requires importing or maintaining a database file | Best when CSV/JSON lookups become complicated |
| DuckDB | Analytical data workloads | Excellent for larger files and SQL analytics | More dependency than SQLite | Use for larger analytical datasets |

**Recommended progression:** Use `json` and `csv` first, SQLite second, and DuckDB only for analytical workloads.

### 4. Input validation

| Tool | Best for | Recommendation |
|---|---|---|
| Python type hints | Simple tool arguments | Use by default |
| Pydantic | Nested or strict input models | Add when validation becomes important |
| Manually defined JSON Schema | Protocol-level customization | Avoid unless you need special schema behavior |

### 5. Testing and debugging

| Tool | Best for | Recommendation |
|---|---|---|
| MCP Inspector | Listing resources, inspecting tools, and testing calls interactively | Use during development |
| `pytest` | Testing lookup and filtering functions | Use for repeatable tests |
| MCP Inspector CLI | Scripted protocol checks and CI workflows | Add when automating validation |
| `unittest` | Standard-library-only testing | Use only if avoiding external dependencies matters |

### 6. Documentation and question answering

| Approach | Best for | Recommendation |
|---|---|---|
| MCP resources | Exposing Markdown, JSON, or complete reference documents | Use for stable documentation |
| Explicit MCP tools | Exact lookups such as `find_product` or `lookup_error` | Use as the primary query interface |
| Keyword search | Small documentation collections | Add before using embeddings |
| SQLite full-text search | Larger text collections with structured filtering | Consider when keyword search becomes insufficient |
| Embeddings and vector databases | Semantic search across substantial documentation | Not needed initially |
| An LLM inside the MCP server | Server-generated answers | Avoid initially; let the MCP client synthesize answers |

### Suggested final stack

    official mcp Python SDK
    FastMCP
    uv
    json
    csv
    pytest
    MCP Inspector

Add **SQLite** when you need joins, sorting, indexes, or more advanced filtering. Avoid LangChain, vector databases, and an embedded LLM until exact lookups and simple keyword search no longer meet your needs.

### Recommended stack

| Need | Recommended tool | Why |
|---|---|---|
| MCP server framework | Official `mcp` Python SDK, using `FastMCP` | Provides MCP tools, resources, prompts, and standard transports such as stdio and Streamable HTTP. |
| Python environment | `uv` | Creates projects, manages dependencies and virtual environments, and maintains a lockfile for reproducible setup. |
| JSON files | Built-in `json` module | Sufficient for loading static JSON at startup or per request. |
| CSV/table files | Built-in `csv` module | Appropriate for small, simple tabular data. |
| Larger or more relational tables | SQLite, built into Python | Useful if you need filtering, joins, sorting, or indexed lookups without deploying a database server. |
| Validation | Pydantic, optional | Helpful when JSON structures or tool inputs need strict validation. |
| Testing | `pytest`, optional | Useful for testing lookup behavior independently of MCP. |
| Interactive testing | MCP Inspector | Useful for connecting to and exercising a local MCP server during development. |

### How to model your server

Use the MCP primitives according to whether the operation is read-only or executable:

- **Resources** — expose stable documentation, schemas, reference files, or complete datasets.
- **Tools** — provide controlled queries such as `find_product`, `lookup_error_code`, `search_documents`, or `get_record`.
- **Prompts** — optional; use them only if you want reusable instructions such as “answer using only the product documentation.”

A practical layout would be:

    my-mcp/
    ├── pyproject.toml
    ├── server.py
    └── data/
        ├── documentation.md
        ├── products.csv
        └── errors.json

### Minimal implementation shape

    import csv
    import json
    from pathlib import Path
    from mcp.server.fastmcp import FastMCP

    BASE = Path(__file__).parent
    mcp = FastMCP("Static Documentation Server")

    with open(BASE / "data" / "products.csv", newline="", encoding="utf-8") as f:
        products = list(csv.DictReader(f))

    with open(BASE / "data" / "errors.json", encoding="utf-8") as f:
        errors = json.load(f)


    @mcp.resource("docs://overview")
    def documentation() -> str:
        return (BASE / "data" / "documentation.md").read_text(encoding="utf-8")


    @mcp.tool()
    def find_product(name: str) -> list[dict[str, str]]:
        """Find products whose names contain the supplied text."""
        query = name.casefold()
        return [
            row for row in products
            if query in row["name"].casefold()
        ]


    @mcp.tool()
    def lookup_error(code: str) -> dict:
        """Return the documentation entry for an error code."""
        return errors.get(code, {"error": "Unknown error code"})


    if __name__ == "__main__":
        mcp.run()

Create and run it with:

    uv init
    uv add "mcp[cli]"
    uv run mcp dev server.py

### Important design choice

Do not implement a generic “ask anything about all files” tool initially. Prefer several explicit tools with clear schemas. This makes the server easier for an MCP client to understand, reduces accidental data exposure, and produces more predictable answers.

For your stated scope, start with **official `mcp` + FastMCP + `uv` + built-in file readers**. Add SQLite only when filtering the files becomes awkward; add embeddings or retrieval only when exact structured lookup is no longer enough.

---

# Google AI

## Free & Open-Source Tools for Python MCP Development

### 1. Core MCP Server Frameworks (Python)
* **`mcp` (Official Python MCP SDK)** — *MIT License*
  The reference Python implementation maintained by the Model Context Protocol team. Includes low-level protocol handlers as well as the built-in `FastMCP` server class.
* **`fastmcp` (Standalone FastMCP by Prefect)** — *Apache-2.0 License*
  The actively developed, Pythonic framework (`pip install fastmcp`) for building MCP servers, clients, and interactive apps with minimal boilerplate using standard Python type hints and decorators (`@mcp.tool`, `@mcp.resource`, `@mcp.prompt`).
* **`fastapi-mcp`** — *MIT License*
  Automatically exposes existing FastAPI endpoints as MCP tools if you already have a REST API serving your static tables or docs.

### 2. Data Parsing & Querying Libraries (Python)
* **`json`, `csv`, `sqlite3`, `pathlib` (Python Standard Library)** — *PSF License (Built-in)*
  Zero-dependency modules ideal for small static JSON files, CSV tables, and Markdown docs loaded into memory on startup.
* **`pandas`** — *BSD-3-Clause License*
  Best for loading, filtering, and summarizing medium-sized CSV, Excel (`.xlsx`), or JSON tables in memory.
* **`duckdb`** — *MIT License*
  An in-process SQL OLAP database. Lets you run fast SQL queries directly against local `.csv`, `.json`, or `.parquet` files without setting up a database server.
* **`polars`** — *MIT License*
  A fast, memory-efficient DataFrame library written in Rust with Python bindings, useful for querying larger static tabular datasets.
* **`pydantic`** — *MIT License*
  Used under the hood by MCP SDKs to validate tool inputs, enforce schemas on JSON records, and generate clean parameter descriptions for the LLM.

### 3. Package & Environment Management
* **`uv` (by Astral)** — *Apache-2.0 / MIT License*
  The standard fast Python package and project manager for MCP. Supports `uv run` and `uvx` to run local MCP servers in isolated environments automatically.

### 4. Testing, Debugging & Inspection Tools
* **`@modelcontextprotocol/inspector` (Official MCP Inspector)** — *MIT License*
  The official open-source testing suite (`npx @modelcontextprotocol/inspector`). Offers a browser UI, a Terminal UI (`--tui`), and a scriptable CLI (`--cli`) to test your tools, resources, and JSON-RPC responses without needing an LLM.
* **`MCPJam Inspector`** — *Apache-2.0 License*
  An open-source MCP testing and evaluation platform that pairs a protocol inspector with a built-in LLM playground (supporting local models via Ollama as well as cloud APIs).
* **`pytest` + `pytest-asyncio`** — *MIT / Apache-2.0 License*
  Standard Python testing frameworks for writing automated unit tests against your resource readers and table-query functions.

### 5. Open-Source MCP Clients & Hosts (For Local Testing)
* **`mcp-use`** — *MIT License*
  An open-source Python library for programmatically connecting any LLM (including local Ollama models) to local or remote MCP servers.
* **Continue (`continue.dev`)** — *Apache-2.0 License*
  An open-source AI code assistant extension for VS Code and JetBrains with full native MCP support for tools and resources.
* **Cline** — *Apache-2.0 License*
  An open-source autonomous coding agent for VS Code that connects directly to local stdio MCP servers.
* **Codename Goose (by Block)** — *Apache-2.0 License*
  An open-source local AI agent with CLI and desktop interfaces that natively connects to MCP servers.
* **Open WebUI** — *BSD-3-Clause License*
  A self-hosted, open-source web interface for local LLMs (like Ollama) with support for connecting external tool servers.

To build a simple, static MCP server in Python that serves documentation and answers questions from tables and JSON files, **the official Python MCP SDK (`mcp`) paired with `uv` and `pandas` is the recommended stack.**

### Core MCP Framework
* **`mcp` (Official Python MCP SDK).** Install via `pip install "mcp[cli]"` or `uv add "mcp[cli]"`. It includes the high-level server interface (`FastMCP` / `MCPServer`), which lets you turn standard Python functions and file readers into MCP endpoints using simple decorators.
* **MCP Primitives for Static Data.** Use `@mcp.resource()` to expose static documentation (like Markdown or text files) via read-only URIs. Use `@mcp.tool()` to let the AI run search or filter queries against your JSON and table files.

### Environment & Data Handling Libraries
* **`uv` (Package & Project Manager).** Most modern MCP clients (such as Claude Desktop and Cursor) launch local Python MCP servers via `uv run`. It manages virtual environments and dependencies automatically without manual activation scripts.
* **`json` and `pathlib` (Python Standard Library).** No extra packages are needed to load local `.json` files or read static Markdown documentation into memory at server startup.
* **`pandas` or `duckdb` (Tabular Data).** If your tables are in CSV, Excel, or Parquet formats, [pandas](https://dremio.com "Building a Basic MCP Server with Python") lets you load the file once when the server starts and expose simple filtering or summary functions as `@mcp.tool()` endpoints. For very small CSV files, Python's built-in `csv` module is enough.

### Testing & Debugging Tools
* **MCP Inspector.** Run `npx @model-context-protocol/inspector` alongside your server command to open a local browser UI. It lets you inspect your static resources, test your JSON/table query tools, and verify outputs before connecting to an AI client.
* **`pytest` with `pytest-asyncio`.** Useful if you want automated unit tests to verify that your table-lookup and documentation tools return expected results.

### Minimal Architecture Example
Because your data is static, load your files into memory once at the top of your script rather than reading from disk on every request:

```python
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("StaticDocsAndData")

# Load static files once at startup
DOCS_TEXT = Path("docs/guide.md").read_text(encoding="utf-8")
TABLE_DATA = json.loads(Path("data/records.json").read_text(encoding="utf-8"))

@mcp.resource("docs://guide")
def get_documentation() -> str:
    """Provides the full static documentation."""
    return DOCS_TEXT

@mcp.tool()
def query_records(keyword: str) -> list[dict]:
    """Search static JSON table records matching a keyword."""
    return [
        row for row in TABLE_DATA
        if keyword.lower() in json.dumps(row).lower()
    ]

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

*Note: When using `stdio` transport, avoid using `print()` in your Python code, as anything written to standard output outside the MCP protocol will break the JSON-RPC communication stream.*
