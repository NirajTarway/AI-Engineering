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


O = load("optimize")
close = lambda a, b: abs(a - b) < 1e-6
check("quantized_gb", lambda: O.quantized_gb(7e9, 16) == 14.0 and O.quantized_gb(7e9, 4) == 3.5 and O.quantized_gb(7e9, 8) == 7.0, "params * bits / 8 / 1e9")
check("kv_cache_bytes: the walkthrough", lambda: O.kv_cache_bytes(32, 8, 128, 4096, 1) == 536_870_912, "2 * 32 * 8 * 128 * 4096 * 2")
check("kv cache scales with batch and context", lambda: O.kv_cache_bytes(32, 8, 128, 4096, 8) == 8 * 536_870_912 and O.kv_cache_bytes(32, 8, 128, 8192, 1) == 2 * 536_870_912, "linear in both")
check("batched_throughput", lambda: O.batched_throughput(40, 1) == 40 and close(O.batched_throughput(40, 4), 124.0), "40 * (1 + 3 * 0.7)")
check("batch_latency_ms", lambda: O.batch_latency_ms(1000, 1) == 1000 and close(O.batch_latency_ms(1000, 4), 1150.0), "1000 * (1 + 0.05 * 3)")
check("speculative_tokens_per_step", lambda: close(O.speculative_tokens_per_step(0.8, 4), 3.36160) and O.speculative_tokens_per_step(1, 4) == 5 and close(O.speculative_tokens_per_step(0.0, 4), 1.0), "(1 - a^(k+1)) / (1 - a)")
check("best_batch picks the largest feasible batch", lambda: O.best_batch(40, 1000, 1200, [1, 2, 4, 8, 16]) == 4, "latency 1150 at batch 4; 1350 at batch 8")
check("best_batch returns None when nothing fits", lambda: O.best_batch(40, 1000, 900, [1, 2, 4]) is None, "even batch 1 takes 1000 ms")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
