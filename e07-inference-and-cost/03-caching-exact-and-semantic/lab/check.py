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
K = load("cache")
check("make_key normalises the prompt and keeps model and temperature", lambda: K.make_key("m", 0.0, "  What IS  it? ") == ("m", 0.0, "what is it?") and K.make_key("m", 0.0, "a") != K.make_key("n", 0.0, "a") != K.make_key("m", 0.7, "a"), "include everything that changes the answer")
t = [0]
def mk():
    t[0] = 0
    return K.ExactCache(100, lambda: t[0])
def _ttl():
    c = mk(); c.set("k", "A")
    t[0] = 99; a = c.get("k")
    t[0] = 100; b = c.get("k")
    return a == "A" and b is None
check("a value is served until the ttl, then expires", _ttl, "valid at 99, expired at 100")
def _rate():
    c = mk()
    c.get("k"); c.set("k", "A"); c.get("k"); c.get("k"); c.get("other")
    return (c.hits, c.misses) == (2, 2) and c.hit_rate() == 0.5 and mk().hit_rate() == 0.0
check("hit rate counts hits and misses", _rate, "2 hits, 2 misses -> 0.5; no lookups -> 0.0")
def _wrap():
    c = mk(); m = FakeModel(default="answer")
    r1 = K.cached_call(c, "k", lambda: m.complete("p").text)
    r2 = K.cached_call(c, "k", lambda: m.complete("p").text)
    return r1 == ("answer", False) and r2 == ("answer", True) and len(m.calls) == 1
check("cached_call calls the model once for repeats", _wrap, "second call is a hit")
S = safe(lambda: K.SemanticCache(0.9), None)
def _sem():
    s = K.SemanticCache(0.9)
    s.add("what is the refund policy", "30 days")
    s.add("how do I reset my password", "use the link")
    return s.lookup("refund policy what is the") == "30 days" and s.lookup("how do I reset my password?") == "use the link"
check("semantic lookup finds the similar prompt", _sem, "same words in another order are close")
def _miss():
    s = K.SemanticCache(0.9)
    s.add("what is the refund policy", "30 days")
    return s.lookup("shipping times abroad") is None and K.SemanticCache(0.9).lookup("anything") is None
check("semantic lookup misses unrelated prompts and empty caches", _miss, "below the threshold gives None")
def _thr():
    s1, s2 = K.SemanticCache(0.99), K.SemanticCache(0.2)
    for s in (s1, s2):
        s.add("what is the refund policy for damaged items", "A")
    q = "refund policy for items"
    return s1.lookup(q) is None and s2.lookup(q) == "A"
check("the threshold decides", _thr, "a high threshold is strict, a low one lenient")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
