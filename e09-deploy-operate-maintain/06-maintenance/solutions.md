# E09-06 solutions: Maintenance: models retire, documents change

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`maintenance.py`** (also in [solution/maintenance.py](solution/maintenance.py))

```python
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
```

## Exercise notes

- **Exercise 1.** The judge model is easy to forget: when it changes, your scores change although the product did not (E02-03). The honest entry "not found" is a task: ask the provider.
- **Exercise 2.** For example, old passes a and b, new passes a and c, and b is a must-pass case. Equal scores, one fixed, one broken, verdict `hold`.
- **Exercise 3.** The second plan has one id in each list. If you renamed a file, you see an add and a delete: the plan knows ids, not intentions.
- **Exercise 4.** Compute `len(plan["delete"]) / len(index)` and raise unless a `confirmed_by` name is given. Test 1 of 10 deleted (passes) and 3 of 10 (refused, then accepted with a name).
- **Exercise 5.** 1: build the second index with the new model, old one still serving. 2: check that both contain the same document ids. 3: compare recall on the golden questions (E04-02). 4: shadow, then canary (E09-02). 5: switch everyone, and keep the old index in sync for two weeks. 6: remove it. New documents must go into **both** indexes from step 1 to step 6.

**Challenge.** A good calendar has fewer tasks than you would like, each with one name and visible evidence (a date, a report, a restored file).

## Quiz answers

1. After it, your calls fail; evaluation and rollout need weeks before that.
2. Equal averages can hide cases that were right and are now wrong.
3. Deleting what is no longer in the source.
4. Vectors from different models cannot be compared with each other.
5. Only by restoring it and checking the result.
