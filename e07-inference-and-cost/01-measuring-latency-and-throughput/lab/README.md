# Lab: Measuring latency and throughput

**Goal:** Compute latency percentiles, decode speed and SLO checks.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `latency.py`.
3. **You** implement `percentile(values, p)`: nearest-rank percentile (see the lesson; compute `p * n / 100`, multiplying first, because `55 / 100 * 100` is slightly more than 55 in Python); raise `ValueError` for no values or `p` outside `(0, 100]`.
4. **You** implement `summarize_latencies(ms)`: a dict with `p50`, `p95`, `p99`, `mean` and `max`.
5. **You** implement `tokens_per_second(output_tokens, total_ms, ttft_ms=0)`; raise `ValueError` if `total_ms <= ttft_ms`.
6. **You** implement `request_latency(ttft_ms, tokens, per_token_ms)`.
7. **You** implement `throughput(requests, seconds)` and `meets_slo(ms, p, limit)`: `True` if the percentile is at or under `limit`.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
