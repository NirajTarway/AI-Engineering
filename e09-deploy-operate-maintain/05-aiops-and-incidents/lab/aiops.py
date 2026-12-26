"""A small AIOps pipeline: statistics find and group, a model may explain, a policy decides."""
import re
from statistics import median


def anomalies(values, window=12, k=5.0, floor=1.0):
    raise NotImplementedError("indexes that are far from the median of the window before them")


def connected(a, b, deps):
    raise NotImplementedError("the same service, or one needs the other directly")


def group_alerts(alerts, deps, gap=300):
    raise NotImplementedError("near in time AND connected; an alert that fits two groups merges them")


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
    raise NotImplementedError("services of the group that need no other service of the group")


def grounded(summary, ids):
    raise NotImplementedError("at least one citation, and only known ids")


def decide(proposal, runbook):
    raise NotImplementedError("'run', 'ask' or 'deny'; the model's text has no say here")
