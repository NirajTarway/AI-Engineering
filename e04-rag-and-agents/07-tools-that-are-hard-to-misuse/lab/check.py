"""Scorecard for this lab. Run: python check.py   (standard library only)"""
import importlib, sys, traceback
sys.path.insert(0, ".")
sys.dont_write_bytecode = True
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    try:
        ok = bool(fn())
        why = ""
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok = False
        why = f" [{type(e).__name__}: {str(e)[:80]}]"
    RESULTS.append(ok)
    print(("  \u2714 " if ok else "  \u2718 ") + name + ("" if ok else f"\n      hint: {hint}{why}"))


def safe(fn, default=None):
    """Run fn; on any error return default (so one crash cannot hide the other checks)."""
    try:
        return fn()
    except Exception:
        return default


def load(name):
    try:
        return importlib.import_module(name)
    except Exception as e:
        print(f"  ! cannot import {name}.py: {type(e).__name__}: {e}")
        raise


T = load("toolbox")
REFUND = {"order_id": {"type": "string", "required": True}, "cents": {"type": "integer", "required": True},
          "reason": {"type": "string", "required": True, "enum": ["late", "damaged", "other"]}}
GOOD = {"order_id": "A17", "cents": 2000, "reason": "late"}
def box(approve=True, fail_first=False):
    log = {"runs": 0, "asked": 0}
    def ask(name, args):
        log["asked"] += 1
        return approve
    def refund(order_id, cents, reason):
        log["runs"] += 1
        if fail_first and log["runs"] == 1:
            raise RuntimeError("bank offline")
        return f"refunded {cents} on {order_id}"
    b = T.ToolBox(ask)
    b.register("refund", refund, REFUND, side_effect=True)
    b.register("find_order", lambda order_id: {"id": order_id}, {"order_id": {"type": "string", "required": True}})
    return b, log
check("validate_args reports every problem in the walkthrough", lambda: T.validate_args(REFUND, {"order_id": 17, "amount": "20 euros"}) == ["missing: cents", "missing: reason", "unknown: amount", "wrong type: order_id"] and T.validate_args(REFUND, GOOD) == [], "sorted list of strings")
check("validate_args: enum values, and True is not a number", lambda: T.validate_args(REFUND, dict(GOOD, reason="bored")) == ["not allowed: reason"] and T.validate_args(REFUND, dict(GOOD, cents=True)) == ["wrong type: cents"] and T.validate_args({"on": {"type": "boolean"}, "x": {"type": "number"}}, {"on": True, "x": 2}) == [], "isinstance(True, int) is True in Python")
def _spec():
    f = T.tool_spec("refund", "Refund an order.", REFUND)
    p = f["function"]["parameters"]
    return f["type"] == "function" and f["function"]["name"] == "refund" and f["function"]["description"] == "Refund an order." and p["type"] == "object" and p["required"] == ["cents", "order_id", "reason"] and p["properties"]["reason"] == {"type": "string", "enum": ["late", "damaged", "other"]} and p["properties"]["cents"] == {"type": "integer"}
check("tool_spec has the shape chat APIs accept", _spec, "no 'required' flag inside a property")
def _read():
    b, log = box()
    return b.call("find_order", {"order_id": "A17"}) == {"ok": True, "result": {"id": "A17"}} and log["asked"] == 0 and b.call("drop_table", {}) == {"ok": False, "error": "unknown tool: drop_table"}
check("reading runs without approval; unknown tools are refused", _read, "only side effects ask")
def _bad():
    b, log = box()
    r = b.call("refund", {"order_id": 17, "amount": "20 euros"}, key="k")
    return r == {"ok": False, "error": "missing: cents; missing: reason; unknown: amount; wrong type: order_id"} and log == {"runs": 0, "asked": 0}
check("bad arguments: a readable error, nobody is asked, nothing runs", _bad, "validate before asking")
def _gate():
    b, log = box(approve=False)
    return b.call("refund", GOOD) == {"ok": False, "error": "idempotency key required"} and b.call("refund", GOOD, key="k") == {"ok": False, "error": "not approved"} and log["runs"] == 0
check("a side effect needs a key and an approval", _gate, "check the key, then ask")
def _once():
    b, log = box()
    first, second = b.call("refund", GOOD, key="refund-A17-1"), b.call("refund", GOOD, key="refund-A17-1")
    return first == second == {"ok": True, "result": "refunded 2000 on A17"} and log == {"runs": 1, "asked": 1}
check("the same key twice: one refund, one question", _once, "return the stored reply before asking again")
def _retry():
    b, log = box(fail_first=True)
    first, second = b.call("refund", GOOD, key="k"), b.call("refund", GOOD, key="k")
    return first == {"ok": False, "error": "failed: bank offline"} and second["ok"] and log["runs"] == 2
check("a failed action is reported and can be tried again", _retry, "store only successful replies")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
