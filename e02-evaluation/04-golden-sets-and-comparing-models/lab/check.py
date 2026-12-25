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
G = load("golden")
cases = [{"prompt": "Q1", "expect": "x", "tag": "t1"}, {"prompt": " q1 ", "expect": "x", "tag": "t1"}, {"prompt": "Q2", "expect": "x", "tag": "t1"}, {"prompt": "Q3", "expect": "x", "tag": "t2"}]
check("dedupe ignores case and spacing, keeps the first", lambda: [c["prompt"] for c in G.dedupe_cases(cases)] == ["Q1", "Q2", "Q3"], "normalise the prompt to compare")
big = [{"prompt": f"p{i}", "expect": "x", "tag": "a" if i < 8 else "b"} for i in range(10)]
S = safe(lambda: G.stratified_sample(big, 3, seed=1), [])
check("stratified_sample caps each tag", lambda: [c["tag"] for c in S].count("a") == 3 and [c["tag"] for c in S].count("b") == 2, "at most 3 per tag; tag b has only 2")
check("stratified_sample is deterministic and seed-dependent", lambda: S == G.stratified_sample(big, 3, seed=1) and S != G.stratified_sample(big, 3, seed=2), "sort by md5 of seed|prompt")
A = FakeModel([("q", "x")])
B = FakeModel([("q1", "x")])
check("paired_results lines up both models", lambda: G.paired_results(A, B, [{"prompt": "q1", "expect": "x"}, {"prompt": "q2", "expect": "x"}]) == [(True, True), (True, False)], "(a_ok, b_ok)")
check("sign test: 9 vs 1 is significant", lambda: abs(G.sign_test_p(9, 1) - 2 * 11 / 1024) < 1e-9, "2 * (C(10,0)+C(10,1)) / 2**10")
check("sign test: even split and no data give 1.0", lambda: G.sign_test_p(5, 5) == 1.0 and G.sign_test_p(0, 0) == 1.0, "cap at 1")
many = [{"prompt": f"q{i}", "expect": "x"} for i in range(12)]
never = FakeModel(default="no")
check("compare_models picks a clear winner", lambda: (lambda r: r["a_only"] == 12 and r["b_only"] == 0 and r["verdict"] == "a")(G.compare_models(FakeModel(default="x"), never, many)), "12-0 is significant")
check("compare_models says no difference on a tie", lambda: G.compare_models(FakeModel(default="x"), FakeModel(default="x"), many)["verdict"] == "no difference", "no decisive cases")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
