# Lab: What parameter-efficient finetuning costs and saves

**Goal:** Calculate parameter counts and memory for full finetuning and LoRA.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `peft.py`.
3. **You** implement `full_params(d_in, d_out)` and `lora_params(d_in, d_out, r)`.
4. **You** implement `trainable_fraction(d_in, d_out, r)`: LoRA parameters divided by full parameters.
5. **You** implement `model_lora_params(shapes, r)`: the sum over a list of `(d_in, d_out)` matrices.
6. **You** implement `weights_gb(params, bytes_per_param)`: `params * bytes_per_param / 1e9`.
7. **You** implement `training_gb(params, trainable, bytes_per_param=2, state_bytes=12)`: weights memory plus `trainable * state_bytes / 1e9`.
8. **You** implement `max_rank_for_budget(d_in, d_out, budget_params)`: the largest rank whose `lora_params` is at most the budget (`0` if even rank 1 is too big).
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
