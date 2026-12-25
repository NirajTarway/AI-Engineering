# E05-04 solutions: Evaluating a finetuned model

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`ft_eval.py`** (also in [solution/ft_eval.py](solution/ft_eval.py))

```python
"""Judge a finetuned model against its baseline."""
import math


def pass_rate(results):
    return sum(results) / len(results) if results else 0.0


def improvement(base, tuned):
    return tuned - base


def forgetting(base_general, tuned_general):
    return base_general - tuned_general


def overfit_gap(train_rate, val_rate):
    return train_rate - val_rate


def verdict(base_task, tuned_task, base_general, tuned_general, min_gain=0.05, max_forgetting=0.02):
    gain = round(improvement(base_task, tuned_task), 6)
    lost = round(forgetting(base_general, tuned_general), 6)
    if gain < min_gain:
        return "reject"
    return "adopt" if lost <= max_forgetting else "investigate"


def breakeven_requests(training_cost, saving_per_request):
    if saving_per_request <= 0:
        return None
    return math.ceil(training_cost / saving_per_request)
```

## Exercise notes

- **Exercise 1.** Pick examples to show adopt, investigate and reject.
- **Exercise 2.** 400 cost and 0.002 saving give 200,000; 10 and 3 give 4.
- **Exercise 3.** Combine the verdict with `sign_test_p(wins_tuned, wins_base) < 0.05`.
- **Exercise 4.** Return `investigate` when `overfit_gap > max_gap` even with a good gain.
- **Exercise 5.** Include one case per other feature plus a few safety and format cases.

**Challenge.** A good memo fixes the thresholds before the experiment and lists what you will do for each verdict.

## Quiz answers

1. A drop in general ability after finetuning.
2. It shows memorisation, not generalisation.
3. Your best prompt, not an unprompted model.
4. A task gain with too much forgetting: find out why before adopting.
5. The number of requests at which savings cover the training cost.
