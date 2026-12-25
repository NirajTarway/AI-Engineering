# E02-06 solutions: Error analysis and validating a judge

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`erroranalysis.py`** (also in [solution/erroranalysis.py](solution/erroranalysis.py))

```python
"""Error analysis: from reviewed traces to a judge you can trust. True always means FAILURE."""
from collections import Counter


def taxonomy(reviews):
    counts = Counter(r["failure"] for r in reviews if r["failure"] is not None)
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def saturated(reviews, window=20):
    if len(reviews) <= window:
        return False
    before = {r["failure"] for r in reviews[:-window]} | {None}
    return all(r["failure"] in before for r in reviews[-window:])


def confusion(judge, human):
    pairs = list(zip(judge, human))
    return {"tp": sum(j and h for j, h in pairs), "fn": sum(h and not j for j, h in pairs),
            "tn": sum(not j and not h for j, h in pairs), "fp": sum(j and not h for j, h in pairs)}


def tpr_tnr(judge, human):
    c = confusion(judge, human)
    failures, passes = c["tp"] + c["fn"], c["tn"] + c["fp"]
    return (c["tp"] / failures if failures else None, c["tn"] / passes if passes else None)


def corrected_rate(observed, tpr, tnr):
    if tpr + tnr <= 1:
        return None  # no better than guessing: nothing to correct with
    return min(1.0, max(0.0, (observed + tnr - 1) / (tpr + tnr - 1)))


def trust_judge(judge, human, min_tpr=0.8, min_tnr=0.8, min_failures=20):
    tpr, tnr = tpr_tnr(judge, human)
    reasons = []
    if sum(human) < min_failures:
        reasons.append("too few labelled failures")
    if tpr is None or tpr < min_tpr:
        reasons.append("misses failures")
    if tnr is None or tnr < min_tnr:
        reasons.append("false alarms")
    return not reasons, reasons
```

## Exercise notes

- **Exercise 1.** TPR 1.0 and TNR 0.0: it catches every failure by accusing everyone. TPR + TNR is 1, so its counts carry no information.
- **Exercise 2.** Good questions name something visible in the trace, for example "Does the answer mention that sale items cannot be returned?"
- **Exercise 3.** Fifteen traces rarely reach saturation. Saying so is the right answer.
- **Exercise 4.** 18 of 20 is 0.90 and 14 of 20 is 0.70: a 20-point range from four traces. With 100 failures the same four traces move it by 4 points.
- **Exercise 5.** Resample whole traces (judge and human labels together). Skip resamples where the function returns `None`, and report how many you skipped.

**Challenge.** Strong plans take traces from several user groups and lengths, include random ones as well as complaints, name a reader who knows the subject, and start with a cheap rule-based check before a judge.

## Quiz answers

1. Open coding writes free notes on each trace; axial coding groups the notes into named types.
2. When a batch of new traces brings no new failure types.
3. If failures are rare, always saying "pass" agrees most of the time and catches nothing.
4. Of the real failures, the share the judge catches.
5. When TPR + TNR is 1 or less.
