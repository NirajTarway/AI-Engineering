# E10-03 solutions: Agents with LangChain

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`agent.py`** (also in [solution/agent.py](solution/agent.py))

```python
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
    order = own_order(order_id, runtime.context)
    return f"{order_id}: {order['status']}, total {order['total']}"


@tool
def refund(order_id: str, amount: int, runtime: ToolRuntime[Context]) -> str:
    """Pay back an amount for one of the customer's orders. A person approves every refund."""
    own_order(order_id, runtime.context)
    runtime.context.shop.refund(order_id, amount)
    return f"refunded {amount} for {order_id}"


def own_order(order_id, context):
    """The order, if it belongs to the customer in `context`. Otherwise raise ValueError with
    the SAME text for "does not exist" and "belongs to someone else": a different text would
    tell a stranger that the order exists."""
    order = context.shop.find(order_id)
    if order is None or order["customer"] != context.customer_id:
        raise ValueError(f"no order {order_id} for this customer")
    return order


def on_tool_error(error, request):
    """Turn a ValueError into a message for the model: "error: <text>".
    Return None for every other error, so that a real bug still stops the run."""
    return f"error: {error}" if isinstance(error, ValueError) else None


def build_agent(model, max_tool_calls=4):
    """create_agent with both tools, SYSTEM, Context as context_schema, an InMemorySaver, and

    - ToolErrorMiddleware with on_tool_error,
    - ToolCallLimitMiddleware: at most `max_tool_calls` per run; further calls are refused
      with a message and the model may still answer (the default behaviour),
    - ModelCallLimitMiddleware: at most `max_tool_calls` + 2 model calls per run, then the run
      ends: a stubborn model ignores the refusals and would go on asking,
    - HumanInTheLoopMiddleware: `refund` waits for "approve" or "reject".
    """
    return create_agent(
        model,
        tools=[order_status, refund],
        system_prompt=SYSTEM,
        context_schema=Context,
        checkpointer=InMemorySaver(),
        middleware=[
            ToolErrorMiddleware(on_tool_error),
            ToolCallLimitMiddleware(run_limit=max_tool_calls),
            ModelCallLimitMiddleware(run_limit=max_tool_calls + 2, exit_behavior="end"),
            HumanInTheLoopMiddleware(interrupt_on={"refund": {"allowed_decisions": ["approve", "reject"]}}),
        ],
    )


def report(state):
    """What your program needs to know after a run.

    If the run waits for a person: {"status": "waiting", "asks": [(tool, args), ...]}.
    Otherwise: {"status": "done", "answer": <text of the last message>}.
    """
    if state.get("__interrupt__"):
        asks = [(a["name"], a["args"]) for i in state["__interrupt__"] for a in i.value["action_requests"]]
        return {"status": "waiting", "asks": asks}
    return {"status": "done", "answer": state["messages"][-1].text}


def ask(agent, context, thread, text):
    """Send one customer message in a conversation `thread` and return its report."""
    state = agent.invoke({"messages": [{"role": "user", "content": text}]},
                         config={"configurable": {"thread_id": thread}}, context=context)
    return report(state)


def decide(agent, context, thread, approve, reason=""):
    """Continue a waiting run: approve, or reject with a reason the model can read."""
    decision = {"type": "approve"} if approve else {"type": "reject", "message": reason}
    state = agent.invoke(Command(resume={"decisions": [decision]}),
                         config={"configurable": {"thread_id": thread}}, context=context)
    return report(state)
```

## Exercise notes

- **Exercise 1.** `order_id` (string) and `amount` (integer), and the docstring. It does not see `runtime`, the customer's id or the shop.
- **Exercise 2.** 3, 4 and 5: always `max_tool_calls + 2`.
- **Exercise 3.** The run stops and reports `waiting`, as before. But `decide` fails: `RuntimeError: Cannot use Command(resume=...) without checkpointer`. The approval can never be used. Test the way *back*, not only the pause.
- **Exercise 4.** `[('A200', 50)]`. The model reads a note that a human reviewer replaced the call, with the executed arguments, and then the result.
- **Exercise 5.** The second call contains `My address is 5 Main Street`. Fix: store the owner of each thread, and refuse a thread that belongs to someone else, or build the thread id on the server from the customer's id.

**Challenge.** Good answers check the order's state (not shipped yet), take the customer from the context, and confirm to the *old* contact address. A changed delivery address is a classic way to steal parcels.

## Quiz answers

1. Nothing: it is filled in by LangChain and is not part of the schema.
2. It answers further calls with a refusal; a stubborn model goes on asking and costs a model call each time.
3. A different text would tell a stranger that the order exists.
4. The waiting run must be stored somewhere until the person decides.
5. Any you did not expect, such as a `ZeroDivisionError`: that is a bug and must reach you.
