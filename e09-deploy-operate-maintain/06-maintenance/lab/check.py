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


from datetime import date
M = load("maintenance")
T = date(2026, 12, 26)
MODELS = {"small-1": date(2027, 1, 31), "embed-1": date(2026, 12, 1), "large-3": date(2027, 9, 1), "own": None}
check("retirement_plan sorts by urgency and leaves the rest out", lambda: M.retirement_plan(MODELS, T) == [("embed-1", -25, "overdue"), ("small-1", 36, "start now")] and M.retirement_plan({"a": T}, T) == [("a", 0, "overdue")] and M.retirement_plan({"a": date(2027, 2, 24)}, T) == [("a", 60, "start now")] and M.retirement_plan({"a": date(2027, 2, 25)}, T) == [], "end - today; None never retires; 60 days left is still inside")
OLD = {"c1": True, "c2": True, "c3": True, "c4": False, "c5": False}
NEW = {"c1": True, "c2": False, "c3": True, "c4": True, "c5": False}
check("compare_runs finds broken cases behind equal averages", lambda: M.compare_runs(OLD, NEW) == {"fixed": ["c4"], "broken": ["c2"], "verdict": "review"} and M.compare_runs(OLD, OLD) == {"fixed": [], "broken": [], "verdict": "go"}, "both score 3 of 5")
check("compare_runs holds for must-pass, for more broken than fixed and for missing cases", lambda: M.compare_runs(OLD, NEW, must_pass=["c2"])["verdict"] == "hold" and M.compare_runs(OLD, {**OLD, "c1": False})["verdict"] == "hold" and M.compare_runs(OLD, {"c1": True})["broken"] == ["c2", "c3"] and M.compare_runs(OLD, OLD, must_pass=["c5"])["verdict"] == "hold", "a must-pass case that never passed blocks as well")
IDX = lambda: {"policy": M.fingerprint("30 days"), "hours": M.fingerprint("9 to 5"), "old-offer": M.fingerprint("20 percent off")}
check("sync_plan adds, updates and deletes", lambda: M.sync_plan({"policy": "14 days", "hours": "9 to 5", "warranty": "2 years"}, IDX()) == {"add": ["warranty"], "update": ["policy"], "delete": ["old-offer"]} and M.sync_plan({"b": "x", "a": "y"}, {}) == {"add": ["a", "b"], "update": [], "delete": []}, "compare fingerprints; documents that left the source must leave the index")
def _empty():
    try:
        M.sync_plan({}, IDX())
    except ValueError:
        return M.sync_plan({}, {}) == {"add": [], "update": [], "delete": []}
    return False
check("sync_plan refuses to delete everything when the source is empty", _empty, "a broken loader looks exactly like an empty source")
LIVE = ["refund"] * 70 + ["delivery"] * 20 + ["hours"] * 6 + ["legal"] * 4
check("coverage_gaps", lambda: M.coverage_gaps(["refund"] * 10 + ["delivery"], LIVE) == ["delivery", "hours"] and M.coverage_gaps(["refund"] * 3, ["refund"] * 9) == [] and M.coverage_gaps([], []) == [], "legal has only 4% of the questions")
TASKS = {"rotate keys": (90, date(2026, 9, 1)), "restore a backup": (180, None), "read 30 answers": (7, date(2026, 12, 24)), "update libraries": (30, date(2026, 11, 26))}
check("overdue: never done first, then the longest overdue", lambda: M.overdue(TASKS, T) == ["restore a backup", "rotate keys", "update libraries"], "rotate keys is 26 days late; update libraries is due today")
check("overdue: nothing due, and ties by name", lambda: M.overdue({"x": (7, T)}, T) == [] and M.overdue({}, T) == [] and M.overdue({"b": (7, None), "a": (7, None)}, T) == ["a", "b"], "an empty calendar is empty, not an error")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
