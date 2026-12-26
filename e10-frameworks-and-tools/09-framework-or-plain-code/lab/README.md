# Lab: Framework or plain code?

**Goal:** Measure three versions of one agent, then write a decision.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`tools_and_cases.py`, `plain.py`, `with_langchain.py`, `with_langgraph.py`, `fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** read the three versions. Which one could you explain to a colleague in five minutes?
3. **You** implement `run_cases(ask, cases)`: a crash is a failed case.
4. **You** implement `code_lines(path)` and `packages_behind(name)`.
5. **You** implement `choose(results, needs)`: the smallest version that fits, and never one that fails its tests.
6. **You** copy `DECISION.template.md` to `DECISION.md` and write your decision with the numbers you measured.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `compare.py` and `DECISION.md`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
