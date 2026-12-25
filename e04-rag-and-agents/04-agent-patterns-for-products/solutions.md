# E04-04 solutions: Agent patterns for products

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`agent.py`** (also in [solution/agent.py](solution/agent.py))

```python
"""A bounded agent loop."""


def parse_action(text):
    text = text.strip()
    if text.startswith("FINAL:"):
        return ("final", text[len("FINAL:"):].strip(), None)
    if text.startswith("ACTION:") and "|" in text:
        name, arg = text[len("ACTION:"):].split("|", 1)
        return ("action", name.strip(), arg.strip())
    raise ValueError(f"cannot parse {text!r}")


class Memory:
    def __init__(self, max_items):
        self.max_items = max_items
        self._items = []

    def add(self, item):
        self._items.append(item)
        self._items = self._items[max(0, len(self._items) - self.max_items):]

    def items(self):
        return list(self._items)

    def text(self):
        return "\n".join(self._items)


def run_agent(model, tools, task, max_steps=5):
    memory, trace = Memory(10), []
    for _ in range(max_steps):
        reply = model.complete(task + "\n" + memory.text()).text
        try:
            kind, a, b = parse_action(reply)
        except ValueError:
            trace.append({"tool": None, "arg": reply, "observation": "error: bad format"})
            memory.add("error: bad format")
            continue
        if kind == "final":
            return {"status": "done", "answer": a, "trace": trace}
        if a not in tools:
            obs = f"error: unknown tool {a}"
        else:
            try:
                obs = str(tools[a](b))
            except Exception as e:
                obs = f"error: {e}"
        trace.append({"tool": a, "arg": b, "observation": obs})
        memory.add(f"{a}({b}) -> {obs}")
    return {"status": "step_limit", "answer": None, "trace": trace}
```

## Exercise notes

- **Exercise 1.** Add the lambda to `TOOLS` and a scripted `ACTION: upper | hello`.
- **Exercise 2.** With `max_steps=1` and a non-final reply the status is `step_limit`.
- **Exercise 3.** Count calls per tool in a dict and return an observation `error: budget` beyond the limit.
- **Exercise 4.** `json.dumps(step)` per trace item.
- **Exercise 5.** A refused approval becomes an observation like `error: not approved`.

**Challenge.** Good answers keep tools read-only by default, add write tools one at a time behind approval and justify the step limit with the longest legitimate run.

## Quiz answers

1. To stop the model from running tools you did not intend.
2. To bound cost and time of a runaway loop.
3. So the model can react and the loop does not crash.
4. Debugging and evaluation.
5. The context window is limited.
