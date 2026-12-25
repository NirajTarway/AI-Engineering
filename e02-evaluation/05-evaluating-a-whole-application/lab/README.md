# Lab: Evaluating a whole application

**Goal:** Build slice scores and a regression gate that explains itself.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/7).
2. **You** open `gate.py`. A result is `{"slice": name, "ok": bool}`.
3. **You** implement `overall(results)`: the pass rate (`0.0` if empty).
4. **You** implement `slice_scores(results)`: a dict of slice to pass rate.
5. **You** implement `thin_slices(results, minimum)`: the sorted slices with fewer than `minimum` results.
6. **You** implement `regression_gate(baseline, candidate, max_drop=0.02, max_slice_drop=0.05)` returning `(ok, reasons)`: add the reason `overall dropped X` if the overall drop is **greater than** `max_drop`; `slice S dropped X` for each slice (sorted) whose drop is greater than `max_slice_drop`; `slice S missing` for a baseline slice absent from the candidate. `ok` is `True` only with no reasons. Compare with rounding to 6 decimals.
7. **Run** `python check.py` until 7/7.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
