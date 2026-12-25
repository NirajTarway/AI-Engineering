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


from fakellm import Response
A = load("agent")
check("parse_action: action and final", lambda: A.parse_action("ACTION: calc | 6*7") == ("action", "calc", "6*7") and A.parse_action("FINAL: 42") == ("final", "42", None), "split on '|', strip spaces")
def _bad():
    try:
        A.parse_action("I think it is 42")
    except ValueError:
        return True
    return False
check("parse_action rejects free text", _bad, "ValueError")
def _mem():
    m = A.Memory(2); [m.add(x) for x in "abc"]
    z = A.Memory(0); z.add("a")
    return m.items() == ["b", "c"] and m.text() == "b\nc" and z.items() == []
check("Memory keeps only the last items", _mem, "bounded history; Memory(0) keeps nothing (careful: items[-0:] is the whole list)")
class Script:
    def __init__(self, replies): self.r, self.i, self.prompts = replies, 0, []
    def complete(self, prompt, **k):
        self.prompts.append(prompt); t = self.r[min(self.i, len(self.r) - 1)]; self.i += 1
        return Response(t, 1, 1, 1)
TOOLS = {"calc": lambda x: eval(x, {"__builtins__": {}}), "boom": lambda x: 1 / 0}
r = safe(lambda: A.run_agent(Script(["ACTION: calc | 6*7", "FINAL: 42"]), TOOLS, "6 times 7?"), {})
check("runs a tool, then finishes", lambda: r["status"] == "done" and r["answer"] == "42" and r["trace"] == [{"tool": "calc", "arg": "6*7", "observation": "42"}], "trace has tool, arg, observation")
s = Script(["ACTION: calc | 6*7", "FINAL: 42"]); safe(lambda: A.run_agent(s, TOOLS, "T"))
check("the next prompt includes the memory of the last step", lambda: "calc(6*7) -> 42" in s.prompts[1], "memory text goes into the next prompt")
r2 = safe(lambda: A.run_agent(Script(["ACTION: delete | everything", "FINAL: ok"]), TOOLS, "T"), {})
check("unknown tools are refused, not run", lambda: r2["trace"][0]["observation"] == "error: unknown tool delete" and r2["status"] == "done", "allowlist")
r3 = safe(lambda: A.run_agent(Script(["ACTION: boom | x", "FINAL: recovered"]), TOOLS, "T"), {})
check("a tool error becomes an observation", lambda: r3["trace"][0]["observation"].startswith("error:") and r3["answer"] == "recovered", "catch exceptions")
r4 = safe(lambda: A.run_agent(Script(["ACTION: calc | 1+1"]), TOOLS, "T", max_steps=3), {})
r5 = safe(lambda: A.run_agent(Script(["blah"]), TOOLS, "T", max_steps=2), {})
check("the step limit stops a runaway loop; bad format is recorded", lambda: r4["status"] == "step_limit" and len(r4["trace"]) == 3 and r4["answer"] is None and r5["trace"][0]["observation"] == "error: bad format", "stop after max_steps")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
