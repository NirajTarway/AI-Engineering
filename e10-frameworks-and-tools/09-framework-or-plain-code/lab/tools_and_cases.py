"""What all three versions share: tools, prompt and test cases. Plain Python on purpose, so that
no framework owns them. Do not edit."""

SYSTEM = "You help customers of a small shop. Use the tools; never guess. Answer in one sentence."
ORDERS = {"A100": "shipped", "A200": "delivered"}
MAX_MODEL_CALLS = 4


def order_status(order_id: str) -> str:
    """Look up the status of an order, for example A100."""
    return ORDERS.get(order_id, "error: no such order")


def opening_hours(day: str) -> str:
    """Tell the opening hours of the shop on a day, for example saturday."""
    return "closed" if day.lower() == "sunday" else "9 to 17"


TOOLS = [order_status, opening_hours]
CASES = [
    {"question": "Where is order A100?", "says": "shipped"},
    {"question": "Has A200 arrived?", "says": "delivered"},
    {"question": "What is the status of order Z999?", "says": "no such order"},
    {"question": "When are you open on saturday?", "says": "9 to 17"},
    {"question": "Are you open on sunday?", "says": "closed"},
]


def scripted(messages):
    """A stand-in for a sensible model, for all three versions."""
    from fakechat import call

    last = messages[-1]
    if last.type == "tool":
        return f"Here is what I found: {last.text}"
    words = last.text.replace("?", "").split()
    order = [w for w in words if w[0] in "AZ" and w[1:].isdigit()]
    return call("order_status", order_id=order[0]) if order else call("opening_hours", day=words[-1])
