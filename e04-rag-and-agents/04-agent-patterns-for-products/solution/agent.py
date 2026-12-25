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
