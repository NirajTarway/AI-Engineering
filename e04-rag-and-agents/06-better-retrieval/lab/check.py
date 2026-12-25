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


from fakellm import FakeModel
K = load("rerank")
CHUNKS = [
    {"id": "c1", "text": "Refunds are available within 30 days.", "meta": {"lang": "en", "plan": "pro"}},
    {"id": "c2", "text": "Shipping takes 3 days.", "meta": {"lang": "en"}},
    {"id": "c3", "text": "Sale items cannot be refunded.", "meta": {"lang": "en", "plan": "basic"}},
    {"id": "c4", "text": "Los articulos rebajados no se devuelven.", "meta": {"lang": "es"}},
]
SEEN = []
def scorer(query, text):
    SEEN.append(text)
    return sum(w in text.lower() for w in ("sale", "refund"))   # c3 = 2, c1 = 1, others 0
KEYWORD, VECTOR = (lambda q: ["c1", "c2", "c3"]), (lambda q: ["c3", "c1", "c4"])
def _no_history():
    m = FakeModel(default="something else")
    return K.rewrite_query(m, [], "What are your hours?") == "What are your hours?" and m.calls == []
check("rewrite_query skips the model when there is no history", _no_history, "nothing to resolve, nothing to pay")
def _history():
    m = FakeModel(default="  What is the refund policy for sale items?  ")
    out = K.rewrite_query(m, ["User: What is the refund policy?", "Bot: 30 days."], "and for sale items?")
    return out == "What is the refund policy for sale items?" and all(s in m.calls[0] for s in ("What is the refund policy?", "30 days.", "and for sale items?"))
check("rewrite_query sends the history and strips the reply", _history, "every history line and the question must be in the prompt")
check("rewrite_query falls back to the original on an empty reply", lambda: K.rewrite_query(FakeModel(default="  "), ["User: hi"], "and then?") == "and then?", "an empty query would match nothing")
check("filter_meta needs every value to match", lambda: [c["id"] for c in K.filter_meta(CHUNKS, lang="en", plan="basic")] == ["c3"] and len(K.filter_meta(CHUNKS)) == 4 and K.filter_meta(CHUNKS, plan=None) == [], "a missing field is not a match")
check("rrf reproduces the walkthrough", lambda: K.rrf([["c1", "c2", "c3"], ["c3", "c1", "c4"]]) == ["c1", "c3", "c2", "c4"], "sum of 1 / (60 + rank), ranks start at 1")
check("rrf breaks ties by id and handles no lists", lambda: K.rrf([["b"], ["a"]]) == ["a", "b"] and K.rrf([]) == [], "equal points: alphabetical")
check("rerank puts the best pair first", lambda: K.rerank(scorer, "q", CHUNKS, 2) == ["c3", "c1"], "highest score first, then cut")
def _two():
    SEEN.clear()
    out = K.two_stage("refund sale items", [KEYWORD, VECTOR], CHUNKS, scorer, candidates=2, top=1)
    return out == ["c3"] and len(SEEN) == 2
check("two_stage re-ranks ONLY the candidates, and c3 now beats c1", _two, "fuse, cut to `candidates`, then score")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
