# Lab: SLOs, alerts and error budgets

**Goal:** Judge requests, compute the budget and the burn rate, and decide between page, ticket and silence.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `slo.py`. A request is `{"status", "ms", "abstained", "citations_ok"}`.
3. **You** implement `is_good(request, max_ms=3000)`: status is `"ok"`, `ms` is at most `max_ms`, and the request abstained or its citations are fine.
4. **You** implement `sli(requests, max_ms=3000)`: the share of good requests, or `None` without requests.
5. **You** implement `budget_left(slo, bad, total)`: 1 minus `bad / ((1 - slo) * total)`; `1.0` if `total` is 0. It may be negative. Raise `ValueError` unless `0 < slo < 1`. Round to 6 decimals.
6. **You** implement `burn_rate(slo, bad, total)`: the bad share divided by the allowed share; `0.0` without requests; the same `ValueError`; round to 6 decimals.
7. **You** implement `alert(burn)`: `burn` maps the windows `"5m"`, `"30m"`, `"1h"`, `"6h"`, `"3d"` to burn rates. Return `"page"` if `1h` and `5m` are both at least 14.4, or `6h` and `30m` both at least 6; else `"ticket"` if `3d` and `6h` are both at least 1; else `None`. A missing window counts as 0.
8. **You** implement `days_left(left, burn, period=30)`: days until the budget is empty at this speed: `0.0` if nothing is left, `None` if nothing is burning.
9. **You** implement `release_policy(left)`: `"freeze"` at 0 or below, `"careful"` below 0.25, else `"normal"`.
10. **You** implement `abstention_alarm(requests, usual, factor=3.0, min_n=50)`: `True` if at least `min_n` requests exist and the share that abstained is at least `factor` times `usual`.
11. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
