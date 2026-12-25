# Lab: Agent patterns for products

**Goal:** Build a bounded agent loop with an allowlist, error handling, a trace and bounded memory.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `agent.py`.
3. **You** implement `parse_action(text)`: `ACTION: name | argument` returns `("action", name, argument)`; `FINAL: answer` returns `("final", answer, None)`; anything else raises `ValueError`. Strip spaces around parts.
4. **You** implement `Memory(max_items)` with `add(item)` and `items()` (a list of the last `max_items`) and `text()` (items joined with a newline).
5. **You** implement `run_agent(model, tools, task, max_steps=5)`: each step call `model.complete` with the task plus the memory text; parse the reply; on `final` return `{"status": "done", "answer": ..., "trace": trace}`; for an action, if the tool is not in `tools` the observation is `error: unknown tool <name>`; otherwise call it with the argument and use `str(result)`; if it raises, the observation is `error: <message>`; append `{"tool", "arg", "observation"}` to the trace and `name(arg) -> observation` to memory. If the reply cannot be parsed, record the observation `error: bad format` (tool `None`). After `max_steps` return `{"status": "step_limit", "answer": None, "trace": trace}`.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
