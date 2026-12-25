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
P = load("plan")
TH = {"correct": ("min", 0.85), "cites": ("min", 0.95), "p95_ms": ("max", 3000)}
check("all thresholds met gives go", lambda: P.go_no_go({"correct": 0.9, "cites": 0.96, "p95_ms": 2500}, TH) == "go", "no metric fails")
check("a 'min' metric below its limit fails", lambda: P.failing_metrics({"correct": 0.9, "cites": 0.9, "p95_ms": 2500}, TH) == ["cites"], "0.9 < 0.95")
check("a 'max' metric above its limit fails", lambda: P.failing_metrics({"correct": 0.9, "cites": 0.96, "p95_ms": 4000}, TH) == ["p95_ms"], "4000 > 3000")
check("equal to the limit passes", lambda: P.failing_metrics({"correct": 0.85, "cites": 0.95, "p95_ms": 3000}, TH) == [], "limits are inclusive")
check("a missing metric fails, and one miss means no-go", lambda: P.failing_metrics({"correct": 0.9}, TH) == ["cites", "p95_ms"] and P.go_no_go({"correct": 0.9}, TH) == "no-go", "not measured is not passed")
check("explain names each failure", lambda: any("cites" in l and "0.9" in l for l in P.explain({"correct": 0.9, "cites": 0.9, "p95_ms": 1}, TH)), "e.g. cites: 0.9 < 0.95 (min)")
b = pathlib.Path("BRIEF.md")
text = b.read_text(encoding="utf-8") if b.exists() else ""
heads = ["Use case", "Success metrics", "Failure budget", "Human fallback", "Build, buy or skip"]
check("BRIEF.md has all five sections, filled", lambda: all(re.search(r"^## " + h + r"\s*\n+\s*[^(\s]", text, re.M) for h in heads), "copy BRIEF.template.md to BRIEF.md and replace the bracketed hints")
check("BRIEF.md success metrics contain numbers", lambda: len(re.findall(r"\d", text.split("## Success metrics")[-1].split("## Failure budget")[0])) >= 2, "give each metric a threshold number")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
