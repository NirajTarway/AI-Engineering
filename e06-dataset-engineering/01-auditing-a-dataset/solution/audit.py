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
