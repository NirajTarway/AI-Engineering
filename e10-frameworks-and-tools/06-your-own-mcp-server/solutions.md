# E10-06 solutions: Your own MCP server

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`client.py`** (also in [solution/client.py](solution/client.py))

```python
"""The client side: which tools of a server may an agent use?"""
import hashlib
import json


def fingerprint(tool):
    """A short hash of what the model is told about a LangChain tool: name, description and
    arguments (tool.name, tool.description, tool.args), as sorted JSON."""
    told = json.dumps([tool.name, tool.description, tool.args], sort_keys=True)
    return hashlib.sha256(told.encode("utf-8")).hexdigest()[:16]


def approve(tools, names):
    """What a person writes down after reading the tools: {name: fingerprint} for the names they
    allow. Raise ValueError if the server does not offer one of the names."""
    offered = {t.name: fingerprint(t) for t in tools}
    missing = sorted(set(names) - offered.keys())
    if missing:
        raise ValueError(f"the server does not offer: {', '.join(missing)}")
    return {n: offered[n] for n in names}


def allowed_tools(tools, approved):
    """Return (usable, changed): the tools that are approved and still the same, and the sorted
    names of approved tools whose description or arguments changed. Leave out everything else."""
    usable = [t for t in tools if approved.get(t.name) == fingerprint(t)]
    changed = sorted(t.name for t in tools if t.name in approved and approved[t.name] != fingerprint(t))
    return usable, changed
```

**`server.py`** (also in [solution/server.py](solution/server.py))

```python
"""An MCP server for the shop's documents and orders. Read-only."""
import pathlib
import sqlite3

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

MAX_CHARS = 2000
MAX_ROWS = 20


def safe_document(folder, name):
    """The path of docs/<name> inside `folder`. Raise ToolError with a helpful text if the name
    leaves the docs folder, is not a .md file or does not exist. (The model sees the text of a
    ToolError. Of any other error it sees only "Error executing tool".)"""
    docs = (pathlib.Path(folder) / "docs").resolve()
    path = (docs / name).resolve()
    if path.parent != docs or path.suffix != ".md" or not path.is_file():
        raise ToolError(f"no document {name!r}; call list_documents to see the names")
    return path


def read_orders(folder, customer, limit):
    """Rows of one customer from shop.db, ordered by id, as dicts with "id" and "status".

    Open the database read-only (uri "file:...?mode=ro"), pass the customer as a parameter and
    never return more than MAX_ROWS rows. A limit below 1 is a ToolError.
    """
    if limit < 1:
        raise ToolError("limit must be at least 1")
    uri = (pathlib.Path(folder) / "shop.db").resolve().as_uri() + "?mode=ro"
    db = sqlite3.connect(uri, uri=True)
    try:
        rows = db.execute("select id, status from orders where customer = ? order by id limit ?",
                          (customer, min(limit, MAX_ROWS))).fetchall()
    finally:
        db.close()
    return [{"id": i, "status": s} for i, s in rows]


def build_server(folder):
    """An MCPServer named "shop" with

    tool     list_documents() -> list[str]: the names, sorted
    tool     read_document(name) -> str: at most MAX_CHARS characters; if the text was cut, end
             with "\\n[cut: N more characters]"
    tool     find_orders(customer, limit=10) -> list[dict]
    resource shop://documents/{name}: the whole document, for a person to attach
    prompt   answer_customer(question): tells the model to use the documents and name them

    The docstring of a tool is what the model reads: say what it does and when to use it.
    """
    server = MCPServer("shop", instructions="Documents and orders of a small shop. Read-only.")

    @server.tool()
    def list_documents() -> list[str]:
        """List the names of all shop documents. Call this first to see what exists."""
        return sorted(p.name for p in (pathlib.Path(folder) / "docs").glob("*.md"))

    @server.tool()
    def read_document(name: str) -> str:
        """Read one shop document by its exact name, for example refunds.md."""
        text = safe_document(folder, name).read_text(encoding="utf-8")
        return text if len(text) <= MAX_CHARS else f"{text[:MAX_CHARS]}\n[cut: {len(text) - MAX_CHARS} more characters]"

    @server.tool()
    def find_orders(customer: str, limit: int = 10) -> list[dict]:
        """List the orders of one customer (at most 20) with their status, for example customer c1."""
        return read_orders(folder, customer, limit)

    @server.resource("shop://documents/{name}")
    def document(name: str) -> str:
        """A whole shop document."""
        return safe_document(folder, name).read_text(encoding="utf-8")

    @server.prompt()
    def answer_customer(question: str) -> str:
        """Answer a customer's question from the shop's documents."""
        return f"Answer this customer: {question}\nUse the shop's documents, and name the document you used."

    return server
```

## Exercise notes

- **Exercise 1.** 16, 15 and 25 words. Sixty tools of this size would be more than 1,000 words in *every* model call; real descriptions are often longer.
- **Exercise 2.** Both changes give a new hash, and `allowed_tools` reports the tool under `changed` instead of offering it.
- **Exercise 3.** It kept working with `mcp` 2.4.1 and `langchain` 1.7.1. Still use `print(..., file=sys.stderr)` or `logging`: other clients read standard output strictly.
- **Exercise 4.** `ValueError`: only `Error executing tool a`. `ToolError`: the same start, followed by your text. The model can only correct what it can read.
- **Exercise 5.** The same three tools arrive. Missing: who is calling (authorisation), encryption (HTTPS), rate limits (E09-03) and a log of who asked for what (E09-07).

**Challenge.** Typical surprises: the agent reads far more files than you expected, and it calls a list function again and again because the result does not say that it is complete.

## Quiz answers

1. The model chooses a tool, the program or user attaches a resource, the user picks a prompt.
2. A second wall: if a query is ever built wrongly, it still cannot change anything.
3. `Error executing tool ...`, without the reason.
4. A tool that was approved changes its description or behaviour later.
5. A2A: the other side is an agent that plans by itself.
