# E04-07 solutions: Tools that are hard to misuse

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`toolbox.py`** (also in [solution/toolbox.py](solution/toolbox.py))

```python
"""Tools that check arguments, ask before acting and act only once per key."""

TYPES = {"string": str, "integer": int, "number": (int, float), "boolean": bool}


def _type_ok(value, kind):
    if isinstance(value, bool):  # bool is a subclass of int: handle it first
        return kind == "boolean"
    return isinstance(value, TYPES[kind])


def validate_args(schema, args):
    problems = [f"missing: {n}" for n, rule in schema.items() if rule.get("required") and n not in args]
    for name, value in args.items():
        if name not in schema:
            problems.append(f"unknown: {name}")
        elif not _type_ok(value, schema[name]["type"]):
            problems.append(f"wrong type: {name}")
        elif "enum" in schema[name] and value not in schema[name]["enum"]:
            problems.append(f"not allowed: {name}")
    return sorted(problems)


def tool_spec(name, description, schema):
    props = {n: {k: rule[k] for k in ("type", "enum") if k in rule} for n, rule in schema.items()}
    required = sorted(n for n, rule in schema.items() if rule.get("required"))
    return {"type": "function", "function": {"name": name, "description": description,
            "parameters": {"type": "object", "properties": props, "required": required}}}


class ToolBox:
    def __init__(self, approve):
        self.approve = approve      # approve(name, args) -> bool, asked before a side effect
        self._tools = {}
        self._done = {}             # idempotency key -> successful reply

    def register(self, name, fn, schema, side_effect=False):
        self._tools[name] = (fn, schema, side_effect)

    def call(self, name, args, key=None):
        if name not in self._tools:
            return {"ok": False, "error": f"unknown tool: {name}"}
        fn, schema, side_effect = self._tools[name]
        problems = validate_args(schema, args)
        if problems:
            return {"ok": False, "error": "; ".join(problems)}
        if side_effect:
            if not key:
                return {"ok": False, "error": "idempotency key required"}
            if key in self._done:
                return self._done[key]
            if not self.approve(name, args):
                return {"ok": False, "error": "not approved"}
        try:
            reply = {"ok": True, "result": fn(**args)}
        except Exception as e:
            return {"ok": False, "error": f"failed: {e}"}
        if side_effect:
            self._done[key] = reply
        return reply
```

## Exercise notes

- **Exercise 1.** For example `reply_to_ticket(ticket_id, text)`: the recipient comes from the ticket, so the model cannot send mail to a stranger.
- **Exercise 2.** "Refund 20.00 for order A17 because it arrived late?" Show the amount in normal units, even though the tool uses cents.
- **Exercise 3.** Add the rule after the type check, so a wrong type is not also reported as too large.
- **Exercise 4.** Adapt between the two formats: E04-04 passes one string, so parse it as JSON and return `bad JSON` as an observation when that fails.
- **Exercise 5.** Refuse with an error such as `key reused with different arguments`. Returning the old result would hide a bug, and running it would break the promise.

**Challenge.** A careful answer finds at least one thing it can *change*, notes that its descriptions and results are untrusted text, and limits it to read-only access or a test account first.

## Quiz answers

1. Valid JSON can still hold wrong names, types, values or invented fields.
2. It makes a repeated request run only once.
3. People should not be asked about calls that cannot run, and approval should be about real values.
4. Those with side effects.
5. Trust, permissions and safety: you still decide what to connect and what it may do.
