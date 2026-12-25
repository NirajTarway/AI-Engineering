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


M = load("metrics")
check("normalize removes case, punctuation and articles", lambda: M.normalize("The  Eiffel Tower!") == "eiffel tower", "-> 'eiffel tower'")
check("exact_match ignores formatting", lambda: M.exact_match("eiffel tower!", "The Eiffel Tower") and not M.exact_match("tower", "eiffel tower"), "compare normalised text")
check("token_f1 gives partial credit", lambda: abs(M.token_f1("The tower in Paris called Eiffel", "The Eiffel Tower") - 4 / 7) < 1e-9, "P=2/5, R=2/2, F1=4/7")
check("token_f1 edge cases", lambda: M.token_f1("", "") == 1.0 and M.token_f1("a b", "") == 0.0 and M.token_f1("cat", "dog") == 0.0 and M.token_f1("the cat ate the fish", "fish ate the cat") == 1.0, "both empty is 1.0; no overlap is 0.0; order is ignored")
check("valid_json_keys needs a JSON object with the keys", lambda: M.valid_json_keys('{"a": 1, "b": 2}', ["a", "b"]) and not M.valid_json_keys('{"a": 1}', ["a", "b"]) and not M.valid_json_keys("[1]", ["a"]) and not M.valid_json_keys("nope", []), "parse, then check keys")
check("numeric_close reads commas and decimals", lambda: M.numeric_close("about 1,200 dollars", 1200) and M.numeric_close("It is 3.14", 3.14159, tol=0.01), "strip thousands commas")
check("numeric_close rejects far values and no number", lambda: not M.numeric_close("1300", 1200) and not M.numeric_close("many", 5) and M.numeric_close("0", 0), "relative tolerance; zero uses absolute")
check("regex_pass ignores case", lambda: M.regex_pass("Order ID: AB-1234", r"ab-\d{4}") and not M.regex_pass("none", r"\d"), "re.search with re.I")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
