# E05-02: What parameter-efficient finetuning costs and saves

> **Learning objectives.** After this lesson you can:
> - Count trainable parameters for full finetuning and for a low-rank adapter.
> - Estimate memory for storing a model and for training it.
> - Explain why adapters are cheaper to train and to store, and what they do not fix.
>
> **Prerequisites:** [E05-01](../01-prompt-rag-or-finetune/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Whether you can finetune at all often comes down to memory. Understanding where the numbers come from lets you judge a vendor's claim or your own hardware, and explains why low-rank adapters made finetuning accessible.

## Intuition

Instead of editing every weight in a huge matrix, a **low-rank adapter** learns two thin matrices whose product is a small correction. A 4,096 by 4,096 matrix has 16.8 million weights; two matrices of shape 4,096 by 8 and 8 by 4,096 hold only 65,536 numbers. You train the correction and leave the original frozen.

## Concepts

- **Full finetuning:** every weight is updated; you need memory for weights, gradients and optimiser state.
- **LoRA (low-rank adaptation):** freeze the weights; for a matrix `d_in x d_out`, train `A (d_in x r)` and `B (r x d_out)`. Trainable parameters: `r * (d_in + d_out)`.
- **Rank `r`:** the adapter's width. Small `r` is cheap; large `r` can learn more.
- **Bytes per parameter:** 2 for 16-bit weights, 1 for 8-bit, 0.5 for 4-bit.
- **Weights memory:** `parameters * bytes / 1e9` GB (decimal).
- **Training memory (rough):** frozen weights `params * bytes` plus about **12 bytes per trainable parameter** for gradients and optimiser state (a common rule of thumb, stated as an assumption). Activations add more and are ignored here.
- Adapters change **behaviour**, not facts, and a rank too small can underfit.

## Walkthrough

One weight matrix, 4,096 x 4,096, rank 8.

1. Full: `4096 * 4096 = 16,777,216` parameters.
2. LoRA: `8 * (4096 + 4096) = 65,536`.
3. Fraction trained: `65,536 / 16,777,216 = 0.0039` (0.39%).

A 7-billion-parameter model in 16-bit: `7e9 * 2 / 1e9 = 14` GB of weights.

1. Full finetune training memory (rough): weights 14 GB plus `7e9 * 12 / 1e9 = 84` GB of training state: about 98 GB before activations.
2. LoRA with 4 million trainable parameters: 14 GB plus `4e6 * 12 / 1e9 = 0.048` GB: about 14.05 GB.

This is why a single machine can adapt a model it could never fully train. (Numbers here are teaching estimates, not measurements.)

## Common mistakes

- Believing an adapter teaches the model new facts reliably.
- Ignoring activation memory and batch size.
- Choosing rank by habit, not by measurement.
- Comparing parameter counts and forgetting inference speed and quality.
- Quoting memory in GiB and GB interchangeably.

<details>
<summary>Optional deep dive</summary>

Quantised adapters (QLoRA-style) keep the base weights in 4-bit and train adapters in higher precision, cutting memory further. The quality cost must be measured on your golden set, not assumed.

</details>

## Summary and key takeaways

- LoRA trains `r * (d_in + d_out)` parameters instead of `d_in * d_out`.
- Weights memory is parameters times bytes.
- Training memory is dominated by trainable-parameter state, so adapters save a lot.
- Adapters adjust behaviour; they do not guarantee facts.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)

See also: [AI Odyssey: LoRA and QLoRA](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/02-lora-and-qlora)

---
Previous: [E05-01 Prompt, RAG or finetune?](../../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-03 Preparing finetuning data](../../e05-finetuning-decisions/03-preparing-finetuning-data/README.md)
