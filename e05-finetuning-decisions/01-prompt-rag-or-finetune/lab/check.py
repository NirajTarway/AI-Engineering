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


D = load("decide")
def S(**kw):
    base = dict(baseline=0.6, target=0.9, knowledge_changes=False, examples=5000, needs_format_or_style=True, cost_pressure=False)
    base.update(kw)
    return base
check("a baseline that meets the target means prompt", lambda: (lambda r: r[0] == "prompt" and "target" in r[1])(D.recommend(S(baseline=0.93))), "stop when good enough; reason mentions target")
check("changing knowledge means rag", lambda: D.recommend(S(knowledge_changes=True))[0] == "rag", "facts belong in retrieval")
check("rag beats finetune even with lots of data", lambda: D.recommend(S(knowledge_changes=True, examples=100000))[0] == "rag", "order matters")
check("too few examples means prompt", lambda: (lambda r: r[0] == "prompt" and "examples" in r[1])(D.recommend(S(examples=30))), "reason mentions examples")
check("format need with enough data means finetune", lambda: D.recommend(S())[0] == "finetune" and D.recommend(S(needs_format_or_style=False, cost_pressure=True))[0] == "finetune", "format, style or cost")
check("no reason to finetune means prompt", lambda: D.recommend(S(needs_format_or_style=False))[0] == "prompt", "default")
check("finetune_prerequisites lists what is missing", lambda: D.finetune_prerequisites(S()) == [] and D.finetune_prerequisites(S(baseline=None, examples=10, needs_format_or_style=False)) == ["baseline measured", "enough examples", "a reason prompting cannot meet"], "three prerequisites")
def _ke():
    try:
        D.next_step("magic")
    except KeyError:
        return True
    return False
check("next_step gives the follow-up and rejects unknown choices", lambda: "retrieval" in D.next_step("rag").lower() and _ke(), "KeyError for an unknown choice")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
