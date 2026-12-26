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
    raise NotImplementedError


def recall(store, user):
    """All facts about ONE user as {key: value}."""
    raise NotImplementedError


def forget(store, user):
    """Delete everything about one user. Return how many facts were deleted."""
    raise NotImplementedError


def route(model, question):
    """Ask the model which specialists are needed (with_structured_output(Route,
    method="function_calling", include_raw=True)).

    Return their names without repeats, in the order of SPECIALISTS. If the reply does not
    fit the schema or names nobody, return ["policy"]: a safe default, not a crash.
    """
    raise NotImplementedError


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
    raise NotImplementedError
