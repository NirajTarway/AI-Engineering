# E07-01 solutions: Measuring latency and throughput

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`latency.py`** (also in [solution/latency.py](solution/latency.py))

```python
"""Latency and throughput arithmetic."""
import math


def percentile(values, p):
    if not values or not 0 < p <= 100:
        raise ValueError("need values and 0 < p <= 100")
    ordered = sorted(values)
    rank = math.ceil(p / 100 * len(ordered))
    return ordered[rank - 1]


def summarize_latencies(ms):
    return {"p50": percentile(ms, 50), "p95": percentile(ms, 95), "p99": percentile(ms, 99),
            "mean": sum(ms) / len(ms), "max": max(ms)}


def tokens_per_second(output_tokens, total_ms, ttft_ms=0):
    if total_ms <= ttft_ms:
        raise ValueError("total time must exceed time to first token")
    return output_tokens / ((total_ms - ttft_ms) / 1000)


def request_latency(ttft_ms, tokens, per_token_ms):
    return ttft_ms + tokens * per_token_ms


def throughput(requests, seconds):
    return requests / seconds


def meets_slo(ms, p, limit):
    return percentile(ms, p) <= limit
```

## Exercise notes

- **Exercise 1.** Percentiles are always values from the list.
- **Exercise 2.** One slow outlier barely moves the median but moves p99 and the mean.
- **Exercise 3.** Cached answers are usually fast, so a mixed number overstates the typical uncached experience.
- **Exercise 4.** `FakeModel.complete` returns `latency_ms`; collect it from many calls.
- **Exercise 5.** With 100 samples p99 is determined by the single slowest request; one outlier changes it completely.

**Challenge.** Good SLOs are measured at the user's edge, name a percentile and a window, and say who is paged when they fail.

## Quiz answers

1. It hides the slow tail.
2. Time from request to the first token.
3. Output tokens divided by the seconds after the first token.
4. A target such as 'p95 under 3 seconds'.
5. It would make the typical case look faster than it is.
