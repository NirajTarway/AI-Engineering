# Lab: Evaluating a finetuned model

**Goal:** Build the comparison functions and the verdict rule.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `ft_eval.py`.
3. **You** implement `pass_rate(results)` for a list of booleans (`0.0` if empty).
4. **You** implement `improvement(base, tuned)` and `forgetting(base_general, tuned_general)` and `overfit_gap(train_rate, val_rate)` as described in the lesson.
5. **You** implement `verdict(base_task, tuned_task, base_general, tuned_general, min_gain=0.05, max_forgetting=0.02)` returning `adopt`, `investigate` or `reject`; round the differences to 6 decimals before comparing, so a gain of exactly `min_gain` counts.
6. **You** implement `breakeven_requests(training_cost, saving_per_request)`: `ceil(training_cost / saving_per_request)`; `None` if the saving is zero or negative.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
