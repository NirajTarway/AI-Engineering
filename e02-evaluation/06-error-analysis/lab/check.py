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


E = load("erroranalysis")
R = lambda *names: [{"id": i, "failure": n} for i, n in enumerate(names)]
HUMAN = [True] * 20 + [False] * 80
JUDGE = [True] * 16 + [False] * 4 + [False] * 72 + [True] * 8   # the walkthrough's judge
LAZY = [False] * 100
near = lambda a, b: abs(a - b) < 1e-9
check("taxonomy counts failures, most frequent first, ties by name", lambda: E.taxonomy(R("tone", None, "policy", "policy", "format", None)) == [("policy", 2), ("format", 1), ("tone", 1)] and E.taxonomy(R(None)) == [], "passes (None) are not a failure type")
check("saturated: True when the last window brings nothing new", lambda: E.saturated(R("a", "b", None, "a", "b"), window=3) is True, "compare the last reviews with everything before them")
check("saturated: False for a new type, or too few reviews", lambda: E.saturated(R("a", "a", "a", "new"), window=2) is False and E.saturated(R("a", "a"), window=2) is False, "with `window` reviews or fewer there is no 'before'")
check("confusion counts the walkthrough", lambda: E.confusion(JUDGE, HUMAN) == {"tp": 16, "fn": 4, "tn": 72, "fp": 8}, "True means failure")
check("TPR 0.80 and TNR 0.90; None when undefined", lambda: near(E.tpr_tnr(JUDGE, HUMAN)[0], 0.8) and near(E.tpr_tnr(JUDGE, HUMAN)[1], 0.9) and E.tpr_tnr([False], [False])[0] is None, "divide by the human count of failures, then of passes")
check("a judge that always passes has TPR 0 (although it agrees 80% of the time)", lambda: E.tpr_tnr(LAZY, HUMAN) == (0.0, 1.0), "agreement hides this")
check("corrected_rate: 24% flagged means about 20% failing", lambda: near(E.corrected_rate(0.24, 0.8, 0.9), 0.2) and E.corrected_rate(0.0, 0.8, 0.9) == 0.0 and E.corrected_rate(0.3, 0.5, 0.5) is None, "limit to 0..1; None if tpr + tnr <= 1")
check("trust_judge gives its reasons in order", lambda: E.trust_judge(JUDGE, HUMAN) == (True, []) and E.trust_judge(LAZY, HUMAN) == (False, ["misses failures"]) and E.trust_judge([True, True], [True, False]) == (False, ["too few labelled failures", "false alarms"]), "too few labelled failures, misses failures, false alarms")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
