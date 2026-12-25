# Lab: Tools that are hard to misuse

**Goal:** Build a toolbox that checks arguments, asks before side effects and runs each action once.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `toolbox.py`. A **schema** maps each argument name to a rule such as `{"type": "integer", "required": True}`, with an optional `"enum": [...]`. Types are `string`, `integer`, `number` and `boolean`. `required` defaults to `False`.
3. **You** implement `validate_args(schema, args)`: a sorted list of problems: `missing: x`, `unknown: x`, `wrong type: x`, and `not allowed: x` for a value outside its enum (only when the type is right). A boolean is **not** an integer or a number.
4. **You** implement `tool_spec(name, description, schema)`: `{"type": "function", "function": {"name", "description", "parameters"}}`, where `parameters` is `{"type": "object", "properties": {arg: {"type": ..., and "enum" if given}}, "required": [sorted names]}`. Many chat APIs use this shape.
5. **You** implement `ToolBox.call(name, args, key=None)`, which returns `{"ok": True, "result": ...}` or `{"ok": False, "error": ...}`. In this order: `unknown tool: <name>`; the problems joined with `; `; for a side effect, `idempotency key required` if there is no key, then the stored reply if the key was already used, then `not approved` unless `approve(name, args)` is true; then run the function.
6. **You** if the function raises, return `failed: <message>`. Store only **successful** side effects under their key, so that a failed one can be tried again.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

The [live labs](../../../live/README.md) run code like this against a real model on your own computer or an API. This step is optional and is not checked. Never paste a real key into a lab file.
