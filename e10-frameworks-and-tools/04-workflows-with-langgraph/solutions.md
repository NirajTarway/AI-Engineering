# E10-04 solutions: Workflows with LangGraph

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`graph.py`** (also in [solution/graph.py](solution/graph.py))

```python
"""A reply workflow as a graph: draft, check, revise, approve, send."""
import operator
from typing import Annotated, Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

MAX_DRAFTS = 3


class State(TypedDict, total=False):
    question: str
    draft: str
    problems: list[str]
    drafts: int
    path: Annotated[list[str], operator.add]  # a reducer: updates are added, not replaced
    result: str


def find_problems(text):
    """Rules a reply must follow. Return the broken ones, in this order:
    "too long" (more than 60 words), "promises a date" (contains "tomorrow" or "today"),
    "no greeting" (does not start with "Hello"). Ignore upper and lower case."""
    low = text.lower().strip()
    rules = [("too long", len(low.split()) > 60), ("promises a date", "tomorrow" in low or "today" in low),
             ("no greeting", not low.startswith("hello"))]
    return [name for name, broken in rules if broken]


def after_check(state) -> Literal["draft", "approve", "give_up"]:
    """The next node: "approve" if there are no problems, "draft" if there are and fewer than
    MAX_DRAFTS drafts were written, else "give_up"."""
    if not state["problems"]:
        return "approve"
    return "draft" if state["drafts"] < MAX_DRAFTS else "give_up"


def build(model, outbox, checkpointer):
    """The compiled graph. Every node adds its own name to `path`.

    draft    ask the model; after a failed check, name the problems in the prompt
    check    find_problems
    approve  interrupt({"question", "draft"}); the answer is {"approve": bool, "edited": str (optional)}.
             Go to "send" (with the edited text, if there is one) or to END with result "rejected".
    send     outbox.send(key, draft) with the thread id as the key; result "sent"
    give_up  result "needs a person"
    """
    def draft(state):
        prompt = f"Write a short, friendly reply that starts with 'Hello'. Customer: {state['question']}"
        if state.get("problems"):
            prompt += f"\nYour last draft was: {state['draft']}\nFix: {', '.join(state['problems'])}"
        return {"draft": model.invoke(prompt).text, "drafts": state.get("drafts", 0) + 1, "path": ["draft"]}

    def check(state):
        return {"problems": find_problems(state["draft"]), "path": ["check"]}

    def approve(state) -> Command[Literal["send", END]]:
        # On resume this function runs again FROM THE TOP: nothing before interrupt() may change the world.
        answer = interrupt({"question": state["question"], "draft": state["draft"]})
        if not answer["approve"]:
            return Command(goto=END, update={"result": "rejected", "path": ["approve"]})
        return Command(goto="send", update={"draft": answer.get("edited") or state["draft"], "path": ["approve"]})

    def send(state, config):
        outbox.send(config["configurable"]["thread_id"], state["draft"])
        return {"result": "sent", "path": ["send"]}

    def give_up(state):
        return {"result": "needs a person", "path": ["give_up"]}

    graph = StateGraph(State)
    for node in (draft, check, approve, send, give_up):
        graph.add_node(node.__name__, node)
    graph.add_edge(START, "draft")
    graph.add_edge("draft", "check")
    graph.add_conditional_edges("check", after_check)
    graph.add_edge("send", END)
    graph.add_edge("give_up", END)
    return graph.compile(checkpointer=checkpointer)


def start(app, thread, question):
    """Run a new question until it ends or waits. Return the state."""
    return app.invoke({"question": question}, {"configurable": {"thread_id": thread}})


def waiting(app, thread):
    """The payload a person must decide on, or None if this thread is not waiting."""
    state = app.get_state({"configurable": {"thread_id": thread}})
    return state.interrupts[0].value if state.interrupts else None


def answer(app, thread, approve, edited=""):
    """Continue a waiting thread with the person's decision. If the thread is not waiting,
    raise ValueError (a second click on "approve" must not start anything)."""
    if waiting(app, thread) is None:
        raise ValueError(f"thread {thread} is not waiting for a decision")
    return app.invoke(Command(resume={"approve": approve, "edited": edited}), {"configurable": {"thread_id": thread}})
```

## Exercise notes

- **Exercise 1.** The same five nodes; LangGraph draws the conditional edges as dotted lines.
- **Exercise 2.** One draft: 4 before, 6 after. Two drafts: 6 before, 8 after.
- **Exercise 3.** `['reminder sent', 'reminder sent']`. It belongs into its own node before `approve`: a finished node is not repeated.
- **Exercise 4.** `send` ran twice, one mail exists, the model was asked once. The run continued at `send`, and the key made the repetition harmless.
- **Exercise 5.** About 15 lines. Missing: waiting without holding a process, continuing after a restart, the history of steps, and a picture. If you need none of them, keep the function.

**Challenge.** Do not let the graph sleep. A scheduled job looks for waiting threads that are too old and continues them with a decision such as `{"reassign": ...}`.

## Quiz answers

1. Only the fields that changed.
2. When several updates must be combined, for example a history or parallel branches.
3. The whole node that was interrupted, from its first line.
4. The node can fail after the mail was accepted and then run again.
5. When the work is short, does not wait and has no branches.
