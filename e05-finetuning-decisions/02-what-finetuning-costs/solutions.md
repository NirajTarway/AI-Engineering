# E05-02 solutions: What parameter-efficient finetuning costs and saves

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`peft.py`** (also in [solution/peft.py](solution/peft.py))

```python
"""Parameter and memory arithmetic for finetuning (teaching estimates)."""


def full_params(d_in, d_out):
    return d_in * d_out


def lora_params(d_in, d_out, r):
    return r * (d_in + d_out)


def trainable_fraction(d_in, d_out, r):
    return lora_params(d_in, d_out, r) / full_params(d_in, d_out)


def model_lora_params(shapes, r):
    return sum(lora_params(i, o, r) for i, o in shapes)


def weights_gb(params, bytes_per_param):
    return params * bytes_per_param / 1e9


def training_gb(params, trainable, bytes_per_param=2, state_bytes=12):
    return weights_gb(params, bytes_per_param) + trainable * state_bytes / 1e9


def max_rank_for_budget(d_in, d_out, budget_params):
    return budget_params // (d_in + d_out)
```

## Exercise notes

- **Exercise 1.** Fractions are 0.049%, 0.195%, 0.78% and 3.1%: they scale linearly with rank.
- **Exercise 2.** 70e9 at 2, 1 and 0.5 bytes is 140, 70 and 35 GB.
- **Exercise 3.** 32 * 4 * 16 * 8192 = 16,777,216 parameters.
- **Exercise 4.** It ignores activations (which depend on batch size and sequence length) and the cost of data loading, mixed precision copies and fragmentation.
- **Exercise 5.** With about 20 to 50 GB you can hold 14 GB of weights plus small adapters but not 98 GB of full training state; you still pay for data preparation, evaluation and serving.

**Challenge.** Good answers also mention serving: several adapters can share one base model, which changes the cost of many specialised models.

## Quiz answers

1. r * (d_in + d_out).
2. Only the adapter needs gradients and optimiser state.
3. About 14 GB of weights.
4. No, they adjust behaviour; facts belong in retrieval.
5. Activations and other overheads.
