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


G = load("gate")
def mk(**rates):
    out = []
    for s, (ok, n) in rates.items():
        out += [{"slice": s, "ok": i < ok} for i in range(n)]
    return out
base = mk(refunds=(19, 20), shipping=(17, 20))
check("overall is the pass rate", lambda: abs(G.overall(base) - 0.9) < 1e-9 and G.overall([]) == 0.0, "36/40 = 0.9")
check("slice_scores groups by slice", lambda: G.slice_scores(base) == {"refunds": 0.95, "shipping": 0.85}, "per-slice pass rate")
check("thin_slices flags small slices", lambda: G.thin_slices(mk(a=(1, 3), b=(5, 10)), 5) == ["a"], "fewer than the minimum")
same = mk(refunds=(19, 20), shipping=(17, 20))
check("an unchanged candidate passes", lambda: G.regression_gate(base, same) == (True, []), "no drops")
bad = mk(refunds=(17, 20), shipping=(20, 20))
ok, why = safe(lambda: G.regression_gate(base, bad), (True, []))
check("a slice drop blocks the release even if overall rises", lambda: ok is False and G.overall(bad) > G.overall(base) and any("refunds" in w for w in why), "slice refunds fell 0.1, above the 0.05 limit")
check("a drop equal to the limit passes; above it fails", lambda: G.regression_gate(mk(a=(20, 20)), mk(a=(19, 20)), max_drop=1.0)[0] is True and G.regression_gate(mk(a=(20, 20)), mk(a=(18, 20)), max_drop=1.0)[0] is False, "limits are inclusive: 0.05 passes, 0.10 fails")
ok2, why2 = safe(lambda: G.regression_gate(base, mk(refunds=(19, 20))), (True, []))
check("a missing slice is a reason", lambda: not ok2 and "slice shipping missing" in why2, "name each failing slice")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
