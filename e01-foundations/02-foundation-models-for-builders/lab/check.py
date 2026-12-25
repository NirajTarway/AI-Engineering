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


W = load("window")
check("fits: small prompt fits", lambda: W.fits(["one two three"], 10, 5) is True, "3 tokens + 5 reserve <= 10")
check("fits: the output reserve counts", lambda: W.fits(["one two three"], 7, 5) is False, "3 + 5 = 8 > 7")
check("fits: sums all parts", lambda: W.fits(["a b", "c d", "e f"], 8, 3) is False, "6 + 3 = 9 > 8")
check("truncate keeps the start and respects the budget", lambda: W.truncate_to_budget("a b c d e f", 3) == "a b c", "cut from the end")
check("truncate leaves short text alone", lambda: W.truncate_to_budget("a b", 5) == "a b", "nothing to cut")
check("softmax sums to 1 and sharpens at low temperature", lambda: abs(sum(W.softmax_with_temperature([2, 1, 0], 1)) - 1) < 1e-9 and W.softmax_with_temperature([2, 1, 0], 0.5)[0] > W.softmax_with_temperature([2, 1, 0], 1)[0], "lower t gives the top item more probability")
def _bad():
    try:
        W.softmax_with_temperature([1, 2], 0)
    except ValueError:
        return True
    return False
check("temperature must be positive; pick returns the argmax", lambda: _bad() and W.pick([0.1, 3.0, 2.0]) == 1, "raise ValueError for t <= 0")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
