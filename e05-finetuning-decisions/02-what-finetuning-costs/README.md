# E05-02: What parameter-efficient finetuning costs and saves

> **Learning objectives.** After this lesson you can:
> - Count trainable parameters for full finetuning and for a low-rank adapter.
> - Estimate memory for storing a model and for training it.
> - Explain why adapters are cheaper to train and to store, and what they do not fix.
>
> **Prerequisites:** [E05-01](../01-prompt-rag-or-finetune/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How little does LoRA train, and what does it save?](images/picture.png)

Memory for training a model, by the lesson's rule of thumb. LoRA needs little more than the weights themselves.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/02-what-finetuning-costs/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Model | Full finetuning | LoRA, rank 8 | LoRA, rank 64 |
| --- | --- | --- | --- |
| 1 billion | 14 GB | 2.0 GB | 2.4 GB |
| 7 billion | 98 GB | 14.3 GB | 16.6 GB |
| 13 billion | 182 GB | 26.6 GB | 30.9 GB |
| 70 billion | 980 GB | 143.3 GB | 166.2 GB |

- The weights cost the same in both cases; the difference is the training state for each trained parameter.
- Rank 8 trains about 0.4% of a 4,096 x 4,096 matrix.
- The trained share depends on the rank, the memory hardly does.

**Where this picture is wrong:** Rules of thumb: 2 bytes per weight and 12 bytes of training state per trained parameter. Activations and overhead come on top.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is the size of the model, the other is the LoRA rank, upwards the memory for training. The upward axis is logarithmic: from 10 to 100 is as far as from 100 to 1,000. The grey sheet is the memory you have. What lies below it fits. Which sheet cares about the rank at all?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/02-what-finetuning-costs/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

Full finetuning needs seven times the weights and leaves the space under the grey sheet early: with 24 GB it stops before 2 billion parameters. LoRA nearly lies on the weights themselves, and the rank hardly matters.

**What this view hides:** The memory for the training examples and overhead comes on top, so a point just below the grey sheet does not really fit.

</details>
<!-- end 3d -->

## In practice: the training run that died at step one

```mermaid
flowchart LR
  subgraph Full["Full finetuning"]
    W1["Weights 14 GB"] --> S1["Gradients and optimiser 84 GB"]
  end
  subgraph LoRA["Low-rank adapter"]
    W2["Frozen weights 14 GB"] --> S2["Adapter training state 0.05 GB"]
  end
  S1 --> X["plus activations"]
  S2 --> X
```

**A failure worth knowing (illustrative).** The estimate says 14.05 GB, the card has 16 GB, and training runs out of memory on the first step. The estimate left out **activations**: intermediate results kept for the backward pass. They grow with batch size and sequence length, not with the number of trainable parameters, so an adapter does not remove them. If you are close to the limit, shorten sequences or shrink the batch first.

**Where "12 bytes" comes from.** One common set-up keeps, for each trainable parameter, a 4-byte gradient and two 4-byte running averages for the Adam optimiser: `4 + 4 + 4 = 12`. Other set-ups differ, which is why the lab takes it as an argument.

**One adapter per task.** The base model stays unchanged, so you can keep one copy in memory and many small adapters beside it, one per customer or task. A rank-8 adapter for the walkthrough's matrix is 65,536 numbers, about 131 kB at 2 bytes each, against 34 MB for the matrix.

**Rank is an experiment.** Try a small rank, double it, and stop when the validation score stops improving. More rank also gives the model more room to memorise a small dataset.

**Before you ship, ask:** Did we leave room for activations? What sequence length did we assume? Is the adapter stored with the exact name and version of its base model?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/02-what-finetuning-costs/lab.ipynb)

**Say it aloud:** [interview questions for E05](../../study/interview/e05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)

See also: [AI Odyssey: LoRA and QLoRA](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/02-lora-and-qlora) ([being written; read this until then](../../WHILE_YOU_WAIT.md#fine-tuning))

---
Previous: [E05-01 Prompt, RAG or finetune?](../01-prompt-rag-or-finetune/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-03 Preparing finetuning data](../03-preparing-finetuning-data/README.md)
