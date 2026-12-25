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


C = load("cost")
close = lambda a, b: abs(a - b) < 1e-9
check("request_cost: the walkthrough", lambda: close(C.request_cost(1000, 500, 3, 15), 0.0105), "(3000 + 7500) / 1e6")
check("output tokens can cost more", lambda: C.request_cost(0, 1_000_000, 3, 15) == 15 and C.request_cost(1_000_000, 0, 3, 15) == 3, "per million tokens")
check("monthly_cost with and without a cache", lambda: close(C.monthly_cost(100_000, 1000, 500, 3, 15), 1050.0) and close(C.monthly_cost(100_000, 1000, 500, 3, 15, hit_rate=0.3), 735.0), "requests * (1 - hit) * cost")
check("cost_per_success", lambda: close(C.cost_per_success(0.0105, 0.8), 0.013125) and C.cost_per_success(1, 0) is None and C.cost_per_success(1, -0.1) is None, "None when nothing succeeds")
check("route_cost", lambda: close(C.route_cost(0.6, 0.002, 0.0105), 0.0054) and C.route_cost(0, 1, 5) == 5 and C.route_cost(1, 1, 5) == 1, "weighted average")
check("savings", lambda: close(C.savings(0.0105, 0.0054), 0.4857142857) and C.savings(0, 5) == 0.0 and C.savings(10, 10) == 0.0, "(before - after) / before")
check("breakeven_hit_rate", lambda: close(C.breakeven_hit_rate(0.001, 0.0105), 0.001 / 0.0105) and C.breakeven_hit_rate(0.02, 0.0105) is None, "None when the cache can never pay")
check("breakeven edge cases", lambda: C.breakeven_hit_rate(0.0105, 0.0105) == 1.0 and C.breakeven_hit_rate(1, 0) is None, "exactly 1 is possible; a zero request cost is not")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
