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


E = load("ft_eval")
check("pass_rate", lambda: E.pass_rate([True, False, True, True]) == 0.75 and E.pass_rate([]) == 0.0, "share of True")
check("improvement, forgetting and overfit gap", lambda: abs(E.improvement(0.7, 0.85) - 0.15) < 1e-9 and abs(E.forgetting(0.9, 0.86) - 0.04) < 1e-9 and abs(E.overfit_gap(0.99, 0.85) - 0.14) < 1e-9, "simple differences")
check("adopt: gain without forgetting", lambda: E.verdict(0.70, 0.85, 0.90, 0.89) == "adopt", "gain 0.15, forgetting 0.01")
check("investigate: gain but forgetting too high", lambda: E.verdict(0.70, 0.85, 0.90, 0.86) == "investigate", "forgetting 0.04 > 0.02")
check("reject: gain below the minimum", lambda: E.verdict(0.70, 0.73, 0.90, 0.90) == "reject", "gain 0.03 < 0.05")
check("limits are inclusive", lambda: E.verdict(0.70, 0.75, 0.90, 0.88) == "adopt", "gain exactly 0.05 and forgetting exactly 0.02")
check("a custom margin changes the verdict", lambda: E.verdict(0.70, 0.73, 0.90, 0.90, min_gain=0.02) == "adopt", "min_gain is a parameter")
check("breakeven_requests", lambda: E.breakeven_requests(400, 0.002) == 200_000 and E.breakeven_requests(10, 3) == 4 and E.breakeven_requests(10, 0) is None and E.breakeven_requests(10, -1) is None, "ceil(cost / saving); None without a saving")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
