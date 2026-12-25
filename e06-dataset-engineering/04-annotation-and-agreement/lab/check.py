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


N = load("annot")
check("agreement_rate", lambda: N.agreement_rate([1, 1, 0, 0], [1, 0, 0, 0]) == 0.75 and N.agreement_rate([], []) == 0.0, "3 of 4")
check("cohen_kappa: the walkthrough example", lambda: abs(N.cohen_kappa([1, 1, 0, 0], [1, 0, 0, 0]) - 0.5) < 1e-9, "(0.75 - 0.5) / 0.5")
check("kappa is 1 for identical labels and below 0 for opposite ones", lambda: N.cohen_kappa(["x", "y", "x", "y"], ["x", "y", "x", "y"]) == 1.0 and N.cohen_kappa([1, 0, 1, 0], [0, 1, 0, 1]) < 0, "perfect and worse than chance")
check("kappa handles a single label", lambda: N.cohen_kappa(["a", "a"], ["a", "a"]) == 1.0 and N.cohen_kappa(["a", "a"], ["b", "b"]) == 0.0 and N.cohen_kappa([], []) == 0.0, "chance agreement of 1 is special")
check("disagreements lists indices", lambda: N.disagreements([1, 1, 0], [1, 0, 0]) == [1], "positions that differ")
check("majority_label and ties", lambda: N.majority_label(["a", "b", "a"]) == "a" and N.majority_label(["a", "b"]) is None and N.majority_label([]) is None, "None on a tie for first")
check("resolve returns final labels and the review list", lambda: N.resolve([["a", "b", "a"], ["a", "c", "b"], ["a", "b", "a"]]) == (["a", "b", "a"], []) and N.resolve([["a", "b"], ["b", "a"]]) == ([None, None], [0, 1]), "majority per item; ties to review")
check("kappa_band", lambda: [N.kappa_band(k) for k in (-0.1, 0.0, 0.19, 0.2, 0.5, 0.6, 0.79, 0.8, 1.0)] == ["poor", "slight", "slight", "fair", "moderate", "substantial", "substantial", "almost perfect", "almost perfect"], "boundaries belong to the higher band")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
