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


L = load("latency")
MS = [900, 950, 1000, 1000, 1100, 1150, 1200, 1300, 1400, 9000]
check("percentile uses nearest rank", lambda: L.percentile(MS, 50) == 1100 and L.percentile(MS, 95) == 9000 and L.percentile(MS, 10) == 900 and L.percentile([5, 1, 3], 100) == 5 and L.percentile(list(range(1, 101)), 55) == 55, "rank = ceil(p * n / 100); multiply first, because 55 / 100 * 100 is 55.00000000000001 in Python")
def _bad(*a):
    try:
        L.percentile(*a)
    except ValueError:
        return True
    return False
def _bad_tps():
    try:
        L.tokens_per_second(10, 400, 400)
    except ValueError:
        return True
    return False
check("percentile rejects bad input", lambda: _bad([], 50) and _bad([1], 0) and _bad([1], 101), "ValueError")
S = safe(lambda: L.summarize_latencies(MS), {})
check("summarize_latencies", lambda: S["p50"] == 1100 and S["p95"] == 9000 and S["p99"] == 9000 and S["mean"] == 1900 and S["max"] == 9000, "the mean hides the tail")
check("tokens_per_second excludes the wait for the first token", lambda: L.tokens_per_second(200, 4400, 400) == 50 and L.tokens_per_second(100, 2000) == 50, "tokens / seconds of decoding")
check("tokens_per_second rejects impossible timings", _bad_tps, "ValueError when total <= ttft")
check("request_latency", lambda: L.request_latency(400, 200, 20) == 4400, "400 + 200 * 20")
check("throughput", lambda: L.throughput(300, 60) == 5 and L.throughput(1, 4) == 0.25, "requests / seconds")
check("meets_slo", lambda: L.meets_slo(MS, 50, 1500) is True and L.meets_slo(MS, 95, 3000) is False and L.meets_slo(MS, 95, 9000) is True, "percentile <= limit, inclusive")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
