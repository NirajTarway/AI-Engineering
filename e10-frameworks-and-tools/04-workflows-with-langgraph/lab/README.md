# Lab: Workflows with LangGraph

**Goal:** Build a reply workflow that drafts, checks, revises, waits for a person and sends exactly once.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`outbox.py` (a pretend mail server), `fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `find_problems(text)`: three rules in plain code.
3. **You** implement `after_check(state)`: approve, draft again, or give up.
4. **You** implement `build(model, outbox, checkpointer)`: five nodes and their edges. Read the comment in the docstring about each node.
5. **You** implement `start`, `waiting` and `answer`: the doors your web page would use.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `graph.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
