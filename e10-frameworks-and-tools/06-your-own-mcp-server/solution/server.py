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
