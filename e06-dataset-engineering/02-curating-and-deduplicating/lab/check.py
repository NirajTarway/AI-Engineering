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


C = load("curate")
rows = lambda *ts: [{"text": t} for t in ts]
check("normalize", lambda: C.normalize("  How do I RESET my password?  ") == "how do i reset my password", "lower-case, no punctuation, single spaces")
check("exact_dedupe keeps the first", lambda: [r["text"] for r in C.exact_dedupe(rows("Reset it!", "reset  it", "other"))] == ["Reset it!", "other"], "compare normalised text")
check("shingles are word triples", lambda: C.shingles("a b c d") == {("a", "b", "c"), ("b", "c", "d")} and C.shingles("a b") == {("a", "b")} and C.shingles("") == set(), "n=3; short texts give one shingle")
check("jaccard", lambda: C.jaccard({1, 2, 3}, {2, 3, 4}) == 0.5 and C.jaccard(set(), set()) == 0.0 and C.jaccard({1}, {1}) == 1.0, "|and| / |or|")
a, b, c, d = "how do I reset my password", "How do I reset my password?", "how can I reset my password today", "what are your opening hours"
check("the walkthrough example: 2/7 shared", lambda: abs(C.jaccard(C.shingles(a), C.shingles(c)) - 2 / 7) < 1e-9, "shingles of rows 1 and 3")
check("drop_near_duplicates keeps distinct rows and drops copies", lambda: [r["text"] for r in C.drop_near_duplicates(rows(a, b, c, d))] == [a, c, d], "row 2 is identical after normalising")
check("the threshold decides: a low one merges rows 1 and 3", lambda: [r["text"] for r in C.drop_near_duplicates(rows(a, c, d), threshold=0.25)] == [a, d], "2/7 = 0.29 >= 0.25")
check("quality_filter by length and banned words", lambda: [r["text"] for r in C.quality_filter(rows("ok", "this is fine", "this has SPAM inside", "word " * 300), min_words=3, max_words=200, banned=["spam"])] == ["this is fine"], "3 to 200 words, no banned strings")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
