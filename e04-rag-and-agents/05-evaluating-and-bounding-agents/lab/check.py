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


E = load("agent_eval")
st = lambda tool, arg, obs: {"tool": tool, "arg": arg, "observation": obs}
RA = {"status": "done", "answer": "42", "trace": [st("calc", "6*7", "42")]}
RB = {"status": "done", "answer": "The answer is 42", "trace": [st("x", "1", "error: unknown tool x"), st("calc", "6*7", "42"), st("calc", "6*7", "42")]}
RC = {"status": "step_limit", "answer": None, "trace": [st("calc", "1+1", "2")] * 5}
check("success needs done and the expected text", lambda: E.success(RA, "42") and E.success(RB, "42") and not E.success(RC, "42") and not E.success({"status": "done", "answer": "41", "trace": []}, "42"), "status and answer")
check("tool_error_rate", lambda: abs(E.tool_error_rate(RB) - 1 / 3) < 1e-9 and E.tool_error_rate(RA) == 0.0 and E.tool_error_rate({"status": "done", "answer": "", "trace": []}) == 0.0, "share of error observations")
check("has_loop counts repeats in a row", lambda: E.has_loop(RC) and not E.has_loop(RA) and not E.has_loop(RB), "RB repeats only twice in a row")
check("has_loop respects the repeat setting", lambda: E.has_loop(RB, repeat=2) and not E.has_loop(RC, repeat=6), "repeat is configurable")
check("a repeat that is not consecutive is not a loop", lambda: not E.has_loop({"status": "done", "answer": "", "trace": [st("a", "1", "o"), st("b", "1", "o"), st("a", "1", "o"), st("b", "1", "o"), st("a", "1", "o")]}), "a, b, a, b, a never repeats in a row")
check("over_budget", lambda: E.over_budget(RC, 4) and not E.over_budget(RC, 5), "more than max_steps")
S = safe(lambda: E.summarize([RA, RB, RC], "42"), {})
check("summarize: success and steps", lambda: abs(S["success_rate"] - 2 / 3) < 1e-9 and abs(S["mean_steps"] - 3.0) < 1e-9, "2 of 3 succeed; (1+3+5)/3 steps")
check("summarize: loops, errors and empty input", lambda: abs(S["loop_rate"] - 1 / 3) < 1e-9 and abs(S["mean_tool_error_rate"] - 1 / 9) < 1e-9 and E.summarize([], "x")["success_rate"] == 0.0, "loop 1/3; errors (0+1/3+0)/3")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
