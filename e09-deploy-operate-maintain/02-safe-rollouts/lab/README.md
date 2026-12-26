# Lab: Safe rollouts: shadow, canary, rollback

**Goal:** Build the assignment, the shadow call, the verdict rule and the rollback choice.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `rollout.py`.
3. **You** implement `bucket(user_id, salt)`: the SHA-256 of `"<salt>:<user_id>"` as a number, modulo 100. (Python's own `hash()` changes from run to run, so it cannot be used.)
4. **You** implement `assign(user_id, percent, salt)`: `"new"` if the bucket is below `percent`, else `"old"`.
5. **You** implement `shadow(old, new, prompt, log)`: call `old(prompt)` and return its answer; also call `new(prompt)` and append `{"prompt", "old", "new", "same"}` to `log`. If `new` raises, log `"error: <ErrorType>"` as its answer and `same` as `False`. An error of `old` is not hidden.
6. **You** implement `canary_verdict(old, new, min_n=200, max_extra=0.02)`: `old` and `new` are `{"n", "bad"}`. The limit is the old rate plus `max_extra`. Return `"rollback"` if `new["bad"]` is above the limit times the larger of `new["n"]` and `min_n`; else `"wait"` if `new["n"]` is below `min_n`; else `"go"`. Without old requests return `"wait"`. Round before comparing.
7. **You** implement `next_stage(stages, current, verdict)`: `0` for `rollback`, `current` for `wait`, and for `go` the smallest stage above `current` (or `current` at the end).
8. **You** implement `rollback_target(history, current)`: `history` is a list of `{"id", "good"}`, oldest first; return the id of the latest good release before `current`, or `None`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
