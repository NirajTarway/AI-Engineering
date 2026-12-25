# Lab: Optimisation ideas, with a simulator

**Goal:** Compute the memory and throughput formulas, and pick a batch size under a latency limit.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `optimize.py`.
3. **You** implement `quantized_gb(params, bits)`.
4. **You** implement `kv_cache_bytes(layers, kv_heads, head_dim, seq_len, batch, bytes_per=2)` as in the lesson.
5. **You** implement `batched_throughput(single_tps, batch, efficiency=0.7)` and `batch_latency_ms(base_ms, batch, slowdown=0.05)`.
6. **You** implement `speculative_tokens_per_step(accept, k)`; use `k + 1` when `accept == 1`.
7. **You** implement `best_batch(single_tps, base_ms, max_latency_ms, candidates, efficiency=0.7, slowdown=0.05)`: the candidate batch size with the highest throughput among those whose latency is at most `max_latency_ms`; `None` if none qualifies.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
