"""Latency and throughput arithmetic."""
import math


def percentile(values, p):
    if not values or not 0 < p <= 100:
        raise ValueError("need values and 0 < p <= 100")
    ordered = sorted(values)
    rank = math.ceil(p * len(ordered) / 100)  # p / 100 * n can round up: 0.55 * 100 is 55.00000000000001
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
