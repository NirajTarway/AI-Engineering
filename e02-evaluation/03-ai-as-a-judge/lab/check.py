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


import re
from fakellm import FakeModel
J = load("judge")
def fair(p):
    a = re.search(r"Answer A: (.*)", p).group(1)
    b = re.search(r"Answer B: (.*)", p).group(1)
    return "A" if len(a) <= len(b) else "B"   # prefers the shorter answer
FAIR, BIASED = FakeModel(default=fair), FakeModel(default="A")
check("parse_score finds the first score 1-5", lambda: J.parse_score("Score: 4/5") == 4 and J.parse_score("I give it a 2.") == 2, "first integer from 1 to 5")
def _noscore():
    try:
        J.parse_score("no idea")
    except ValueError:
        return True
    return False
check("parse_score raises when there is no score", _noscore, "ValueError")
check("judge_score returns the parsed score and shows the rubric", lambda: (lambda m: J.judge_score(m, "q?", "ans", "RUBRIC-TEXT") == 4 and "RUBRIC-TEXT" in m.calls[0])(FakeModel(default="Score: 4")), "include the rubric in the prompt")
def _strict():
    if [J.pairwise(FakeModel(default=r), "q", "x", "y") for r in ("B", "b.", "Answer B")] != ["B", "B", "B"]:
        return False
    try:
        J.pairwise(FakeModel(default="Answer B is better"), "q", "x", "y")
    except ValueError:
        return True
    return False
check("pairwise reads the verdict letter, and refuses to guess", lambda: _strict() and J.pairwise(FAIR, "q", "short", "a much longer answer") == "A" and J.pairwise(FAIR, "q", "a much longer answer", "short") == "B", "prompt lines: Answer A: ... / Answer B: ...; the word 'Answer' also starts with A")
check("pairwise_debiased accepts a consistent winner", lambda: J.pairwise_debiased(FAIR, "q", "short", "a much longer answer") == "a" and J.pairwise_debiased(FAIR, "q", "a much longer answer", "short") == "b", "both orders must agree")
check("pairwise_debiased calls a biased judge a tie", lambda: J.pairwise_debiased(BIASED, "q", "x", "yy") == "tie", "always-A contradicts itself after the swap")
check("position_bias: 1.0 for always-A, 0.0 for fair", lambda: J.position_bias(BIASED, "q", [("a", "bb"), ("cc", "d")]) == 1.0 and J.position_bias(FAIR, "q", [("a", "bb"), ("cc", "d")]) == 0.0 and J.position_bias(FAIR, "q", []) == 0.0, "same slot both times counts as bias")
check("agreement with tolerance", lambda: J.agreement([4, 5, 2, 3], [4, 3, 2, 4], tol=0) == 0.5 and J.agreement([4, 5, 2, 3], [4, 3, 2, 4], tol=1) == 0.75 and J.agreement([], []) == 0.0, "within tol counts")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
