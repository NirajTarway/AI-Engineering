"""Long-term memory, and a team of specialists behind a router."""
import operator
import re
from typing import Annotated, Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send
from pydantic import BaseModel, Field

SPECIALISTS = ("orders", "products", "policy")


class Route(BaseModel):
    """Which specialists are needed to answer the question. Choose as few as possible."""

    specialists: list[Literal["orders", "products", "policy"]] = Field(
        description="orders: one customer's own order. products: size, material, stock. policy: refunds, delivery rules")


class State(TypedDict, total=False):
    question: str
    user: str
    chosen: list[str]
    findings: Annotated[list[dict], operator.add]  # parallel branches write here at the same time
    answer: str


def remember(store, user, key, value):
    """Keep one fact about a user, in the namespace ("users", user), as {"value": value}.

    Raise ValueError, and store nothing, if the value contains 12 or more digits (spaces and
    dashes between them do not count) or something that looks like a key ("sk-...").
    """
    if re.search(r"\d(?:[ -]?\d){11,}", value) or "sk-" in value:
        raise ValueError("this looks like a secret; it is not stored")
    store.put(("users", user), key, {"value": value})


def recall(store, user):
    """All facts about ONE user as {key: value}."""
    return {item.key: item.value["value"] for item in store.search(("users", user), limit=100)}


def forget(store, user):
    """Delete everything about one user. Return how many facts were deleted."""
    keys = list(recall(store, user))
    for key in keys:
        store.delete(("users", user), key)
    return len(keys)


def route(model, question):
    """Ask the model which specialists are needed (with_structured_output(Route,
    method="function_calling", include_raw=True)).

    Return their names without repeats, in the order of SPECIALISTS. If the reply does not
    fit the schema or names nobody, return ["policy"]: a safe default, not a crash.
    """
    reply = model.with_structured_output(Route, method="function_calling", include_raw=True).invoke(
        f"Choose the specialists for this customer question: {question}")["parsed"]
    chosen = [s for s in SPECIALISTS if reply and s in reply.specialists]
    return chosen or ["policy"]


def build_team(model, specialists, store):
    """router -> one branch per chosen specialist, in parallel -> merge.

    `specialists` maps a name to a function (question, facts) -> text, where `facts` is what
    `recall` knows about the user.
    router  sets `chosen`
    work    runs one specialist; adds {"by": name, "text": ...}. If the specialist raises,
            add {"by": name, "error": "<ErrorType>"} instead: one failure must not lose the rest.
    merge   sorts the findings in the order of SPECIALISTS (branches finish in any order) and asks
            the model for one reply. Only failures: no model call, answer "A person will reply."
    """
    def router(state):
        return {"chosen": route(model, state["question"])}

    def fan_out(state):
        return [Send("work", {"name": n, "question": state["question"], "user": state["user"]}) for n in state["chosen"]]

    def work(task):
        try:
            text = specialists[task["name"]](task["question"], recall(store, task["user"]))
            return {"findings": [{"by": task["name"], "text": text}]}
        except Exception as error:
            return {"findings": [{"by": task["name"], "error": type(error).__name__}]}

    def merge(state):
        findings = sorted(state["findings"], key=lambda f: SPECIALISTS.index(f["by"]))
        good = [f"{f['by']}: {f['text']}" for f in findings if "text" in f]
        if not good:
            return {"answer": "A person will reply."}
        failed = [f["by"] for f in findings if "error" in f]
        note = f"\nNot available, say so: {', '.join(failed)}" if failed else ""
        prompt = f"Customer: {state['question']}\nFindings:\n" + "\n".join(good) + note + "\nWrite one short reply."
        return {"answer": model.invoke(prompt).text}

    graph = StateGraph(State)
    graph.add_node("router", router)
    graph.add_node("work", work)
    graph.add_node("merge", merge)
    graph.add_edge(START, "router")
    graph.add_conditional_edges("router", fan_out, ["work"])
    graph.add_edge("work", "merge")
    graph.add_edge("merge", END)
    return graph.compile()
