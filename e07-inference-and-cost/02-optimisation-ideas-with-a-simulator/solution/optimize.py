"""Simplified inference-optimisation formulas (teaching models, not benchmarks)."""


def quantized_gb(params, bits):
    return params * bits / 8 / 1e9


def kv_cache_bytes(layers, kv_heads, head_dim, seq_len, batch, bytes_per=2):
    return 2 * layers * kv_heads * head_dim * seq_len * batch * bytes_per


def batched_throughput(single_tps, batch, efficiency=0.7):
    return single_tps * (1 + (batch - 1) * efficiency)


def batch_latency_ms(base_ms, batch, slowdown=0.05):
    return base_ms * (1 + slowdown * (batch - 1))


def speculative_tokens_per_step(accept, k):
    if accept == 1:
        return k + 1
    return (1 - accept ** (k + 1)) / (1 - accept)


def best_batch(single_tps, base_ms, max_latency_ms, candidates, efficiency=0.7, slowdown=0.05):
    ok = [b for b in candidates if batch_latency_ms(base_ms, b, slowdown) <= max_latency_ms]
    if not ok:
        return None
    return max(ok, key=lambda b: batched_throughput(single_tps, b, efficiency))
