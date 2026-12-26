# E09-05 solutions: AIOps: AI that helps run systems

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`aiops.py`** (also in [solution/aiops.py](solution/aiops.py))

```python
"""A small AIOps pipeline: statistics find and group, a model may explain, a policy decides."""
import re
from statistics import median


def anomalies(values, window=12, k=5.0, floor=1.0):
    found = []
    for i in range(window, len(values)):
        past = values[i - window:i]
        mid = median(past)
        mad = median(abs(v - mid) for v in past)
        if abs(values[i] - mid) > k * max(1.4826 * mad, floor):
            found.append(i)
    return found


def connected(a, b, deps):
    return a == b or b in deps.get(a, ()) or a in deps.get(b, ())


def group_alerts(alerts, deps, gap=300):
    groups = []
    for alert in sorted(alerts, key=lambda a: a["at"]):
        fits = [g for g in groups if any(alert["at"] - a["at"] <= gap and connected(a["service"], alert["service"], deps) for a in g)]
        merged = sorted((a for g in fits for a in g), key=lambda a: a["at"]) + [alert]
        groups = [g for g in groups if g not in fits] + [merged]
    return [[a["id"] for a in g] for g in sorted(groups, key=lambda g: g[0]["at"])]


def _needs(service, deps):
    """Everything a service needs, directly or through others (safe if services need each other)."""
    seen, todo = set(), list(deps.get(service, ()))
    while todo:
        s = todo.pop()
        if s not in seen:
            seen.add(s)
            todo.extend(deps.get(s, ()))
    return seen


def likely_causes(services, deps):
    group = set(services)
    return sorted(s for s in group if not (_needs(s, deps) & (group - {s})))


def grounded(summary, ids):
    cited = re.findall(r"\[(\w+)\]", summary)
    return bool(cited) and all(c in ids for c in cited)


def decide(proposal, runbook):
    rule, count = runbook.get(proposal["action"]), proposal.get("count", 1)
    if rule is None or type(count) is not int or count < 1:
        return "deny"
    if proposal.get("approved_by"):
        return "run"
    return "run" if rule["mode"] == "auto" and count <= rule["max"] else "ask"
```

## Exercise notes

- **Exercise 1.** "Which prompt is live?" is LLMOps, "retrain the fraud model" is MLOps, "group tonight's alerts" is AIOps. An assistant for operations that is itself an LLM product needs both: AIOps is its purpose, LLMOps is how you run it.
- **Exercise 2.** The lab's rule finds indexes 12 and 13. A rule of "more than 5 standard deviations from the mean of the last 12" finds only 12: the 900 lifts the mean to about 121 and the standard deviation to about 235, so 90 looks normal.
- **Exercise 3.** Keep the raw list one click away even when the summary is accepted: `grounded` proves that the ids exist, not that the sentence about them is true.
- **Exercise 4.** Keep the times of the automatic runs per action, drop those older than an hour, and return `ask` from the third on. A test: runs at 0, 10 and 20 minutes give run, run, ask; at 61 minutes the first one has expired, so it runs again.
- **Exercise 5.** It must fail when the cause sends no alert (an expired certificate, a wrong setting, the provider), or when the dependency map is incomplete. Then a healthy-looking list of guesses is wrong, which is why a person confirms.

**Challenge.** A good design starts read-only, names one reversible action, shows alert ids and links, and has a switch that everybody on call has tried.

## Quiz answers

1. AIOps uses AI to help run any system; LLMOps is how you run a product built on foundation models.
2. One earlier spike hardly moves them, so the next problem is still seen.
3. When they are near in time and their services are connected.
4. Strangers can write into them, for example through a form or a web address.
5. The runbook policy in code, and a person for everything beyond it.
