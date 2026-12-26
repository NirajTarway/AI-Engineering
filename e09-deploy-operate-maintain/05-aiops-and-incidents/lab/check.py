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


A = load("aiops")
QUIET = [50, 52, 49, 51, 50, 53, 50, 48, 51, 50, 52, 50]
check("anomalies finds the spike and ignores ordinary noise", lambda: A.anomalies(QUIET + [90, 51, 50]) == [12] and A.anomalies(QUIET + [54, 47]) == [], "median 50, MAD 1: the limit is 5 x 1.4826 = 7.4")
check("anomalies is not blinded by an earlier spike, nor nervous on a flat line", lambda: A.anomalies(QUIET + [900, 90]) == [12, 13] and A.anomalies([7] * 12 + [8, 7, 20]) == [14] and A.anomalies([1, 2]) == [], "use the median, not the mean; floor = 1.0")
DEPS = {"shop": ["api"], "api": ["db"]}
AL = [{"id": "a1", "service": "db", "at": 0}, {"id": "a2", "service": "api", "at": 60}, {"id": "a3", "service": "shop", "at": 90}, {"id": "a4", "service": "mail", "at": 100}]
check("group_alerts joins alerts that are near in time and connected", lambda: A.connected("api", "db", DEPS) and A.connected("db", "api", DEPS) and not A.connected("shop", "db", DEPS) and A.group_alerts(AL, DEPS) == [["a1", "a2", "a3"], ["a4"]] and A.group_alerts(list(reversed(AL)), DEPS) == [["a1", "a2", "a3"], ["a4"]], "mail is not connected to the others; sort by time first")
check("group_alerts separates by time and merges when a link appears", lambda: A.group_alerts([{"id": "x", "service": "db", "at": 0}, {"id": "y", "service": "db", "at": 1000}], DEPS) == [["x"], ["y"]] and A.group_alerts([{"id": "s", "service": "shop", "at": 0}, {"id": "d", "service": "db", "at": 10}, {"id": "p", "service": "api", "at": 20}], DEPS) == [["s", "d", "p"]] and A.group_alerts([], DEPS) == [], "shop and db are linked only once api arrives")
check("likely_causes looks through the whole chain", lambda: A.likely_causes(["db", "api", "shop"], DEPS) == ["db"] and A.likely_causes(["shop", "db"], DEPS) == ["db"] and A.likely_causes(["shop", "mail"], DEPS) == ["mail", "shop"] and A.likely_causes(["a", "b"], {"a": ["b"], "b": ["a"]}) == [], "shop needs db through api; services that need each other must not loop for ever")
check("grounded accepts only summaries that cite known alerts", lambda: A.grounded("Database slowed first [a1], then the API [a2].", ["a1", "a2"]) is True and A.grounded("The network failed.", ["a1"]) is False and A.grounded("See [a1] and [a9].", ["a1"]) is False, "at least one [id], all of them in the evidence")
BOOK = {"restart": {"mode": "auto", "max": 1}, "rollback": {"mode": "approve", "max": 1}}
check("decide: run, ask or deny", lambda: A.decide({"action": "restart", "count": 1}, BOOK) == "run" and A.decide({"action": "restart", "count": 5}, BOOK) == "ask" and A.decide({"action": "rollback", "count": 1}, BOOK) == "ask" and A.decide({"action": "rollback", "count": 1, "approved_by": "on-call"}, BOOK) == "run", "auto within the limit; everything else needs a person")
check("decide denies what is not in the runbook, whoever asks", lambda: A.decide({"action": "delete_backups", "count": 1}, BOOK) == "deny" and A.decide({"action": "drop_table", "count": 1, "approved_by": "on-call"}, BOOK) == "deny" and all(A.decide({"action": "restart", "count": c}, BOOK) == "deny" for c in (0, -1, "all", True, 1.5)), "an approval does not add an action; counts are whole numbers from 1")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
