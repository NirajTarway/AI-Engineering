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


A = load("audit")
row = lambda t, l="ok": {"text": t, "label": l}
check("empty_rows finds blank and whitespace texts", lambda: A.empty_rows([row("hi"), row(""), row("  \t"), row("x")]) == [1, 2], "indices of empty texts")
check("duplicates counts extra copies, ignoring case and spacing", lambda: A.duplicates([row("Hello  world"), row("hello world"), row("HELLO WORLD"), row("other")]) == 2, "3 copies = 2 extra")
check("duplicates ignores empty rows", lambda: A.duplicates([row(""), row(" "), row("a")]) == 0, "blanks are reported separately")
check("label_balance shares sum to 1", lambda: A.label_balance([row("a", "x"), row("b", "x"), row("c", "y"), row("d", "x")]) == {"x": 0.75, "y": 0.25} and A.label_balance([]) == {}, "share per label")
long = [row("a" * 40) for _ in range(11)] + [row("b" * 2000)]
check("length_outliers flags the huge row only", lambda: A.length_outliers(long) == [11] and A.length_outliers([row("abc")] * 5) == [], "more than z std devs from the mean")
clean = [row(f"text number {i}", "a" if i % 2 else "b") for i in range(10)]
check("audit of a clean dataset has no issues", lambda: A.audit(clean)["issues"] == [] and A.audit(clean)["n"] == 10, "nothing to report")
bad = [row(f"unique text {i}") for i in range(9)] + [row("rare", "bad")]
bad += [row(""), row("dup"), row("dup")]
R = safe(lambda: A.audit(bad), {})
check("audit counts the problems", lambda: R["n"] == 13 and R["empty"] == 1 and R["duplicates"] == 1, "one blank, one extra copy")
check("audit lists issues in order; a 0.1 label is not rare", lambda: R["issues"][:2] == ["empty rows", "duplicates"] and "imbalanced labels" in R["issues"] and A.audit([row(str(i), "a") for i in range(9)] + [row("z", "b")])["issues"] == [], "only shares below 0.1 are flagged")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
