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
T = load("trace")
def mk():
    t = T.Trace()
    for s in (T.make_span("retrieve", 0, 40), T.make_span("model", 40, 940, tokens=300), T.make_span("guard", 940, 945)):
        t.add(s)
    return t
check("make_span builds the record", lambda: T.make_span("a", 1, 2, tokens=5) == {"name": "a", "start": 1, "end": 2, "attrs": {"tokens": 5}}, "name, start, end, attrs")
check("redact hides sensitive keys in any case", lambda: T.redact({"api_key": "x", "Password": "y", "model": "m", "n": 3}) == {"api_key": "[REDACTED]", "Password": "[REDACTED]", "model": "m", "n": 3} and T.redact({"tokens": 300, "access_token": "t"}) == {"tokens": 300, "access_token": "[REDACTED]"}, "key, secret, token, password; but token COUNTS must stay readable")
check("redact cleans key-like strings and emails in text", lambda: T.redact({"text": "mail a@b.example key sk-FAKE-abc12345 ok"}) == {"text": "mail [email] key [REDACTED] ok"}, "mask inside values too")
check("total_ms and slowest", lambda: mk().total_ms() == 945 and mk().slowest() == "model" and T.Trace().total_ms() == 0 and T.Trace().slowest() is None, "945 ms; model is slowest")
def _line():
    t = T.Trace(); t.add(T.make_span("m", 0, 5, api_key="sk-FAKE-abc12345", n=1))
    d = json.loads(t.to_json_line())
    return d["spans"][0]["attrs"] == {"api_key": "[REDACTED]", "n": 1} and "sk-FAKE" not in t.to_json_line() and "\n" not in t.to_json_line()
check("to_json_line is one redacted line", _line, "redact each span's attrs before dumping")
def traces(n, err_at=(), slow_at=()):
    out = []
    for i in range(n):
        t = T.Trace()
        t.add(T.make_span("model", 0, 2100 if i in slow_at else 1000, tokens=280, error=(i in err_at)))
        out.append(t)
    return out
S = safe(lambda: T.summarize_traces(traces(20, err_at=(3,), slow_at=(19,))), {})
check("summarize: count and error rate", lambda: S["count"] == 20 and abs(S["error_rate"] - 0.05) < 1e-9, "1 error in 20")
check("summarize: nearest-rank p95 and mean tokens", lambda: S["p95_ms"] == 1000 and abs(S["mean_tokens"] - 280) < 1e-9 and T.summarize_traces(traces(20, slow_at=(18, 19)))["p95_ms"] == 2100, "rank ceil(0.95 * 20) = 19: the 19th smallest value")
check("summarize of nothing", lambda: T.summarize_traces([]) == {"count": 0, "error_rate": 0.0, "p95_ms": 0, "mean_tokens": 0.0}, "zeros")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
