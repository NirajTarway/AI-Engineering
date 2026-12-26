# Lab: Maintenance: models retire, documents change

**Goal:** Build five small tools: retirement plan, model comparison, index sync, coverage gaps and a calendar.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `maintenance.py`. Dates are `datetime.date` objects; `today` is always passed in.
3. **You** implement `retirement_plan(models, today, lead_days=60)`: `models` maps a name to its end date or `None`. Return `(name, days_left, state)` for every model with at most `lead_days` left, the most urgent first (ties by name); `state` is `"overdue"` if 0 or fewer days are left, else `"start now"`.
4. **You** implement `compare_runs(old, new, must_pass=())`: `old` and `new` map a case id to `True` or `False`. Return `{"fixed", "broken", "verdict"}` with sorted lists. A case that is missing in `new` counts as failed. The verdict is `"hold"` if a must-pass case does not pass with `new` or if more are broken than fixed; `"review"` if any is broken; else `"go"`.
5. **You** implement `sync_plan(source, index)`: `source` maps a document id to its text, `index` maps an id to a stored fingerprint. Use the given `fingerprint`. Return `{"add", "update", "delete"}` with sorted ids. Raise `ValueError` if `source` is empty and `index` is not: that is far more often a broken loader than a real wish to delete everything.
6. **You** implement `coverage_gaps(golden_tags, live_tags, min_share=0.05, min_cases=3)`: the sorted tags with at least `min_share` of the live questions and fewer than `min_cases` golden cases.
7. **You** implement `overdue(tasks, today)`: `tasks` maps a name to `(every_days, last_done)`, where `last_done` may be `None`. Return the names that are due (the interval has passed) or were never done: never done first, then the longest overdue; ties by name.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
