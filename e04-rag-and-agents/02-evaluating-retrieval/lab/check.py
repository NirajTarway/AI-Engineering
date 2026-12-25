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


E = load("retrieval_eval")
R = ["c7", "c2", "c9", "c1"]
check("recall@k", lambda: E.recall_at_k(R, {"c2", "c1"}, 2) == 0.5 and E.recall_at_k(R, {"c2", "c1"}, 4) == 1.0, "relevant in the top k over all relevant")
check("recall of nothing relevant is 0.0", lambda: E.recall_at_k(R, set(), 3) == 0.0, "avoid dividing by zero")
check("precision@k", lambda: E.precision_at_k(R, {"c2", "c1"}, 2) == 0.5 and E.precision_at_k(R, {"c2"}, 4) == 0.25, "relevant in the top k over k")
check("precision handles short rankings and k=0", lambda: E.precision_at_k(["a"], {"a"}, 5) == 1.0 and E.precision_at_k(R, {"c2"}, 0) == 0.0, "divide by what was returned")
check("reciprocal_rank", lambda: E.reciprocal_rank(R, {"c2"}) == 0.5 and E.reciprocal_rank(R, {"c7"}) == 1.0 and E.reciprocal_rank(R, {"zz"}) == 0.0, "1/rank of the first relevant")
TABLE = {"q1": ["a", "b", "c"], "q2": ["x", "y", "z"], "q3": ["m", "n", "o"]}
retrieve = lambda q, k: TABLE[q][:k]
CASES = [{"query": "q1", "relevant": {"b"}}, {"query": "q2", "relevant": {"x"}}, {"query": "q3", "relevant": {"zzz"}}]
check("evaluate_retriever averages the metrics", lambda: (lambda m: abs(m["recall"] - 2 / 3) < 1e-9 and abs(m["mrr"] - 0.5) < 1e-9 and abs(m["precision"] - (1 / 3 + 1 / 3 + 0) / 3) < 1e-9)(E.evaluate_retriever(retrieve, CASES, 3)), "recall 2/3, MRR (0.5+1+0)/3, precision (1/3+1/3+0)/3")
check("failures lists the zero-recall queries", lambda: E.failures(retrieve, CASES, 3) == ["q3"] and E.evaluate_retriever(retrieve, [], 3)["mrr"] == 0.0, "sorted queries with recall 0")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
