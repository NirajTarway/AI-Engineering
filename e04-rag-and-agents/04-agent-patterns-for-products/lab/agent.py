"""A bounded agent loop."""


def parse_action(text):
    raise NotImplementedError("('action', name, arg) or ('final', answer, None); else ValueError")


class Memory:
    def __init__(self, max_items):
        self.max_items = max_items
        self._items = []

    def add(self, item):
        raise NotImplementedError("keep only the last max_items")

    def items(self):
        raise NotImplementedError("list of kept items")

    def text(self):
        raise NotImplementedError("items joined by newlines")


def run_agent(model, tools, task, max_steps=5):
    raise NotImplementedError("bounded loop: parse, allowlist, observe, trace")
