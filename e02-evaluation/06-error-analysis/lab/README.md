# Lab: Error analysis and validating a judge

**Goal:** Turn reviewed traces into a taxonomy, decide when to stop reading, and measure a judge honestly.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `erroranalysis.py`. A **review** is `{"id": ..., "failure": "type name"}`, with `None` as the failure when the trace passed.
3. **You** implement `taxonomy(reviews)`: a list of `(failure, count)` pairs, the most frequent first, ties by name; passes are not counted.
4. **You** implement `saturated(reviews, window=20)`: `True` if the last `window` reviews contain no failure type that was not already seen before them; `False` when there are `window` reviews or fewer.
5. **You** implement `confusion(judge, human)`: both are lists of booleans where `True` means **failure**; return a dict with `tp`, `fn`, `tn`, `fp`.
6. **You** implement `tpr_tnr(judge, human)`: a pair; each value is `None` if there is nothing to divide by.
7. **You** implement `corrected_rate(observed, tpr, tnr)`: the corrected failure rate, limited to the range 0 to 1; `None` if `tpr + tnr <= 1`.
8. **You** implement `trust_judge(judge, human, min_tpr=0.8, min_tnr=0.8, min_failures=20)`: return `(ok, reasons)`, where the reasons, in this order, are `too few labelled failures`, `misses failures` and `false alarms`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

The [live labs](../../../live/README.md) run code like this against a real model on your own computer or an API. This step is optional and is not checked. Never paste a real key into a lab file.
