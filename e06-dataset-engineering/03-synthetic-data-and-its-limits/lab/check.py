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


S = load("synth")
def _ke():
    try:
        S.fill_template("Where is my {item}?", {})
    except KeyError:
        return True
    return False
check("fill_template fills slots and rejects missing ones", lambda: S.fill_template("Where is my {item}?", {"item": "parcel"}) == "Where is my parcel?" and _ke(), "KeyError for a missing name")
T = ["Where is my {item}?", "Cancel my {item} order"]
SL = {"item": ["parcel", "invoice", "refund"]}
G = safe(lambda: S.generate(T, SL), [])
check("generate makes every combination, sorted", lambda: len(G) == 6 and G == sorted(G) and "Cancel my invoice order" in G, "2 templates x 3 values")
check("generate handles two slots and removes duplicates", lambda: len(S.generate(["{a} {b}"], {"a": ["x", "y"], "b": ["1", "2", "3"]})) == 6 and len(S.generate(["Hi {a}", "Hi {a}"], {"a": ["x"]})) == 1, "product of the slot lists; unique texts")
check("generate applies the limit last", lambda: S.generate(T, SL, limit=2) == G[:2], "first 2 of the sorted list")
check("distinct_ratio", lambda: S.distinct_ratio(["a", "A.", "b", "c"]) == 0.75 and S.distinct_ratio([]) == 0.0 and S.distinct_ratio(G) == 1.0, "normalise before counting")
check("contaminated finds synthetic copies of real eval texts", lambda: S.contaminated(["Where is my parcel?", "Other"], ["where is my parcel"]) == ["Where is my parcel?"], "compare normalised texts")
check("check_synthetic passes clean data", lambda: S.check_synthetic(G, ["Do you ship abroad?"]) == {"ok": True, "reasons": []}, "diverse and not contaminated")
check("check_synthetic gives each reason", lambda: S.check_synthetic(["a", "a", "b"], ["b"]) == {"ok": False, "reasons": ["low diversity", "contaminated"]}, "ratio 2/3 < 0.9 and 'b' is in the eval set")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
