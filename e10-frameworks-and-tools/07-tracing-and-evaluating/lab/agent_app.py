"""A small agent to observe. Do not edit."""
from langchain.agents import create_agent
from langchain.tools import tool

ORDERS = {"A100": "shipped", "A200": "delivered"}


@tool
def order_status(order_id: str) -> str:
    """Look up the status of an order, for example A100."""
    if order_id not in ORDERS:
        raise KeyError(order_id)
    return ORDERS[order_id]


@tool
def cancel_order(order_id: str) -> str:
    """Cancel an order. Only when the customer clearly asks for it."""
    return f"{order_id} cancelled"


def build(model):
    return create_agent(model, tools=[order_status, cancel_order],
                        system_prompt="You help customers of a small shop. Look orders up; never guess.")
