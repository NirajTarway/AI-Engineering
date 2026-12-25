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


F = load("feedback")
ev = lambda aid, kind, prompt="p", answer="a": {"answer_id": aid, "kind": kind, "prompt": prompt, "answer": answer}
EV = [ev("a1", "thumbs_down", "Where is my order?", "bad1"), ev("a1", "regenerate", "Where is my order?", "bad1"), ev("a2", "thumbs_up", "Refund rules?"), ev("a2", "copy", "Refund rules?"), ev("a3", "edit", "Third?")]
def _ke():
    try:
        F.signal(ev("x", "wink"))
    except KeyError:
        return True
    return False
check("signal scores each kind; unknown kinds are an error", lambda: F.signal(ev("x", "thumbs_up")) == 1.0 and F.signal(ev("x", "regenerate")) == -0.5 and _ke(), "use the SIGNALS table")
check("net_scores sums per answer", lambda: F.net_scores(EV) == {"a1": -1.5, "a2": 1.5, "a3": -0.5}, "-1 + -0.5; 1 + 0.5; -0.5")
check("satisfaction_rate uses explicit votes only", lambda: F.satisfaction_rate(EV) == 0.5 and F.satisfaction_rate([ev("a", "copy")]) is None and F.satisfaction_rate([]) is None, "up / (up + down); None with no votes")
check("candidate_cases picks answers at or below the threshold", lambda: F.candidate_cases(EV) == [{"prompt": "Where is my order?", "bad_answer": "bad1", "tag": "feedback"}], "only a1 (-1.5) qualifies at -1.0")
check("the threshold is inclusive and adjustable", lambda: len(F.candidate_cases(EV, threshold=-0.5)) == 2 and F.candidate_cases([ev("z", "thumbs_down", "q")], -1.0)[0]["prompt"] == "q", "-1.0 <= -1.0")
check("one case per distinct prompt, sorted", lambda: [c["prompt"] for c in F.candidate_cases([ev("b", "thumbs_down", "Zed  question"), ev("c", "thumbs_down", "zed question"), ev("d", "thumbs_down", "Alpha")])] == ["Alpha", "Zed  question"], "dedupe by normalised prompt, keep the first")
check("needs_privacy_review finds emails and keys", lambda: F.needs_privacy_review({"prompt": "mail jo@x.example", "bad_answer": "x"}) and F.needs_privacy_review({"prompt": "p", "bad_answer": "sk-FAKE-abc12345"}) and not F.needs_privacy_review({"prompt": "plain", "bad_answer": "text"}), "prompt or answer")
check("empty input gives empty results", lambda: F.net_scores([]) == {} and F.candidate_cases([]) == [], "no events, no cases")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
