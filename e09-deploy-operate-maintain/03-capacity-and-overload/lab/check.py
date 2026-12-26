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


C = load("capacity")
check("in_progress and copies_needed", lambda: C.in_progress(4, 5) == 20 and C.copies_needed(4, 5, 8) == 4 and C.copies_needed(4, 15, 8) == 11, "4 x 5 = 20; 20 / 5.6 = 3.57")
check("copies_needed at the edges", lambda: C.copies_needed(0, 5, 8) == 1 and C.copies_needed(4, 5, 10, target=1.0) == 2 and C.copies_needed(7, 1, 1, target=0.7) == 10, "at least one copy; 7 / 0.7 is 10, not 11: round before math.ceil")
def _bucket():
    b = C.TokenBucket(2, 5)
    first = [b.allow(0) for _ in range(6)]
    return first == [True] * 5 + [False] and b.allow(0.5) and not b.allow(0.5) and b.allow(100, cost=5) and not b.allow(100)
check("TokenBucket allows a burst, then the rate, and never overfills", _bucket, "5 at once, then 2 per second, at most 5 saved up")
def _cost():
    b = C.TokenBucket(100, 1000)
    return b.allow(0, 900) and not b.allow(0, 200) and b.allow(0, 100) and not b.allow(5, 501) and b.allow(5, 500) and not b.allow(1, 1)
check("TokenBucket counts cost; a refusal takes nothing; time never runs backwards", _cost, "900 + 100 fit into 1000; refusing 200 must not empty the bucket")
def _fair():
    f = C.FairLimiter(1, 2)
    return [f.allow("script", 0) for _ in range(4)] == [True, True, False, False] and f.allow("ana", 0) and f.allow("script", 1)
check("FairLimiter: one customer cannot use another's share", _fair, "a bucket per customer")
check("admit refuses a wait that is too long", lambda: C.admit(39, 4, 10) is True and C.admit(40, 4, 10) is False and C.admit(0, 0, 10) is False, "(waiting + 1) / per_second")
check("retry_delay: backoff, jitter, cap and the provider's wish", lambda: C.retry_delay(0, 1.0) == 1 and C.retry_delay(3, 0.5) == 4 and C.retry_delay(10, 1.0) == 30 and C.retry_delay(2, 0.0) == 0 and C.retry_delay(1, 0.5, retry_after=7) == 7, "chance * min(cap, base * 2**attempt)")
check("calls_per_request", lambda: C.calls_per_request(0, 3) == 1 and C.calls_per_request(1, 3) == 4 and abs(C.calls_per_request(0.5, 3) - 1.875) < 1e-9 and C.calls_per_request(0.9, 0) == 1, "1 + f + f^2 + f^3")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
