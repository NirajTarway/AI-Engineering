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


R = load("retrieval")
words = " ".join(f"w{i}" for i in range(10))
check("chunk_text windows with overlap", lambda: R.chunk_text(words, 4, 1) == ["w0 w1 w2 w3", "w3 w4 w5 w6", "w6 w7 w8 w9"], "step = size - overlap; stop at the end")
check("chunk_text of short text is one chunk", lambda: R.chunk_text("a b", 5, 1) == ["a b"] and R.chunk_text("", 5, 1) == [], "no empty chunks")
def _bad():
    try:
        R.chunk_text("a b c", 2, 2)
    except ValueError:
        return True
    return False
check("chunk_text rejects overlap >= size", _bad, "ValueError")
DOCS = ["refund policy for damaged items", "shipping times for international orders", "how to reset your password"]
check("keyword_scores: share of query words found", lambda: R.keyword_scores("refund damaged item", DOCS) == [2 / 3, 0.0, 0.0], "2 of 3 distinct query words")
check("vector_scores ranks the related chunk first", lambda: (lambda s: s[0] > s[1] and s[0] > s[2])(R.vector_scores("refund damaged items", DOCS)), "cosine of toy embeddings")
check("hybrid at the extremes equals each method", lambda: R.hybrid_scores("refund damaged item", DOCS, 1.0) == R.vector_scores("refund damaged item", DOCS) and R.hybrid_scores("refund damaged item", DOCS, 0.0) == R.keyword_scores("refund damaged item", DOCS), "alpha 1 is vector, 0 is keyword")
check("hybrid blends", lambda: abs(R.hybrid_scores("refund damaged item", DOCS, 0.5)[0] - (R.vector_scores("refund damaged item", DOCS)[0] + 2 / 3) / 2) < 1e-9, "average at alpha 0.5")
check("top_k orders by score, ties to lower index", lambda: R.top_k([0.1, 0.9, 0.9, 0.5], 3) == [1, 2, 3] and R.top_k([1, 2], 5) == [1, 0], "stable ordering")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
