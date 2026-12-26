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
    raise NotImplementedError


def read_orders(folder, customer, limit):
    """Rows of one customer from shop.db, ordered by id, as dicts with "id" and "status".

    Open the database read-only (uri "file:...?mode=ro"), pass the customer as a parameter and
    never return more than MAX_ROWS rows. A limit below 1 is a ToolError.
    """
    raise NotImplementedError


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
    raise NotImplementedError
