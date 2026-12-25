# Lab: From ML engineering to AI engineering

**Goal:** Build the small toolkit that decides whether a model beats a baseline.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` and read the red lines. You should see Score: 0/7.
2. **You** open `compare.py` and read the `CASES` list: ten labelled messages.
3. **You** implement `accuracy(preds, labels)`: the fraction correct, `0.0` for empty input.
4. **You** implement `rules_baseline(text)`: `positive` if it contains a word from `POSITIVE`, else `negative` if it contains a word from `NEGATIVE`, else `neutral` (check positive first).
5. **You** implement `evaluate(predict, cases)`: run `predict` on each text and return its accuracy against the labels.
6. **You** implement `should_use_model(baseline_acc, model_acc, min_gain=0.05)`: `True` only when the model beats the baseline by **at least** `min_gain`. Beware float rounding: compare with `round(..., 6)`.
7. **Run** `python check.py` until it prints Score: 7/7.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
