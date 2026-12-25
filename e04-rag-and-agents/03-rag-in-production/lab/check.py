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
G = load("rag")
CH = [{"id": "policy-4", "text": "Refunds within 30 days.", "score": 0.8, "updated": 990},
      {"id": "faq-2", "text": "Shipping is free over 50.", "score": 0.3, "updated": 990},
      {"id": "old-1", "text": "Refunds within 14 days.", "score": 0.7, "updated": 600}]
check("drop_stale removes old chunks, inclusive limit", lambda: [c["id"] for c in G.drop_stale(CH, 1000, 365)] == ["policy-4", "faq-2"] and len(G.drop_stale(CH, 1000, 400)) == 3, "now - updated <= max age")
check("cited_ids finds ids in order without duplicates", lambda: G.cited_ids("30 days [policy-4] and [faq-2], again [policy-4]") == ["policy-4", "faq-2"], "regex for [id]")
check("hallucinated_citations finds unknown ids", lambda: G.hallucinated_citations(["policy-4", "policy-9", "a"], CH) == ["a", "policy-9"], "ids not sent")
m = FakeModel(default="30 days [policy-4]")
r = safe(lambda: G.answer_with_citations(m, "refund window?", CH), {})
check("a grounded answer is cited and not abstained", lambda: r["citations"] == ["policy-4"] and r["abstained"] is False and r["uncited"] is False and r["bad_citations"] == [], "cite what the model used")
check("only chunks above min_score reach the prompt", lambda: "[policy-4]" in m.calls[0] and "[faq-2]" not in m.calls[0] and "[old-1]" in m.calls[0], "score >= 0.5 keeps policy-4 and old-1")
m2 = FakeModel(default="should not be called")
check("no evidence: abstain without calling the model", lambda: (lambda r: r["abstained"] is True and r["answer"] == "I don't know based on the documents." and m2.calls == [])(G.answer_with_citations(m2, "q", CH, min_score=0.95)), "do not spend a call on no evidence")
check("an uncited answer is flagged", lambda: G.answer_with_citations(FakeModel(default="30 days"), "q", CH)["uncited"] is True, "no [id] in the reply")
check("a citation to an unseen source is flagged", lambda: G.answer_with_citations(FakeModel(default="x [policy-9]"), "q", CH)["bad_citations"] == ["policy-9"], "compare with the ids actually sent")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
