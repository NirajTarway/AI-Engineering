"""Routine work that keeps an AI product true."""
import hashlib
from collections import Counter


def fingerprint(text):
    """Given: a short fingerprint of a document's text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def retirement_plan(models, today, lead_days=60):
    left = sorted(((end - today).days, name) for name, end in models.items() if end)
    return [(name, days, "overdue" if days <= 0 else "start now") for days, name in left if days <= lead_days]


def compare_runs(old, new, must_pass=()):
    cases = set(old) | set(new)
    fixed = sorted(c for c in cases if new.get(c) and not old.get(c))
    broken = sorted(c for c in cases if old.get(c) and not new.get(c))
    if not all(new.get(c) for c in must_pass) or len(broken) > len(fixed):
        verdict = "hold"
    else:
        verdict = "review" if broken else "go"
    return {"fixed": fixed, "broken": broken, "verdict": verdict}


def sync_plan(source, index):
    if index and not source:
        raise ValueError("the source is empty: check the loader before deleting the whole index")
    return {
        "add": sorted(source.keys() - index.keys()),
        "update": sorted(d for d in source.keys() & index.keys() if fingerprint(source[d]) != index[d]),
        "delete": sorted(index.keys() - source.keys()),
    }


def coverage_gaps(golden_tags, live_tags, min_share=0.05, min_cases=3):
    golden, live = Counter(golden_tags), Counter(live_tags)
    return sorted(t for t, n in live.items() if n >= min_share * len(live_tags) and golden[t] < min_cases)


def overdue(tasks, today):
    rows = []
    for name, (every, last) in tasks.items():
        late = float("inf") if last is None else (today - last).days - every
        if late >= 0:
            rows.append((-late, name))
    return [name for _, name in sorted(rows)]
