# Lab: Memory and several agents

**Goal:** Build a long-term memory and a team of specialists that survives a failure.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `remember`, `recall` and `forget`: one namespace per user, and no secrets.
3. **You** implement `route(model, question)`: a fixed order, no repeats, a safe default.
4. **You** implement `build_team(model, specialists, store)`: router, parallel work, merge. Look at the reducer in `State`.
5. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `team.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
