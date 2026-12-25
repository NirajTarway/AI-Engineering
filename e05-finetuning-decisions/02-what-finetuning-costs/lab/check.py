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


P = load("peft")
check("full and LoRA parameter counts", lambda: P.full_params(4096, 4096) == 16_777_216 and P.lora_params(4096, 4096, 8) == 65_536, "r * (d_in + d_out)")
check("trainable fraction", lambda: abs(P.trainable_fraction(4096, 4096, 8) - 65_536 / 16_777_216) < 1e-12, "about 0.39%")
check("a rectangular matrix", lambda: P.lora_params(1000, 4000, 4) == 20_000 and P.full_params(1000, 4000) == 4_000_000, "r * (1000 + 4000)")
check("model_lora_params sums the matrices", lambda: P.model_lora_params([(4096, 4096), (4096, 11008)], 8) == 65_536 + 8 * (4096 + 11008), "add each matrix")
check("weights_gb", lambda: P.weights_gb(7e9, 2) == 14.0 and P.weights_gb(7e9, 0.5) == 3.5, "decimal gigabytes")
check("full finetune training memory", lambda: abs(P.training_gb(7e9, 7e9) - 98.0) < 1e-9, "14 + 7e9 * 12 / 1e9")
check("LoRA training memory is close to the weights alone", lambda: abs(P.training_gb(7e9, 4e6) - 14.048) < 1e-9, "14 + 0.048")
check("max_rank_for_budget", lambda: P.max_rank_for_budget(4096, 4096, 65_536) == 8 and P.max_rank_for_budget(4096, 4096, 65_535) == 7 and P.max_rank_for_budget(4096, 4096, 100) == 0, "floor(budget / (d_in + d_out))")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
