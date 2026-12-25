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


from fakellm import FakeModel, Response
E = load("evalrun")
class Scripted:
    """Answers cycle through a script, per prompt."""
    def __init__(self, script):
        self.script, self.n, self.temps = script, {}, set()
    def complete(self, prompt, temperature=0.0, **k):
        self.temps.add(temperature)
        i = self.n.get(prompt, 0)
        self.n[prompt] = i + 1
        s = self.script[prompt]
        return Response(s[i % len(s)], 1, 1, 1)
CASES = [{"prompt": "A", "expect": "yes"}, {"prompt": "B", "expect": "yes"}, {"prompt": "C", "expect": "yes"}]
M = Scripted({"A": ["Yes"], "B": ["yes", "no", "yes", "no"], "C": ["no"]})
R = safe(lambda: E.run_cases(M, CASES, temperature=0.7, n=4), [])
check("run_cases records one result per case with n runs", lambda: len(R) == 3 and all(len(r["passes"]) == 4 for r in R) and R[1]["answers"][0] == "yes", "answers and passes are lists of length n")
check("expect matching ignores case", lambda: R[0]["passes"] == [True] * 4, "'Yes' contains 'yes' when lower-cased")
check("pass_rate counts runs", lambda: abs(E.pass_rate(R) - 6 / 12) < 1e-9, "6 passing runs out of 12")
check("consistent_pass counts cases that pass every run", lambda: abs(E.consistent_pass(R) - 1 / 3) < 1e-9, "only case A always passes")
check("flaky_cases lists only mixed cases", lambda: E.flaky_cases(R) == ["B"], "C never passes; A always does")
check("empty input gives zeros", lambda: E.pass_rate([]) == 0.0 and E.consistent_pass([]) == 0.0, "avoid dividing by zero")
check("works with FakeModel and passes the temperature through", lambda: E.pass_rate(E.run_cases(FakeModel([("capital of france", "Paris")]), [{"prompt": "capital of France?", "expect": "paris"}])) == 1.0 and M.temps == {0.7}, "call model.complete(prompt, temperature=...)")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
