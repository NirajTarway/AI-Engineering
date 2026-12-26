# Lab: Capacity, rate limits and overload

**Goal:** Compute capacity, build a token bucket with fair shares, and write admission and retry rules.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `capacity.py`. No function reads a clock or a random number: time and chance are passed in, so that you can test them.
3. **You** implement `in_progress(rate, seconds)` and `copies_needed(rate, seconds, per_copy, target=0.7)`: in progress divided by `per_copy * target`, rounded up, at least 1. Round the quotient to 6 decimals before rounding up.
4. **You** implement `TokenBucket(rate, burst)`: it starts full at time 0. `allow(now, cost=1)` first adds `rate` for each second since the last call (never above `burst`), then takes `cost` and returns `True`, or takes nothing and returns `False`. If `now` is earlier than the last call, add nothing.
5. **You** implement `FairLimiter(rate, burst)`: `allow(customer, now, cost=1)` with one bucket per customer.
6. **You** implement `admit(waiting, per_second, max_wait)`: `True` if `(waiting + 1) / per_second` is at most `max_wait`; `False` if nothing is being finished.
7. **You** implement `retry_delay(attempt, chance, base=1.0, cap=30.0, retry_after=0.0)`: `chance` (0 to 1) times the smaller of `cap` and `base * 2**attempt`, but never less than `retry_after` (the time the provider asked for). Attempts count from 0.
8. **You** implement `calls_per_request(fail, retries)`: the sum of `fail**i` for `i` from 0 to `retries`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
