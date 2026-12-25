# E02-05 solutions: Evaluating a whole application

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 7/7). Compare with your own: yours may differ and still pass.

**`gate.py`** (also in [solution/gate.py](solution/gate.py))

```python
"""Slice scores and a regression gate."""


def overall(results):
    return sum(r["ok"] for r in results) / len(results) if results else 0.0


def slice_scores(results):
    groups = {}
    for r in results:
        groups.setdefault(r["slice"], []).append(r["ok"])
    return {s: sum(v) / len(v) for s, v in groups.items()}


def thin_slices(results, minimum):
    counts = {}
    for r in results:
        counts[r["slice"]] = counts.get(r["slice"], 0) + 1
    return sorted(s for s, n in counts.items() if n < minimum)


def regression_gate(baseline, candidate, max_drop=0.02, max_slice_drop=0.05):
    reasons = []
    drop = round(overall(baseline) - overall(candidate), 6)
    if drop > max_drop:
        reasons.append(f"overall dropped {drop}")
    base, cand = slice_scores(baseline), slice_scores(candidate)
    for s in sorted(base):
        if s not in cand:
            reasons.append(f"slice {s} missing")
            continue
        d = round(base[s] - cand[s], 6)
        if d > max_slice_drop:
            reasons.append(f"slice {s} dropped {d}")
    return (not reasons, reasons)
```

## Exercise notes

- **Exercise 1.** For example a refunds drop of 0.15 gives `(False, ['slice refunds dropped 0.15'])`.
- **Exercise 2.** Raising the limit above the drop lets the same candidate through.
- **Exercise 3.** Skip thin slices in the loop but list them in a separate field.
- **Exercise 4.** One heading per outcome, a bullet per reason.
- **Exercise 5.** Key the cache on (prompt, model version, settings); the call count drops to the number of changed cases.

**Challenge.** A good rule names slices by business risk, ties limits to the failure budget in the brief, and requires a named person and a written reason for a waiver.

## Quiz answers

1. Harm hidden by the overall average.
2. One with too few cases to trust.
3. So people know what to fix or accept.
4. A person, in writing.
5. The candidate and the baseline (current release).
