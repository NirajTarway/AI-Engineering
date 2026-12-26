# Lab: Tracing and evaluating with standard tools

**Goal:** Turn an agent's run into a trace, judge its path, and build a release gate.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`agent_app.py` (a small agent), `fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** read the callbacks at the end of the class: they are given, and call your `open` and `close`.
3. **You** implement `nearest_span`, `open` and `close`: the right parent, tokens, errors without their text.
4. **You** implement `path_of(messages)` and `problems(case, messages)`: what must happen, what must not, in which order.
5. **You** implement `gate(results, baseline)`: what used to work must still work.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `observe.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
