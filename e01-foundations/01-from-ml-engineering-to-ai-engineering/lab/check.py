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


C = load("compare")
check("accuracy counts the fraction correct", lambda: abs(C.accuracy([1, 1, 0], [1, 0, 0]) - 2 / 3) < 1e-9, "2 of 3 are equal")
check("accuracy of nothing is 0.0", lambda: C.accuracy([], []) == 0.0, "avoid dividing by zero")
check("baseline: positive word", lambda: C.rules_baseline("I LOVE it") == "positive", "lower-case the text first")
check("baseline: negative word", lambda: C.rules_baseline("my parcel is late") == "negative", "check NEGATIVE after POSITIVE")
check("baseline: positive wins over negative", lambda: C.rules_baseline("great but late") == "positive", "check POSITIVE first")
check("evaluate runs predict on every case", lambda: abs(C.evaluate(C.rules_baseline, C.CASES) - 0.8) < 1e-9, "the rules should get 8 of 10 right")
check("should_use_model respects the margin", lambda: C.should_use_model(0.6, 0.64) is False and C.should_use_model(0.6, 0.65) is True and C.should_use_model(0.6, 0.9, min_gain=0.5) is False, "gain >= min_gain, with rounding")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
