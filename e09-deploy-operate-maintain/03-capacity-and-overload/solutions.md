# E09-03 solutions: Capacity, rate limits and overload

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`capacity.py`** (also in [solution/capacity.py](solution/capacity.py))

```python
"""Capacity, limits, admission and retries. Time and chance are arguments, so everything can be tested."""
import math


def in_progress(rate, seconds):
    return rate * seconds


def copies_needed(rate, seconds, per_copy, target=0.7):
    return max(1, math.ceil(round(in_progress(rate, seconds) / (per_copy * target), 6)))


class TokenBucket:
    def __init__(self, rate, burst):
        self.rate, self.burst = rate, burst
        self.level, self.last = burst, 0.0

    def allow(self, now, cost=1):
        if now > self.last:
            self.level = min(self.burst, self.level + (now - self.last) * self.rate)
            self.last = now
        if cost > self.level:
            return False
        self.level -= cost
        return True


class FairLimiter:
    def __init__(self, rate, burst):
        self.rate, self.burst, self.buckets = rate, burst, {}

    def allow(self, customer, now, cost=1):
        bucket = self.buckets.setdefault(customer, TokenBucket(self.rate, self.burst))
        return bucket.allow(now, cost)


def admit(waiting, per_second, max_wait):
    return per_second > 0 and (waiting + 1) / per_second <= max_wait


def retry_delay(attempt, chance, base=1.0, cap=30.0, retry_after=0.0):
    return max(retry_after, chance * min(cap, base * 2 ** attempt))


def calls_per_request(fail, retries):
    return sum(fail ** i for i in range(retries + 1))
```

## Exercise notes

- **Exercise 1.** Use a measured average duration, not a guess, and the busiest hour, not the daily average. If you have no logs, say so: the number is then an assumption.
- **Exercise 2.** 1.111, 1.875, 3.439 and 4 calls. At 0.1 a retry nearly always rescues the request. Near 1.0 it only adds load: the provider is down, and waiting or falling back (E08-01) is the better move.
- **Exercise 3.** Without jitter all 1,000 arrive in the same 0.1 seconds. With delays spread evenly over one second, between 100 and 130 do.
- **Exercise 4.** Keep a failure counter and the time it opened. Closed: calls pass and a success resets the counter. Open: refuse. After 30 seconds: one trial; success closes it, failure opens it again. Pass `now` in, as in the lab.
- **Exercise 5.** Let every step be one second. Accepting everything, the queue grows by 1 per second; once it holds more than 40 requests, everyone who is served has waited more than 10 seconds, so after that nearly nobody gets an answer in time. With `admit`, the queue stops at about 40: 4 of 5 users are served in time and 1 of 5 is told at once.

**Challenge.** A good plan refuses background work first, keeps a place for people who are already in the middle of something, and was tried with a fake model at twice the expected peak.

## Quiz answers

1. Average requests in progress = average arrival rate x average time each one takes.
2. Each request stays longer, so more are open at the same time.
3. Providers limit both, and one long request can cost as much as fifty short ones.
4. Otherwise all clients return at the same moment and cause the next failure.
5. In one layer only, with a limit on attempts and on total time.
