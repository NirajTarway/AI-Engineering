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


import pathlib, re
from fakellm import FakeModel
D = load("docsy")
NT = D.NOTES
check("score: share of content words found", lambda: abs(D.score("What is the refund window?", NT["policy"]) - 0.5) < 1e-9 and D.score("password reset", NT["password"]) == 1.0, "stopwords removed; tokens() stems plurals")
check("score: stopwords alone score zero", lambda: D.score("what is the", NT["policy"]) == 0.0 and D.score("refund", NT["hours"]) == 0.0, "no content words, no score")
check("retrieve: best notes first, ties by id", lambda: [i for i, _ in D.retrieve("How do I reset my password?", NT, k=2)][0] == "password" and [i for i, _ in D.retrieve("zzz qqq", {"b": "x", "a": "y"}, k=2)] == ["a", "b"], "sort by (-score, id)")
check("retrieve returns (id, score) pairs, at most k", lambda: (lambda r: len(r) == 2 and isinstance(r[0][1], float))(D.retrieve("shipping express", NT, k=2)), "k pairs")
def _abstain():
    m = FakeModel(default="should not run")
    r = D.answer("Do you sell gift cards?", NT, m)
    return r == {"answer": "I don't know based on the notes.", "ids": [], "abstained": True} and m.calls == []
check("answer abstains without calling the model", _abstain, "no evidence, no call")
def _answers():
    m = FakeModel(default="30 days [policy]")
    r = D.answer("What is the refund window?", NT, m)
    return r["answer"] == "30 days [policy]" and r["ids"] == ["policy"] and r["abstained"] is False and "[policy] Refunds are available" in m.calls[0] and "Question: What is the refund window?" in m.calls[0]
check("answer cites its sources and shows them to the model", _answers, "prompt has [id] lines then the question")
E = safe(lambda: D.run_eval(D.demo_model(), NT, D.CASES), {})
check("run_eval: the demo model passes every case", lambda: E["pass_rate"] == 1.0 and E["answerable_rate"] == 1.0 and E["abstain_rate"] == 1.0 and E["failures"] == [], "8 of 8")
E2 = safe(lambda: D.run_eval(FakeModel(default="no idea"), NT, D.CASES), {})
check("run_eval reports failures for a bad model", lambda: abs(E2["pass_rate"] - 2 / 8) < 1e-9 and E2["answerable_rate"] == 0.0 and E2["abstain_rate"] == 1.0 and len(E2["failures"]) == 6 and E2["failures"] == sorted(E2["failures"]), "only the 2 abstentions pass")
check("run_eval handles empty input", lambda: D.run_eval(D.demo_model(), NT, []) == {"pass_rate": 0.0, "answerable_rate": 0.0, "abstain_rate": 0.0, "failures": []}, "zeros, no division errors")
TH = {"pass_rate": ("min", 0.85), "abstain_rate": ("min", 0.9)}
check("release_decision: go and no-go with reasons", lambda: D.release_decision({"pass_rate": 0.9, "abstain_rate": 1.0}, TH) == ("go", []) and D.release_decision({"pass_rate": 0.8, "abstain_rate": 1.0}, TH)[0] == "no-go" and D.release_decision({"pass_rate": 0.9}, TH)[0] == "no-go", "a missing metric is a no-go")
check("monthly_cost", lambda: abs(D.monthly_cost(50_000, 800, 120, 3, 15) - 210.0) < 1e-9, "50000 * 0.0042")
def doc(name):
    p = pathlib.Path(name)
    return p.read_text(encoding="utf-8") if p.exists() else ""
def filled(text, heads):
    return all(re.search(r"^## " + re.escape(h) + r"\s*\n+\s*[^(\s]", text, re.M) for h in heads)
B = doc("BRIEF.md")
check("BRIEF.md: five sections filled, success metrics with numbers", lambda: filled(B, ["Use case", "Success metrics", "Failure budget", "Fallback", "Build, buy or skip"]) and len(re.findall(r"\d", B.split("## Success metrics")[-1].split("## Failure budget")[0])) >= 2, "copy BRIEF.template.md and replace the hints; thresholds need numbers")
A = doc("ARCH.md")
check("ARCH.md: four sections that mention the guard, fallback, redaction and feedback", lambda: filled(A, ["Request flow", "Guards and fallback", "Observability", "Feedback loop"]) and all(w in A.lower() for w in ["guard", "fallback", "redact", "feedback"]), "name the real mechanisms")
C = doc("COST.md")
check("COST.md: assumptions, an estimate with numbers, a first optimisation", lambda: filled(C, ["Assumptions", "Monthly estimate", "First optimisation"]) and len(re.findall(r"\d+", C.split("## Monthly estimate")[-1].split("## First optimisation")[0])) >= 3 and "assum" in C.lower(), "show your arithmetic and label assumptions")
V = doc("EVAL.md")
check("EVAL.md: four sections, with a gate and a slice discussion", lambda: filled(V, ["Golden set", "Metrics and gate", "Slices", "Release decision"]) and "waive" in V.lower() and len(re.findall(r"\d", V.split("## Metrics and gate")[-1].split("## Slices")[0])) >= 1, "thresholds with numbers and who may waive")
O = doc("OPS.md")
check("OPS.md: release, rollout and way back, alerts, maintenance", lambda: filled(O, ["Release and health", "Rollout and way back", "Alerts", "Maintenance"]) and len(re.findall(r"\d+", O.split("## Rollout and way back")[-1].split("## Alerts")[0])) >= 2 and all(w in O.lower() for w in ["roll back", "alert", "owner"]), "copy OPS.template.md; the rollout needs numbers, every task an owner")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
