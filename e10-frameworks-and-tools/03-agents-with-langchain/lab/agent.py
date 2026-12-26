"""A support agent with two tools, limits and a person who approves refunds."""
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.agents.middleware import (HumanInTheLoopMiddleware, ModelCallLimitMiddleware, ToolCallLimitMiddleware,
                                         ToolErrorMiddleware)
from langchain.tools import ToolRuntime, tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from shop import Shop

SYSTEM = "You help customers of a small shop. Use the tools; never guess an order's status."


@dataclass
class Context:
    """What YOUR program knows about this request. The model never sees or sets it."""

    customer_id: str
    shop: Shop


@tool
def order_status(order_id: str, runtime: ToolRuntime[Context]) -> str:
    """Look up the status and total of one of the customer's orders, for example A100."""
    raise NotImplementedError


@tool
def refund(order_id: str, amount: int, runtime: ToolRuntime[Context]) -> str:
    """Pay back an amount for one of the customer's orders. A person approves every refund."""
    raise NotImplementedError


def own_order(order_id, context):
    """The order, if it belongs to the customer in `context`. Otherwise raise ValueError with
    the SAME text for "does not exist" and "belongs to someone else": a different text would
    tell a stranger that the order exists."""
    raise NotImplementedError


def on_tool_error(error, request):
    """Turn a ValueError into a message for the model: "error: <text>".
    Return None for every other error, so that a real bug still stops the run."""
    raise NotImplementedError


def build_agent(model, max_tool_calls=4):
    """create_agent with both tools, SYSTEM, Context as context_schema, an InMemorySaver, and

    - ToolErrorMiddleware with on_tool_error,
    - ToolCallLimitMiddleware: at most `max_tool_calls` per run; further calls are refused
      with a message and the model may still answer (the default behaviour),
    - ModelCallLimitMiddleware: at most `max_tool_calls` + 2 model calls per run, then the run
      ends: a stubborn model ignores the refusals and would go on asking,
    - HumanInTheLoopMiddleware: `refund` waits for "approve" or "reject".
    """
    raise NotImplementedError


def report(state):
    """What your program needs to know after a run.

    If the run waits for a person: {"status": "waiting", "asks": [(tool, args), ...]}.
    Otherwise: {"status": "done", "answer": <text of the last message>}.
    """
    raise NotImplementedError


def ask(agent, context, thread, text):
    """Send one customer message in a conversation `thread` and return its report."""
    raise NotImplementedError


def decide(agent, context, thread, approve, reason=""):
    """Continue a waiting run: approve, or reject with a reason the model can read."""
    raise NotImplementedError
