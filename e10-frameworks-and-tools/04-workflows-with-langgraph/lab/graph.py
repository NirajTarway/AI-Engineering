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
    raise NotImplementedError


def after_check(state) -> Literal["draft", "approve", "give_up"]:
    """The next node: "approve" if there are no problems, "draft" if there are and fewer than
    MAX_DRAFTS drafts were written, else "give_up"."""
    raise NotImplementedError


def build(model, outbox, checkpointer):
    """The compiled graph. Every node adds its own name to `path`.

    draft    ask the model; after a failed check, name the problems in the prompt
    check    find_problems
    approve  interrupt({"question", "draft"}); the answer is {"approve": bool, "edited": str (optional)}.
             Go to "send" (with the edited text, if there is one) or to END with result "rejected".
    send     outbox.send(key, draft) with the thread id as the key; result "sent"
    give_up  result "needs a person"
    """
    raise NotImplementedError


def start(app, thread, question):
    """Run a new question until it ends or waits. Return the state."""
    raise NotImplementedError


def waiting(app, thread):
    """The payload a person must decide on, or None if this thread is not waiting."""
    raise NotImplementedError


def answer(app, thread, approve, edited=""):
    """Continue a waiting thread with the person's decision. If the thread is not waiting,
    raise ValueError (a second click on "approve" must not start anything)."""
    raise NotImplementedError
