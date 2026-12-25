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
S = load("patterns")
fp = lambda: S.few_shot_prompt("Tag the mood.", [("I won!", "happy"), ("I lost.", "sad")], "Great day")
check("few_shot starts with the instruction and ends with the open query", lambda: fp().startswith("Tag the mood.\n\n") and fp().endswith("Input: Great day\nOutput:"), "the model completes the last Output:")
check("few_shot includes every example in order", lambda: "Input: I won!\nOutput: happy\n\nInput: I lost.\nOutput: sad\n\nInput: Great day" in fp(), "blank line between blocks")
check("system_user builds role messages", lambda: S.system_user("be brief", "hi") == [{"role": "system", "content": "be brief"}, {"role": "user", "content": "hi"}], "dicts with role and content")
def _chain():
    m = FakeModel([("extract", "Lisbon"), ("advice", "Try pastries.")])
    out = S.run_chain(m, ["Extract the city from: {input}", "Give advice for {input}"], "I fly to Lisbon")
    return out == ["Lisbon", "Try pastries."]
check("run_chain returns every reply", _chain, "one reply per step")
def _feeds():
    m = FakeModel([("extract", "Lisbon"), ("advice", "ok")])
    S.run_chain(m, ["Extract the city from: {input}", "Advice for {input}"], "I fly to Lisbon")
    return m.calls[1] == "Advice for Lisbon"
check("run_chain feeds the previous reply into the next step", _feeds, "{input} becomes the previous reply")
class Seq:
    def __init__(self, xs): self.xs, self.i, self.temps = xs, 0, set()
    def complete(self, p, temperature=0.0, **k):
        self.temps.add(temperature)
        t = self.xs[self.i % len(self.xs)]; self.i += 1
        return Response(t, 1, 1, 1)
check("self_consistency takes the majority after normalising", lambda: S.self_consistency(Seq(["Lisbon", "lisbon ", "Porto", "LISBON", "Porto"]), "q", 5) == "lisbon", "3 of 5 say lisbon")
check("self_consistency breaks ties by first seen", lambda: S.self_consistency(Seq(["b", "a", "a", "b"]), "q", 4) == "b", "first seen wins a tie")
def _calls():
    m = FakeModel(default="x")
    S.self_consistency(m, "q", 7)
    s = Seq(["x"]); S.self_consistency(s, "q", 2); d = Seq(["x"]); S.self_consistency(d, "q", 2, temperature=0.3)
    return len(m.calls) == 7 and s.temps == {0.7} and d.temps == {0.3}
check("self_consistency makes exactly n calls at the given temperature", _calls, "n calls, n times the cost; pass temperature= to every call")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
