# Reflective Digit Oracle (`ReflectiveDigitOracle`) — MCP Server Documentation

## Overview
**ReflectiveDigitOracle** is a lightweight, self-documenting Model Context Protocol (MCP) server built with Python and `FastMCP`. It answers trivial arithmetic questions for single digits (`0`–`9`), resolves digit lookups strictly through encoded enum tokens, and exposes comment-only source blueprints so an AI client can inspect and reproduce the entire server from declarative specifications.

---

## Core Design Principles

### 1. Zero Free-Form Input (Strict Encoded Schemas)
Traditional text queries allow ambiguous or open-ended sentences. This server blocks free-form text at the protocol schema level using Python `typing.Literal` annotations:
* **JSON Schema Enforcement.** `FastMCP` compiles `Literal` types directly into strict JSON Schema `enum` arrays.
* **Pre-Execution Validation.** Any free-form sentence or unrecognized token is rejected by Pydantic before reaching the tool function.

### 2. Progressive Self-Documentation
When an AI client connects to the server, it learns how to operate autonomously in two steps:
1. **Server Instructions.** The `FastMCP(..., instructions=...)` metadata instructs the model to call `list_function_index` first.
2. **Function Index Reflection.** Calling `list_function_index()` returns the complete map of tools, valid encoded field/value pairs, and instructions on how to retrieve the reproduction blueprints.

### 3. Comment-Only Source Blueprints
Instead of exposing raw imperative Python code when asked how the server works, `get_reproduction_blueprint` serves declarative comment files (`# ...`). Each specification describes:
* The exact input parameter contract.
* The required JSON return keys and data types.
* Behavioral constraints needed for an AI to regenerate the server cleanly.

---

## Encoded Vocabulary Reference

| Field (`EncodedField`) | Allowed Values (`EncodedValue`) | Meaning |
| :--- | :--- | :--- |
| `parity` | `PARITY_EVEN`, `PARITY_ODD` | Whether the digit is divisible by 2. |
| `primality` | `PRIME_YES`, `PRIME_COMPOSITE`, `PRIME_NEITHER` | Prime classification (`0` and `1` are `PRIME_NEITHER`). |
| `topology` | `TOPO_SINGLE_LOOP`, `TOPO_DOUBLE_LOOP`, `TOPO_OPEN_LINE`, `TOPO_INTERSECT` | Visual loop/line structure of the glyph (`0, 6, 9` vs `8` vs `1, 2, 3, 5, 7` vs `4`). |
| `div3` | `DIV3_YES`, `DIV3_NO` | Whether the digit is divisible by 3 (`0, 3, 6, 9`). |

---

## Available MCP Tools

### `list_function_index()`
* **Purpose:** Primary discovery entry point.
* **Parameters:** None.
* **Returns:** A dictionary containing `server_purpose`, `constraint_policy`, `encoded_schema`, and `available_tools`.

### `ask_trivial_digit_math(digit_a, operation, digit_b)`
* **Purpose:** Evaluates basic arithmetic relationships between two single digits.
* **Parameters:**
  * `digit_a`: Integer literal `0` through `9`.
  * `operation`: One of `IS_GREATER_THAN`, `IS_LESS_THAN`, `IS_EQUAL_TO`, or `SUM_MOD_10`.
  * `digit_b`: Integer literal `0` through `9`.
* **Returns:** Echoed inputs alongside `result` (`bool` for comparisons, `int` `0`–`9` for `SUM_MOD_10`).

### `find_digits_by_encoded_field(field, encoded_value)`
* **Purpose:** Queries the static digit table using strict encoded pairs.
* **Parameters:**
  * `field`: Any valid `EncodedField` key.
  * `encoded_value`: Any valid `EncodedValue` token.
* **Returns:** A dictionary with `queried_field`, `queried_value`, `matching_digits` (list of ints), and `count`.

### `get_reproduction_blueprint(target_file="ALL")`
* **Purpose:** Architectural reflection tool for reproducing the server.
* **Parameters:**
  * `target_file`: `"ALL"` or one of `"list_function_index.py"`, `"ask_trivial_digit_math.py"`, `"find_digits_by_encoded_field.py"`, `"get_reproduction_blueprint.py"`.
* **Returns:** A dictionary mapping filenames to comment-only specification strings.

---

## Setup & Installation

### 1. Initialize Environment
```bash
uv init reflective-digit-mcp
cd reflective-digit-mcp
uv add "mcp[cli]"
```

### 2. Server Implementation (`digits_reflective_mcp.py`)
Create `digits_reflective_mcp.py` and paste the server code into the placeholder below:

