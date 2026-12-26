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
