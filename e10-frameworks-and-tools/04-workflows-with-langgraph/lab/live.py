"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
import pathlib
import tempfile

from graph import build, start
from langgraph.checkpoint.memory import InMemorySaver
from outbox import Outbox
from realmodel import connect

QUESTIONS = [
    "Where is my parcel? It should have been here on Monday.",
    "Can you deliver it today?",
    "When exactly will it arrive?",
    "The shirt is too small. What now?",
    "Your shop is terrible! I want an answer today!",
    "Do you deliver tomorrow if I order now?",
]

app = build(connect(), Outbox(pathlib.Path(tempfile.mkdtemp()) / "outbox.json"), InMemorySaver())
for n, question in enumerate(QUESTIONS):
    state = start(app, str(n), question)
    end = state.get("result", "waits for a person")
    print(f"\n{question}\n  drafts: {state['drafts']}, last problems: {state['problems']}, {end}\n  {state['draft']}")
