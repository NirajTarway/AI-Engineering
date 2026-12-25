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


P = load("prompts")
T = lambda v=1, t="Notes: {notes}\nQ: {question}": P.PromptTemplate("answer", v, t)
check("variables finds the holes", lambda: T().variables() == {"notes", "question"}, "regex for {name}")
check("render fills in values, and never inside a value", lambda: T().render(notes="n", question="q") == "Notes: n\nQ: q" and T().render(notes="see {question}", question="q") == "Notes: see {question}\nQ: q", "replace each {name} in ONE pass over the template")
def _raises(exc, fn):
    try:
        fn()
    except exc:
        return True
    except Exception:
        return False
    return False
check("render: missing variable is a KeyError", lambda: _raises(KeyError, lambda: T().render(question="q")), "name the missing variable")
check("render: unexpected variable is a ValueError", lambda: _raises(ValueError, lambda: T().render(notes="n", question="q", tone="x")), "do not ignore extras")
check("fingerprint is 8 hex chars and changes with the text", lambda: len(T().fingerprint()) == 8 and T().fingerprint() != T(t="Other {notes} {question}").fingerprint(), "sha256 of the text")
def _reg():
    r = P.Registry()
    r.add(T(1)); r.add(T(2, "New {notes} {question}"))
    return r
check("latest returns the highest version", lambda: _reg().latest("answer").version == 2, "max version")
check("a published version cannot change; identical re-add is fine", lambda: (lambda r: _raises(ValueError, lambda: r.add(T(1, "different {notes} {question}"))) and r.add(T(1)) is None)(_reg()), "ValueError on different text")
check("get and changed", lambda: _raises(KeyError, lambda: _reg().get("answer", 9)) and _reg().changed("answer", 1, 2) is True and _reg().changed("answer", 1, 1) is False, "KeyError when unknown; compare fingerprints")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
