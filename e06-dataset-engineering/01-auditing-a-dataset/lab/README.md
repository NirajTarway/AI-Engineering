# Lab: Auditing a dataset

**Goal:** Write the dataset auditor.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `audit.py`.
3. **You** implement `empty_rows(rows)`: the indices of rows whose text is empty or only whitespace.
4. **You** implement `duplicates(rows)`: the number of **extra** copies (rows whose normalised text appeared earlier; ignore empty rows).
5. **You** implement `label_balance(rows)`: a dict of label to share (shares sum to 1; empty dict for no rows).
6. **You** implement `length_outliers(rows, z=2.0)`: indices of rows whose text length differs from the mean by more than `z` population standard deviations (none if the deviation is 0).
7. **You** implement `audit(rows)`: a dict with `n`, `empty` (count), `duplicates`, `balance`, `outliers` (indices) and `issues`, a list in this order including only the ones that apply: `empty rows`, `duplicates`, `imbalanced labels` (a share below `0.1`), `length outliers`.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
