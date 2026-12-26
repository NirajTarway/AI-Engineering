"""Measure three versions of one agent, then decide with a rule."""
import importlib.metadata
import pathlib
import re
import subprocess
import sys


def run_cases(ask, cases):
    """Run all cases with one version. A case passes if the answer contains case["says"] (ignore
    case); an exception is a failed case, not the end of the comparison. Return
    {"passed": <share, 3 decimals>, "model_calls": <sum over the cases that did not crash>,
     "failed": [questions]}."""
    failed, calls = [], 0
    for case in cases:
        try:
            result = ask(case["question"])
        except Exception:
            failed.append(case["question"])
            continue
        calls += result["model_calls"]
        if case["says"].lower() not in result["answer"].lower():
            failed.append(case["question"])
    return {"passed": round(1 - len(failed) / len(cases), 3), "model_calls": calls, "failed": failed}


def code_lines(path):
    """Lines that are neither empty nor only a comment (a line that starts with #)."""
    lines = pathlib.Path(path).read_text(encoding="utf-8").splitlines()
    return sum(1 for line in lines if line.strip() and not line.strip().startswith("#"))


def packages_behind(name):
    """All installed packages that `name` needs, directly or indirectly, itself included, as a set
    of lower-case names with "-" instead of "_" and ".".

    importlib.metadata.requires(name) gives lines such as "langgraph<2,>=1.3" or
    'boto3; extra == "aws"'. Skip lines with "extra ==" and packages that are not installed.
    """
    found, todo = set(), [name]
    while todo:
        current = re.sub(r"[-_.]+", "-", todo.pop()).lower()
        if current in found:
            continue
        try:
            needs = importlib.metadata.requires(current) or []
        except importlib.metadata.PackageNotFoundError:
            continue
        found.add(current)
        todo += [re.match(r"[\w.-]+", line).group() for line in needs if "extra ==" not in line]
    return found


def import_seconds(module):
    """Seconds that a fresh Python needs to import `module` (best of 3). Given."""
    code = f"import time; t = time.perf_counter(); import {module}; print(time.perf_counter() - t)"
    runs = [subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True) for _ in range(3)]
    return round(min(float(r.stdout) for r in runs), 2)


def choose(results, needs):
    """The name of the version to use, or None.

    `results` maps "plain", "langchain" and "langgraph" to what run_cases returned.
    `needs` is a set of words. Only a version that passes ALL cases may be chosen. Take the first
    that fits:
    - "resume" (continue after a restart, wait for a person) or "branches" needs "langgraph"
    - "integrations" (many model or data providers) or "middleware" needs "langchain"
    - otherwise "plain": the fewest parts that do the job
    If the version that fits does not pass, return None: fix it first, do not take another one quietly.
    """
    if needs & {"resume", "branches"}:
        wanted = "langgraph"
    elif needs & {"integrations", "middleware"}:
        wanted = "langchain"
    else:
        wanted = "plain"
    return wanted if results[wanted]["passed"] == 1 else None
