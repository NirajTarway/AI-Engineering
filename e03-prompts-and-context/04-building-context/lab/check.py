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


C = load("context")
def mk(i, n, score, text=None):
    return {"id": i, "text": text or " ".join(["w"] * n), "score": score}
A, B, Cc, D = mk("A", 25, 0.9), mk("B", 20, 0.8), mk("C", 12, 0.7), mk("D", 10, 0.6)
check("dedupe drops repeated text, keeps the first", lambda: [c["id"] for c in C.dedupe_chunks([mk("A", 3, .9, "Hello  World"), mk("Z", 3, .5, "hello world"), B])] == ["A", "B"], "compare normalised text")
check("pack_context skips what does not fit and keeps trying", lambda: [c["id"] for c in C.pack_context([A, B, Cc, D], 40)] == ["A", "C"], "A=25, skip B, C=12 -> 37, skip D")
check("pack_context returns score order whatever the input order", lambda: [c["id"] for c in C.pack_context([D, Cc, B, A], 100)] == ["A", "B", "C", "D"], "sort by score descending")
check("pack_context with a zero budget is empty", lambda: C.pack_context([A, B], 0) == [], "nothing fits")
check("order_for_attention: best first, second best last", lambda: [c["id"] for c in C.order_for_attention([A, B, Cc, D])] == ["A", "C", "D", "B"], "[best] + rest + [second]")
check("order_for_attention leaves short lists alone", lambda: [c["id"] for c in C.order_for_attention([A, B])] == ["A", "B"] and C.order_for_attention([]) == [], "fewer than 3 chunks")
check("build_prompt labels chunks and ends with the question", lambda: (lambda p: p.splitlines()[0].startswith("[A] ") and p.splitlines()[-1] == "Question: why?" and "[B]" not in p)(C.build_prompt("why?", [A, A, B, Cc, D], 40)), "[id] text lines, then Question:")
check("used_fraction", lambda: abs(C.used_fraction([A, Cc], 100) - 0.37) < 1e-9 and C.used_fraction([], 100) == 0, "37 tokens of 100")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
