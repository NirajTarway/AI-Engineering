"""Latency and throughput arithmetic."""
import math


def percentile(values, p):
    raise NotImplementedError("nearest-rank percentile; ValueError on bad input")


def summarize_latencies(ms):
    raise NotImplementedError("p50, p95, p99, mean, max")


def tokens_per_second(output_tokens, total_ms, ttft_ms=0):
    raise NotImplementedError("tokens / seconds of decoding")


def request_latency(ttft_ms, tokens, per_token_ms):
    raise NotImplementedError("ttft + tokens * per_token_ms")


def throughput(requests, seconds):
    raise NotImplementedError("requests per second")


def meets_slo(ms, p, limit):
    raise NotImplementedError("percentile at or under limit")