```python
import inspect
from pathlib import Path
from typing import Literal
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    name="ReflectiveDigitOracle",
    instructions=(
        "You are connected to a self-documenting Digit Oracle (digits 0-9). "
        "1. Call `list_function_index` first to inspect all capabilities, encoded keys, and reflection rules. "
        "2. Query digits using ONLY strict encoded keys—never free-form sentences. "
        "3. Call `get_reproduction_blueprint` to inspect the comment-only source specifications."
    ),
)

# ---------------------------------------------------------------------------
# Static Encoded Knowledge Base (Digits 0-9)
# ---------------------------------------------------------------------------
DIGIT_TABLE: dict[int, dict[str, str | int | bool]] = {
    0: {"parity": "PARITY_EVEN", "primality": "PRIME_NEITHER", "topology": "TOPO_SINGLE_LOOP", "div3": "DIV3_YES"},
    1: {"parity": "PARITY_ODD",  "primality": "PRIME_NEITHER", "topology": "TOPO_OPEN_LINE",   "div3": "DIV3_NO"},
    2: {"parity": "PARITY_EVEN", "primality": "PRIME_YES",     "topology": "TOPO_OPEN_LINE",   "div3": "DIV3_NO"},
    3: {"parity": "PARITY_ODD",  "primality": "PRIME_YES",     "topology": "TOPO_OPEN_LINE",   "div3": "DIV3_YES"},
    4: {"parity": "PARITY_EVEN", "primality": "PRIME_COMPOSITE", "topology": "TOPO_INTERSECT", "div3": "DIV3_NO"},
    5: {"parity": "PARITY_ODD",  "primality": "PRIME_YES",     "topology": "TOPO_OPEN_LINE",   "div3": "DIV3_NO"},
    6: {"parity": "PARITY_EVEN", "primality": "PRIME_COMPOSITE", "topology": "TOPO_SINGLE_LOOP", "div3": "DIV3_YES"},
    7: {"parity": "PARITY_ODD",  "primality": "PRIME_YES",     "topology": "TOPO_OPEN_LINE",   "div3": "DIV3_NO"},
    8: {"parity": "PARITY_EVEN", "primality": "PRIME_COMPOSITE", "topology": "TOPO_DOUBLE_LOOP", "div3": "DIV3_NO"},
    9: {"parity": "PARITY_ODD",  "primality": "PRIME_COMPOSITE", "topology": "TOPO_SINGLE_LOOP", "div3": "DIV3_YES"},
}

# Strict Encoded Vocabularies (Prevents free-form sentence queries)
EncodedField = Literal["parity", "primality", "topology", "div3"]
EncodedValue = Literal[
    "PARITY_EVEN", "PARITY_ODD",
    "PRIME_YES", "PRIME_COMPOSITE", "PRIME_NEITHER",
    "TOPO_SINGLE_LOOP", "TOPO_DOUBLE_LOOP", "TOPO_OPEN_LINE", "TOPO_INTERSECT",
    "DIV3_YES", "DIV3_NO",
]
MathCheckOp = Literal["IS_GREATER_THAN", "IS_LESS_THAN", "IS_EQUAL_TO", "SUM_MOD_10"]


# ---------------------------------------------------------------------------
# 1. Self-Documenting Function Index (Discovery & Reflection Guide)
# ---------------------------------------------------------------------------
@mcp.tool()
def list_function_index() -> dict:
    """
    ENTRY POINT: Returns the complete function index, allowed encoded vocabularies,
    and instructions on how to inspect source blueprints to reproduce this server.
    """
    return {
        "server_purpose": "Answer trivial math questions and lookup digits 0-9 via strict encoded fields.",
        "constraint_policy": "Free-form natural language sentences are strictly forbidden in query fields.",
        "encoded_schema": {
            "parity": ["PARITY_EVEN", "PARITY_ODD"],
            "primality": ["PRIME_YES", "PRIME_COMPOSITE", "PRIME_NEITHER"],
            "topology": ["TOPO_SINGLE_LOOP", "TOPO_DOUBLE_LOOP", "TOPO_OPEN_LINE", "TOPO_INTERSECT"],
            "div3": ["DIV3_YES", "DIV3_NO"],
        },
        "available_tools": {
            "list_function_index": "Returns this reflection guide and schema map.",
            "ask_trivial_digit_math": "Evaluates a basic arithmetic relation between two digits (0-9).",
            "find_digits_by_encoded_field": "Finds all digits matching a strict (EncodedField, EncodedValue) pair.",
            "get_reproduction_blueprint": "Returns comment-only source blueprints describing what every function must return.",
        },
    }


# ---------------------------------------------------------------------------
# 2. Trivial Math Tool (Digits 0 to 9)
# ---------------------------------------------------------------------------
@mcp.tool()
def ask_trivial_digit_math(
    digit_a: Literal[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    operation: MathCheckOp,
    digit_b: Literal[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
) -> dict:
    """
    Answers a mathematically trivial question comparing two single digits (0-9).
    Only accepts integer digits 0..9 and encoded operation tokens.
    """
    if operation == "IS_GREATER_THAN":
        result = digit_a > digit_b
    elif operation == "IS_LESS_THAN":
        result = digit_a < digit_b
    elif operation == "IS_EQUAL_TO":
        result = digit_a == digit_b
    elif operation == "SUM_MOD_10":
        result = (digit_a + digit_b) % 10

    return {
        "digit_a": digit_a,
        "operation": operation,
        "digit_b": digit_b,
        "result": result,
    }


# ---------------------------------------------------------------------------
# 3. Encoded-Only Digit Lookup (Blocks Free-Form Text)
# ---------------------------------------------------------------------------
@mcp.tool()
def find_digits_by_encoded_field(
    field: EncodedField,
    encoded_value: EncodedValue,
) -> dict:
    """
    Returns all digits (0-9) matching an exact encoded property.
    Free-form sentences cannot be passed because `field` and `encoded_value`
    are strictly validated against fixed Literal enums.
    """
    matches = [
        digit for digit, props in DIGIT_TABLE.items()
        if props.get(field) == encoded_value
    ]
    return {
        "queried_field": field,
        "queried_value": encoded_value,
        "matching_digits": matches,
        "count": len(matches),
    }


# ---------------------------------------------------------------------------
# 4. Comment-Only Source Reflection Tool
# ---------------------------------------------------------------------------
COMMENT_ONLY_SOURCES: dict[str, str] = {
    "list_function_index.py": (
        "# FILE: list_function_index.py\n"
        "# PURPOSE: Entry-point documentation index.\n"
        "# RETURNS: A JSON dictionary containing:\n"
        "#   - 'server_purpose': High-level summary string.\n"
        "#   - 'constraint_policy': Explanation that free-form sentences are disallowed.\n"
        "#   - 'encoded_schema': Mapping of valid EncodedField keys to lists of EncodedValue tokens.\n"
        "#   - 'available_tools': Dictionary mapping each tool name to its behavioral summary.\n"
    ),
    "ask_trivial_digit_math.py": (
        "# FILE: ask_trivial_digit_math.py\n"
        "# INPUTS: digit_a (0..9), operation ('IS_GREATER_THAN'|'IS_LESS_THAN'|'IS_EQUAL_TO'|'SUM_MOD_10'), digit_b (0..9).\n"
        "# RETURNS: A JSON dictionary containing:\n"
        "#   - 'digit_a': Echoed first digit (int).\n"
        "#   - 'operation': Echoed operation token (str).\n"
        "#   - 'digit_b': Echoed second digit (int).\n"
        "#   - 'result': Boolean for comparisons, or integer (0..9) for 'SUM_MOD_10'.\n"
    ),
    "find_digits_by_encoded_field.py": (
        "# FILE: find_digits_by_encoded_field.py\n"
        "# INPUTS: field (EncodedField), encoded_value (EncodedValue). Rejects any free-form text.\n"
        "# RETURNS: A JSON dictionary containing:\n"
        "#   - 'queried_field': Echoed field key.\n"
        "#   - 'queried_value': Echoed encoded token.\n"
        "#   - 'matching_digits': Sorted list of integers (0..9) whose static record matches field == encoded_value.\n"
        "#   - 'count': Integer length of 'matching_digits'.\n"
    ),
    "get_reproduction_blueprint.py": (
        "# FILE: get_reproduction_blueprint.py\n"
        "# INPUTS: target_file (optional str; 'ALL' or specific filename).\n"
        "# RETURNS: Comment-only specification strings detailing exact input contracts and return shapes\n"
        "#          for every function in the server without exposing imperative implementation code.\n"
    ),
}


@mcp.tool()
def get_reproduction_blueprint(
    target_file: Literal[
        "ALL",
        "list_function_index.py",
        "ask_trivial_digit_math.py",
        "find_digits_by_encoded_field.py",
        "get_reproduction_blueprint.py",
    ] = "ALL",
) -> dict[str, str]:
    """
    Reflection tool: Returns the source files required to reproduce all server functionality.
    Each returned file contains ONLY declarative comments specifying what the function must return.
    """
    if target_file == "ALL":
        return COMMENT_ONLY_SOURCES
    return {target_file: COMMENT_ONLY_SOURCES[target_file]}


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### 3. Test with MCP Inspector
Verify tool schemas, enum restrictions, and comment-only blueprints locally before connecting an AI client:
```bash
npx @modelcontextprotocol/inspector uv run digits_reflective_mcp.py
```

### 4. Client Configuration Example
Add the following entry to your MCP client configuration (e.g., `claude_desktop_config.json` or `.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "reflective-digit-oracle": {
      "command": "uv",
      "args": [
        "--directory",
        "/ABSOLUTE/PATH/TO/reflective-digit-mcp",
        "run",
        "digits_reflective_mcp.py"
      ]
    }
  }
}
```
