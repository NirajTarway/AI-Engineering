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


S = load("slo")
rq = lambda status="ok", ms=900, abstained=False, citations_ok=True: {"status": status, "ms": ms, "abstained": abstained, "citations_ok": citations_ok}
def raises(fn):
    try:
        fn()
    except ValueError:
        return True
    return False
check("is_good needs status, speed and a checked or honest answer", lambda: S.is_good(rq()) is True and S.is_good(rq(ms=3000)) and not S.is_good(rq(ms=3001)) and not S.is_good(rq("error")) and not S.is_good(rq(citations_ok=False)) and S.is_good(rq(abstained=True, citations_ok=False)), "three conditions; 3000 ms is still fine")
check("sli", lambda: S.sli([rq(), rq(), rq("error"), rq(citations_ok=False)]) == 0.5 and S.sli([]) is None and S.sli([rq(ms=900)], max_ms=500) == 0.0, "good / all; None without requests")
check("budget_left", lambda: S.budget_left(0.99, 650, 100_000) == 0.35 and S.budget_left(0.99, 1500, 100_000) == -0.5 and S.budget_left(0.99, 0, 0) == 1.0 and raises(lambda: S.budget_left(1.0, 1, 10)), "1 - 650 / 1000; an SLO of 1 is an error")
check("burn_rate", lambda: S.burn_rate(0.99, 20, 1000) == 2 and S.burn_rate(0.99, 200, 1000) == 20 and S.burn_rate(0.99, 0, 0) == 0.0 and raises(lambda: S.burn_rate(0, 1, 10)), "0.02 / 0.01")
check("alert pages only when a long and a short window agree", lambda: S.alert({"1h": 20, "5m": 20}) == "page" and S.alert({"1h": 20, "5m": 0}) is None and S.alert({"1h": 0.5, "5m": 40}) is None and S.alert({"6h": 6, "30m": 6}) == "page" and S.alert({"1h": 14.4, "5m": 14.4}) == "page", "a spike alone and an old problem alone do not page")
check("alert opens a ticket for slow burn", lambda: S.alert({"3d": 1.2, "6h": 2, "1h": 2, "5m": 2}) == "ticket" and S.alert({"3d": 1.2, "6h": 0.1}) is None and S.alert({}) is None, "3d and 6h, both at least 1")
check("days_left and release_policy", lambda: S.days_left(0.35, 2) == 5.25 and S.days_left(1.0, 1) == 30 and S.days_left(-0.1, 5) == 0.0 and S.days_left(0.5, 0) is None and [S.release_policy(x) for x in (0.9, 0.25, 0.1, 0, -1)] == ["normal", "normal", "careful", "freeze", "freeze"], "left * 30 / burn")
def _abst(n, k): return [rq(abstained=i < k) for i in range(n)]
check("abstention_alarm sees polite failure", lambda: S.abstention_alarm(_abst(100, 60), 0.08) is True and S.abstention_alarm(_abst(100, 20), 0.08) is False and S.abstention_alarm(_abst(10, 10), 0.08) is False and S.sli(_abst(100, 60)) == 1.0, "every request counts as good, and yet 60% got no answer")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
