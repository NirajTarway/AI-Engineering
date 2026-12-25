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


from fakellm import FakeModel, TransientError
C = load("client")
OK = '{"label": "negative", "confidence": 0.9}'
def waits(model, retries=3):
    log = []
    try:
        r = C.call_with_retry(model, "hi", retries=retries, sleep=log.append)
    except Exception:
        r = None
    return r, log
check("returns at once when the model works", lambda: waits(FakeModel(default="ok"))[0].text == "ok", "no retry needed")
r, log = waits(FakeModel(default="ok", fail_first=2))
check("retries transient errors with doubling waits", lambda: r is not None and log == [1, 2], "wait 1, then 2")
r2, log2 = waits(FakeModel(default="ok", fail_first=9), retries=2)
check("gives up after the limit and re-raises", lambda: r2 is None and log2 == [1, 2], "2 retries means 3 attempts and 2 waits")
def _perm():
    class Bad:
        calls = 0
        def complete(self, p, **k):
            Bad.calls += 1
            raise KeyError("bad request")
    try:
        C.call_with_retry(Bad(), "x", sleep=lambda s: None)
    except KeyError:
        return Bad.calls == 1
    return False
check("does not retry other errors", _perm, "only TransientError is retried")
A = {"positive", "negative", "neutral"}
check("parse_label accepts a valid reply", lambda: C.parse_label(OK, A)["label"] == "negative", "JSON with label and confidence")
def _rejects(txt):
    try:
        C.parse_label(txt, A)
    except ValueError:
        return True
    return False
check("parse_label rejects bad replies", lambda: all(_rejects(t) for t in ["not json", '{"label": "angry", "confidence": 0.5}', '{"label": "neutral", "confidence": 2}', '{"label": "neutral"}', '{"label": ["neutral"], "confidence": 0.5}', '["neutral"]']), "invalid JSON, not an object, unknown label, a label that is a list (check its type first), confidence out of range, missing confidence")
check("classify returns the parsed answer", lambda: C.classify(FakeModel(default=OK, fail_first=1), "late again", A, sleep=lambda s: None)["label"] == "negative", "retry then parse")
def _repair():
    replies = iter(["oops", OK])
    m = FakeModel(default=lambda p: next(replies))
    res = C.classify(m, "x", A, sleep=lambda s: None)
    return res["label"] == "negative" and len(m.calls) == 2 and "invalid" in m.calls[1]
check("one repair call includes the error", _repair, "send the bad output's error back once, using the word 'invalid'")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
