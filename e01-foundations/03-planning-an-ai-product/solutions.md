# E01-03 solutions: Planning an AI product

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`plan.py`** (also in [solution/plan.py](solution/plan.py))

```python
"""Turn measured results into a go/no-go decision."""


def failing_metrics(results, thresholds):
    bad = []
    for name, (direction, limit) in thresholds.items():
        if name not in results:
            bad.append(name)
        elif direction == "min" and results[name] < limit:
            bad.append(name)
        elif direction == "max" and results[name] > limit:
            bad.append(name)
    return sorted(bad)


def go_no_go(results, thresholds):
    return "no-go" if failing_metrics(results, thresholds) else "go"


def explain(results, thresholds):
    lines = []
    for name in failing_metrics(results, thresholds):
        direction, limit = thresholds[name]
        if name not in results:
            lines.append(f"{name}: not measured")
        else:
            sign = "<" if direction == "min" else ">"
            lines.append(f"{name}: {results[name]} {sign} {limit} ({direction})")
    return lines or ["all thresholds met"]
```

**`BRIEF.md`** (also in [solution/BRIEF.md](solution/BRIEF.md))

```markdown
# Product brief

## Use case
A support agent asks a question about refund rules and gets the policy paragraph with its source in under 3 seconds.

## Success metrics
- correct: share of 100 test questions answered correctly, at least 0.85
- cites_source: share of answers that name a policy section, at least 0.95
- p95_latency_ms: 95th percentile response time, at most 3000

## Failure budget
Answers go to staff, not customers, so up to about 1 wrong answer in 7 (the 0.85 threshold) is tolerable at launch. A wrong refund amount must never be shown without a source.

## Human fallback
If no policy section is found, the tool says so and the agent asks a teammate.

## Build, buy or skip
Build around a hosted model: the policy changes monthly, and no ready product cites our own documents.
```

## Exercise notes

- **Exercise 1.** Include direction and limit for each.
- **Exercise 2.** For example set cites to 0.9 against a 0.95 limit.
- **Exercise 3.** Check severity first and refuse to waive 'safety' failures even if everything else passes.
- **Exercise 4.** A product with 0.99, 0.99 and 0.40 averages to 0.79 and looks fine.
- **Exercise 5.** Medical: near-zero tolerated failures, human review; legal: citations and review; jokes: loose, but filter harmful output.

**Challenge.** Typical loopholes: a latency metric measured on cached questions only; correctness measured by the same model that wrote the answer.

## Quiz answers

1. A measured number with a threshold, on examples.
2. How often and how badly a failure is acceptable.
3. No-go (or a deliberate, written waiver).
4. Latency and cost are lower-is-better; a higher-only rule would approve slow products.
5. Buy a ready product, or skip the model.
