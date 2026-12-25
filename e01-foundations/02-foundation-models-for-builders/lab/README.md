# Lab: Foundation models for builders

**Goal:** Keep prompts inside a window, and see temperature reshape probabilities.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/7).
2. **You** open `window.py`.
3. **You** implement `fits(parts, window, reserve)`: `True` if the token count of all parts plus `reserve` is at most `window`. Use `count_tokens` from `fakellm`.
4. **You** implement `truncate_to_budget(text, budget)`: drop words from the **end** until `count_tokens` of the rest is within `budget`.
5. **You** implement `softmax_with_temperature(scores, t)`: probabilities that sum to 1, using `exp(s / t)`. Raise `ValueError` if `t <= 0`. Subtract the max score first, for stability.
6. **You** implement `pick(scores, t)`: the index with the highest probability.
7. **Run** `python check.py` until 7/7.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
