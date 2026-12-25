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


L = load("loop")
FAILS = [{"id": 1, "tag": "format", "impact": 2}, {"id": 2, "tag": "format", "impact": 2}, {"id": 3, "tag": "format", "impact": 2}, {"id": 4, "tag": "refund", "impact": 5}, {"id": 5, "tag": "refund", "impact": 5}, {"id": 6, "tag": "tone", "impact": 1}]
check("triage groups by tag", lambda: L.triage(FAILS) == {"format": {"count": 3, "impact": 6}, "refund": {"count": 2, "impact": 10}, "tone": {"count": 1, "impact": 1}}, "count and total impact")
check("prioritise ranks by total impact, ties by name", lambda: L.prioritise(FAILS) == ["refund", "format", "tone"] and L.prioritise([{"id": 1, "tag": "b", "impact": 1}, {"id": 2, "tag": "a", "impact": 1}]) == ["a", "b"], "impact, then name")
TH = {"correct": ("min", 0.85), "p95_ms": ("max", 3000)}
check("gate passes when every metric is fine", lambda: L.release_gate({"correct": 0.86, "p95_ms": 2900}, TH) == (True, []), "no reasons")
check("gate fails and names the metric", lambda: L.release_gate({"correct": 0.86, "p95_ms": 3400}, TH) == (False, ["p95_ms: failed"]), "max metric above its limit")
check("a waiver lets the release go and is recorded", lambda: L.release_gate({"correct": 0.86, "p95_ms": 3400}, TH, waivers=("p95_ms",)) == (True, ["waived: p95_ms"]), "waived: name")
check("a missing metric fails unless waived", lambda: L.release_gate({"correct": 0.9}, TH) == (False, ["p95_ms: not measured"]), "not measured is not passed")
check("changelog_entry", lambda: L.changelog_entry("v1.2", ["new prompt", "k=4"], {"correct": 0.86, "cost": 0.01}) == "## v1.2\n- new prompt\n- k=4\nmetrics: correct=0.86, cost=0.01", "sorted metric names")
check("drift_alert", lambda: L.drift_alert([0.90, 0.90, 0.89, 0.82, 0.83, 0.82]) is True and L.drift_alert([0.90, 0.90, 0.89, 0.88, 0.89, 0.88]) is False and L.drift_alert([0.9, 0.5]) is False and L.drift_alert([0.9, 0.9, 0.9, 0.85, 0.85, 0.85]) is False, "needs 2*window points; the drop must exceed 0.05")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
