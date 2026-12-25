# E08-04 solutions: The iteration loop

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`loop.py`** (also in [solution/loop.py](solution/loop.py))

```python
"""The iteration loop: triage, gate, changelog, drift."""


def triage(failures):
    out = {}
    for f in failures:
        row = out.setdefault(f["tag"], {"count": 0, "impact": 0})
        row["count"] += 1
        row["impact"] += f["impact"]
    return out


def prioritise(failures):
    t = triage(failures)
    return sorted(t, key=lambda tag: (-t[tag]["impact"], tag))


def release_gate(metrics, thresholds, waivers=()):
    reasons, ok = [], True
    for name in sorted(thresholds):
        direction, limit = thresholds[name]
        if name not in metrics:
            failed, text = True, f"{name}: not measured"
        else:
            v = metrics[name]
            failed = v < limit if direction == "min" else v > limit
            text = f"{name}: failed"
        if failed:
            if name in waivers:
                reasons.append(f"waived: {name}")
            else:
                reasons.append(text)
                ok = False
    return ok, reasons


def changelog_entry(version, changes, metrics):
    lines = [f"## {version}"] + [f"- {c}" for c in changes]
    lines.append("metrics: " + ", ".join(f"{k}={metrics[k]}" for k in sorted(metrics)))
    return "\n".join(lines)


def drift_alert(history, window=3, drop=0.05):
    if len(history) < 2 * window:
        return False
    recent = sum(history[-window:]) / window
    before = sum(history[-2 * window:-window]) / window
    return round(before - recent, 6) > drop
```

## Exercise notes

- **Exercise 1.** Include one theme with many low-impact failures and one with few severe ones.
- **Exercise 2.** A waiver changes the verdict but stays visible in the reasons.
- **Exercise 3.** Check `name == 'safety'` before honouring waivers.
- **Exercise 4.** Render each output as a section with bullet points.
- **Exercise 5.** Compare scores on a fixed golden set (stable inputs) with scores on live samples (changing inputs); only the first isolates quality change.

**Challenge.** A good checklist makes the gate non-negotiable except through a written, named waiver.

## Quiz answers

1. By total impact, not by the latest report.
2. A recorded decision to release despite a failed metric.
3. So results are attributable.
4. Recent scores with earlier scores.
5. To tie metrics to what shipped.
