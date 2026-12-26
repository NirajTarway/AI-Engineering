# E10-08 solutions: Fine-tune with LoRA and serve it

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`lora.py`** (also in [solution/lora.py](solution/lora.py))

```python
"""The parts of a LoRA fine-tuning run that go wrong most often."""
import hashlib
import math

import torch
from peft import LoraConfig, get_peft_model
from torch import nn


class LoRALinear(nn.Module):
    """A frozen linear layer plus a small trainable correction: y = base(x) + scale * B(A(x))."""

    def __init__(self, base, rank=8, alpha=16):
        """Freeze `base`. Create the parameters
        `A` with shape (rank, in_features), filled by nn.init.kaiming_uniform_(A, a=math.sqrt(5)), and
        `B` with shape (out_features, rank), filled with ZEROS: before training, the layer gives
        exactly the answers of the original. The scale is alpha / rank."""
        super().__init__()
        self.base = base
        for p in base.parameters():
            p.requires_grad = False
        self.A = nn.Parameter(torch.empty(rank, base.in_features))
        nn.init.kaiming_uniform_(self.A, a=math.sqrt(5))
        self.B = nn.Parameter(torch.zeros(base.out_features, rank))
        self.scale = alpha / rank

    def forward(self, x):
        """base(x) plus the scaled correction."""
        return self.base(x) + self.scale * (x @ self.A.T @ self.B.T)

    def merged(self):
        """A NEW plain nn.Linear with the correction added to a copy of the weights: the same answers,
        one matrix, no extra work. The original layer stays as it is."""
        layer = nn.Linear(self.base.in_features, self.base.out_features, bias=self.base.bias is not None)
        with torch.no_grad():
            layer.weight.copy_(self.base.weight + self.scale * self.B @ self.A)
            if self.base.bias is not None:
                layer.bias.copy_(self.base.bias)
        return layer


def count_parameters(model):
    """(trainable, all) as two whole numbers."""
    return (sum(p.numel() for p in model.parameters() if p.requires_grad), sum(p.numel() for p in model.parameters()))


def add_lora(model, rank=8, targets=("q_proj", "v_proj")):
    """The same with the PEFT library: get_peft_model with a LoraConfig (r, lora_alpha = 2 * rank,
    target_modules, task_type "CAUSAL_LM")."""
    return get_peft_model(model, LoraConfig(r=rank, lora_alpha=2 * rank, target_modules=list(targets), task_type="CAUSAL_LM"))


def build_example(prompt_ids, answer_ids, eos_id):
    """One training example as {"input_ids", "labels"}: prompt + answer + eos.

    In `labels` every token of the prompt is -100, which the loss ignores: the model must learn to
    answer, not to write the question. The eos token IS learned, or the model never stops."""
    answer = list(answer_ids) + [eos_id]
    return {"input_ids": list(prompt_ids) + answer, "labels": [-100] * len(prompt_ids) + answer}


def split(examples, test_share=0.2):
    """Split {"text", "label"} examples into (train, test) without leaks.

    Two texts that differ only in upper and lower case or in spaces are the same text and must land
    on the same side. Decide by a hash of the cleaned text, not by chance: the first 8 hex digits
    of its SHA-256 as a number, modulo 100, is below test_share * 100 -> test. New data then never
    moves an old example to the other side."""
    train, test = [], []
    for example in examples:
        clean = " ".join(example["text"].lower().split())
        place = int(hashlib.sha256(clean.encode("utf-8")).hexdigest()[:8], 16) % 100
        (test if place < test_share * 100 else train).append(example)
    return train, test


def decide(before, after, min_gain=0.05, max_loss=0.02):
    """Compare two models. `before` and `after` are {"task": accuracy, "other": accuracy} on held-out
    data; "other" is everything else the product asks of the model.

    "keep the old model" if the task gains less than min_gain, "damaged" if "other" lost more than
    max_loss (check this first), else "use the new model". Round differences to 6 decimals."""
    if round(before["other"] - after["other"], 6) > max_loss:
        return "damaged"
    if round(after["task"] - before["task"], 6) < min_gain:
        return "keep the old model"
    return "use the new model"
```

## Exercise notes

- **Exercise 1.** 8,192 of 65,536: 12.5%.
- **Exercise 2.** With `B` drawn from a normal distribution, the correction was 5.4 times as large as the layer's own answer: a broken model on day one. With both at zero, both gradients are exactly 0 and stay there. With only `B` at zero, `B` gets a gradient, and `A` follows from the second step on.
- **Exercise 3.** 5 of 65 tokens (the answer and the end): 7.7%. Without the mask, over 90% of the loss would come from copying your prompt.
- **Exercise 4.** The largest difference was about 0.001, with typical answers around 0.5. No problem for the answers; but compare with a tolerance, not with `==`.
- **Exercise 5.** 74% in our run (expected about 80%; 200 test texts). With `split`: 0%.

**Challenge.** Often the larger model with a good prompt wins on quality and the tuned small one on speed. If the prompt is good enough, stop: every trained model is one more thing to maintain (E09-06).

## Quiz answers

1. Then the layer starts as the original, but can still learn. Two zeros would block each other.
2. The loss ignores this token.
3. The correction is added to the weights: the same answers, without extra work.
4. The baseline with a prompt only, and the score on other tasks.
5. Retrieval: training again every week is slow, and the model may still mix old and new facts.
