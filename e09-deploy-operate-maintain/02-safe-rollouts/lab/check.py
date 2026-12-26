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


import hashlib
R = load("rollout")
USERS = [f"user{i}" for i in range(2000)]
check("bucket is stable and depends on the salt", lambda: R.bucket("ana", "r1") == int(hashlib.sha256(b"r1:ana").hexdigest(), 16) % 100 and any(R.bucket(u, "r1") != R.bucket(u, "r2") for u in USERS[:20]), "SHA-256 of 'salt:user', modulo 100")
def _assign():
    five, more = [{u for u in USERS if R.assign(u, p, "r1") == "new"} for p in (5, 25)]
    return five < more and 60 <= len(five) <= 140 and 420 <= len(more) <= 580 and all(R.assign(u, 0, "r1") == "old" and R.assign(u, 100, "r1") == "new" for u in USERS[:200])
check("assign: widening only adds users, and the shares are about right", _assign, "bucket < percent")
def _shadow():
    log = []
    def boom(p): raise TimeoutError("x")
    a = R.shadow(lambda p: "old", lambda p: "new", "q", log)
    b = R.shadow(lambda p: "old", boom, "q", log)
    c = R.shadow(lambda p: "x", lambda p: "x", "q", log)
    return (a, b, c) == ("old", "old", "x") and [r["new"] for r in log] == ["new", "error: TimeoutError", "x"] and [r["same"] for r in log] == [False, False, True] and log[0]["prompt"] == "q" and log[0]["old"] == "old"
check("shadow: the user always gets the old answer", _shadow, "catch errors of new only")
OLD = {"n": 1000, "bad": 40}
V = lambda n, bad, **k: R.canary_verdict(OLD, {"n": n, "bad": bad}, **k)
check("canary_verdict: wait, go and rollback", lambda: V(100, 5) == "wait" and V(200, 12) == "go" and V(200, 13) == "rollback" and V(1000, 60) == "go" and V(1000, 61) == "rollback", "limit = 0.04 + 0.02; exactly at the limit is a go")
check("canary_verdict stops early when waiting cannot help", lambda: V(50, 13) == "rollback" and V(50, 12) == "wait" and V(0, 0) == "wait" and R.canary_verdict({"n": 0, "bad": 0}, {"n": 500, "bad": 1}) == "wait" and V(50, 5, min_n=50, max_extra=0.0) == "rollback", "compare with limit * max(n, min_n); no old data means wait")
check("next_stage", lambda: R.next_stage([5, 25, 100], 0, "go") == 5 and R.next_stage([5, 25, 100], 5, "go") == 25 and R.next_stage([5, 25, 100], 25, "wait") == 25 and R.next_stage([5, 25, 100], 25, "rollback") == 0 and R.next_stage([5, 25, 100], 100, "go") == 100, "go to the next larger stage; rollback means 0")
H = [{"id": "r1", "good": True}, {"id": "r2", "good": True}, {"id": "r3", "good": False}, {"id": "r4", "good": False}, {"id": "r5", "good": True}]
check("rollback_target skips releases that were not good", lambda: R.rollback_target(H, "r4") == "r2" and R.rollback_target(H, "r2") == "r1", "the latest good one BEFORE the current one")
check("rollback_target says so when there is no way back", lambda: R.rollback_target(H, "r1") is None and R.rollback_target([], "x") is None, "None, not an error")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
