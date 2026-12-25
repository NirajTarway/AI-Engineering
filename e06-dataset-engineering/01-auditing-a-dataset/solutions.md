# E06-01 solutions: Auditing a dataset

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`audit.py`** (also in [solution/audit.py](solution/audit.py))

```python
"""A first audit of a labelled text dataset."""
import statistics


def _norm(text):
    return " ".join(text.lower().split())


def empty_rows(rows):
    return [i for i, r in enumerate(rows) if not r["text"].strip()]


def duplicates(rows):
    seen, extra = set(), 0
    for r in rows:
        k = _norm(r["text"])
        if not k:
            continue
        if k in seen:
            extra += 1
        seen.add(k)
    return extra


def label_balance(rows):
    if not rows:
        return {}
    counts = {}
    for r in rows:
        counts[r["label"]] = counts.get(r["label"], 0) + 1
    return {k: v / len(rows) for k, v in counts.items()}


def length_outliers(rows, z=2.0):
    lengths = [len(r["text"]) for r in rows]
    if len(lengths) < 2:
        return []
    mean, sd = statistics.fmean(lengths), statistics.pstdev(lengths)
    if sd == 0:
        return []
    return [i for i, n in enumerate(lengths) if abs(n - mean) > z * sd]


def audit(rows):
    empty, dups = empty_rows(rows), duplicates(rows)
    bal, out = label_balance(rows), length_outliers(rows)
    issues = []
    if empty:
        issues.append("empty rows")
    if dups:
        issues.append("duplicates")
    if bal and min(bal.values()) < 0.1:
        issues.append("imbalanced labels")
    if out:
        issues.append("length outliers")
    return {"n": len(rows), "empty": len(empty), "duplicates": dups, "balance": bal, "outliers": out, "issues": issues}
```

## Exercise notes

- **Exercise 1.** Include at least one issue so the report is interesting.
- **Exercise 2.** A smaller `z` flags more rows.
- **Exercise 3.** Use a simple regex such as `\S+@\S+`.
- **Exercise 4.** Report them under a different key so existing counts do not change.
- **Exercise 5.** Check that kinds of input, languages and difficulty levels are all represented, and note what is missing.

**Challenge.** A good answer shows counts that fall to zero after cleaning, and notes one issue you chose to keep and why.

## Quiz answers

1. Numbers computed on bad data mislead.
2. Same text after normalising case and spaces.
3. Three copies are one example plus two redundant ones.
4. Below 10% of rows.
5. No; they need a human decision.
