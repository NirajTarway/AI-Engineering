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
