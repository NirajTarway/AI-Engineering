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
        raise NotImplementedError

    def forward(self, x):
        """base(x) plus the scaled correction."""
        raise NotImplementedError

    def merged(self):
        """A NEW plain nn.Linear with the correction added to a copy of the weights: the same answers,
        one matrix, no extra work. The original layer stays as it is."""
        raise NotImplementedError


def count_parameters(model):
    """(trainable, all) as two whole numbers."""
    raise NotImplementedError


def add_lora(model, rank=8, targets=("q_proj", "v_proj")):
    """The same with the PEFT library: get_peft_model with a LoraConfig (r, lora_alpha = 2 * rank,
    target_modules, task_type "CAUSAL_LM")."""
    raise NotImplementedError


def build_example(prompt_ids, answer_ids, eos_id):
    """One training example as {"input_ids", "labels"}: prompt + answer + eos.

    In `labels` every token of the prompt is -100, which the loss ignores: the model must learn to
    answer, not to write the question. The eos token IS learned, or the model never stops."""
    raise NotImplementedError


def split(examples, test_share=0.2):
    """Split {"text", "label"} examples into (train, test) without leaks.

    Two texts that differ only in upper and lower case or in spaces are the same text and must land
    on the same side. Decide by a hash of the cleaned text, not by chance: the first 8 hex digits
    of its SHA-256 as a number, modulo 100, is below test_share * 100 -> test. New data then never
    moves an old example to the other side."""
    raise NotImplementedError


def decide(before, after, min_gain=0.05, max_loss=0.02):
    """Compare two models. `before` and `after` are {"task": accuracy, "other": accuracy} on held-out
    data; "other" is everything else the product asks of the model.

    "keep the old model" if the task gains less than min_gain, "damaged" if "other" lost more than
    max_loss (check this first), else "use the new model". Round differences to 6 decimals."""
    raise NotImplementedError
