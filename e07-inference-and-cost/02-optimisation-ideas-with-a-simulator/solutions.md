# E07-02 solutions: Optimisation ideas, with a simulator

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`optimize.py`** (also in [solution/optimize.py](solution/optimize.py))

```python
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
```

## Exercise notes

- **Exercise 1.** 13e9 at 16, 8, 4 bits is 26, 13 and 6.5 GB.
- **Exercise 2.** The cache grows in proportion to the context: about 0.27, 1.07 and 4.29 GB (2,048, 8,192 and 32,768 tokens, batch 1).
- **Exercise 3.** 24e9 / 536,870,912 is about 44.7, so batch 45 exceeds 24 GB at 4k each.
- **Exercise 4.** Throughput keeps rising with batch; latency rises linearly: choose where latency meets the SLO.
- **Exercise 5.** With `a = 0` each step yields one token (no gain); a slow draft adds time per step that the formula ignores.

**Challenge.** Good answers measure real tokens per second, peak memory and quality on the golden set at each setting.

## Quiz answers

1. The bits per weight, so memory and speed (and possibly quality).
2. Longer context, bigger batch, more layers and heads.
3. Per-request latency for total throughput.
4. Several tokens per big-model step when drafts are accepted.
5. Real systems depend on hardware and software and must be measured.
