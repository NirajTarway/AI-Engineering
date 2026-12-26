# E10-09 solutions: Framework or plain code?

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`compare.py`** (also in [solution/compare.py](solution/compare.py))

```python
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
```

**`DECISION.md`** (also in [solution/DECISION.md](solution/DECISION.md))

````markdown
# Which version do we use?

## Decision

We use the plain version for the order-status helper: one model, two tools, one question and one answer, no waiting.

## Evidence

All three versions pass 5 of 5 cases with 10 model calls and stop a stubborn model after 4 calls. The plain version needs the fewest packages and starts fastest; our own loop is 21 lines.

## What we give up

Middleware for approval and limits, ready-made streaming, and state that survives a restart. We would have to write and test those parts ourselves.

## We will change this when

A customer request must wait for a person, or a run must continue after a restart. Then we take the LangGraph version and run the same five cases first.
````

## Exercise notes

- **Exercise 1.** Plain: the import of the message classes (and `bind_tools`). LangChain: two imports. LangGraph: three. Prompt, tools and cases: none.
- **Exercise 2.** 5 and 15 with this lab's versions. The list is a good place to start a security review.
- **Exercise 3.** The versions need no change; the scripted model does, because it answers after the first result. With 4 allowed model calls there is room for it.
- **Exercise 4.** Plain: a `try` around `model.invoke`, about 4 lines. LangChain: `ModelRetryMiddleware` in the list, 1 line and an import. LangGraph: `retry_policy=RetryPolicy(max_attempts=2, retry_on=TimeoutError)` at `add_node`, 1 line and an import. Without `retry_on` ours did **not** try again: by default LangGraph does not repeat a `TimeoutError`, because it belongs to Python's `OSError` family. In all three, limit the retries (E09-03).
- **Exercise 5.** There is no fixed answer. Typical surprises: default limits, hidden system prompts, and what is sent to the maker's servers.

**Challenge.** The part most often missing is the last one: a fact that would make you decide differently.

## Quiz answers

1. The three versions fail in the same cases: the model decides, not the framework.
2. Waiting for people, surviving restarts, branching work.
3. So that every version, and the tests, can use the same ones, and you can leave a framework.
4. Fix the version that fits and run the tests again; do not take another one quietly.
5. Upgrades, security updates in its dependencies, and learning its hidden behaviour.
