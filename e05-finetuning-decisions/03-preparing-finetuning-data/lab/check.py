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


import json
F = load("ftdata")
R = lambda u, a, s=None: F.to_chat_record(u, a, s)
check("to_chat_record with and without a system message", lambda: R("q", "a") == {"messages": [{"role": "user", "content": "q"}, {"role": "assistant", "content": "a"}]} and R("q", "a", "be brief")["messages"][0] == {"role": "system", "content": "be brief"}, "system first, only when given")
check("a good record has no problems", lambda: F.validate_record(R("q", "a", "s")) == [] and F.validate_record(R("q", "a")) == [], "valid orders")
check("validate_record finds empty content", lambda: "empty content" in F.validate_record(R("q", "  ")), "whitespace counts as empty")
check("validate_record finds missing and misordered roles", lambda: "no assistant message" in F.validate_record({"messages": [{"role": "user", "content": "q"}]}) and "bad order" in F.validate_record({"messages": [{"role": "assistant", "content": "a"}, {"role": "user", "content": "q"}]}) and "no user message" in F.validate_record({"messages": [{"role": "assistant", "content": "a"}]}), "three kinds of problem")
check("dedupe keeps the first per user message", lambda: [r["messages"][1]["content"] for r in F.dedupe_records([R("What  is X?", "one"), R("what is x?", "two"), R("other", "three")])] == ["one", "three"] or [r["messages"][-1]["content"] for r in F.dedupe_records([R("What  is X?", "one"), R("what is x?", "two"), R("other", "three")])] == ["one", "three"], "normalise case and spaces")
recs = safe(lambda: [R(f"question {i}", f"answer {i}") for i in range(200)], [])
tr, va = safe(lambda: F.split_train_val(recs, 0.2, seed=1), ([], []))
check("split is deterministic, complete and near the requested share", lambda: len(recs) == 200 and (tr, va) == F.split_train_val(recs, 0.2, seed=1) and len(tr) + len(va) == 200 and 25 <= len(va) <= 55, "about 40 of 200")
check("a different seed gives a different split; no leakage", lambda: F.split_train_val(recs, 0.2, seed=2) != (tr, va) and F.leakage(tr, va) == [] and F.leakage([R("Same", "a")], [R(" same ", "b")]) == ["same"], "hash includes the seed")
check("to_jsonl writes one sorted JSON object per line", lambda: (lambda t: len(t.splitlines()) == 2 and json.loads(t.splitlines()[0]) == R("q", "a") and not t.endswith("\n") and t.splitlines()[0].startswith('{"messages"'))(F.to_jsonl([R("q", "a"), R("r", "b")])), "json.dumps(sort_keys=True)")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
