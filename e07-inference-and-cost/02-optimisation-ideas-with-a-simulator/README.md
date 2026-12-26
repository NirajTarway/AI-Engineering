# E07-02: Optimisation ideas, with a simulator

> **Learning objectives.** After this lesson you can:
> - Estimate how quantisation changes memory.
> - Compute how much memory a conversation's key-value cache needs.
> - Explain batching and speculative decoding with simple numerical models.
>
> **Prerequisites:** [E07-01](../01-measuring-latency-and-throughput/README.md), [E05-02](../../e05-finetuning-decisions/02-what-finetuning-costs/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What do you pay for a bigger batch?](images/picture.png)

The lesson's batch formula. The machine produces more, every single user waits longer, and one of the two sets your limit.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Most teams use a hosted model and never tune these knobs, but the ideas explain price lists, why long contexts cost more and what a provider or an open-source server is doing. If you do host a model, these are your main levers. The lab uses deliberately simple formulas: real behaviour depends on hardware and software and must be measured.

## Intuition

Four levers. **Quantise**: store weights in fewer bits so the model is smaller and moves less memory. **Cache keys and values**: remember past computation so each new token does not redo the whole conversation (and pay memory for it). **Batch**: serve several requests together so the hardware stays busy, trading latency per request for total throughput. **Speculate**: let a small model draft several tokens and the big one check them at once.

## Concepts

- **Quantisation:** weight memory = `params * bits / 8 / 1e9` GB. Fewer bits means smaller and faster, with some quality risk you must measure.
- **KV cache:** memory kept per token of context: `2 (keys and values) * layers * kv_heads * head_dim * tokens * batch * bytes`. It grows with context length and batch size.
- **Batching (toy model):** throughput `= single_tps * (1 + (batch - 1) * efficiency)`; each request slows by `slowdown * (batch - 1)` of its base latency.
- **Speculative decoding (idealised):** with draft length `k` and per-token acceptance rate `a`, the expected tokens per verification step is `(1 - a^(k+1)) / (1 - a)` (and `k + 1` when `a = 1`), ignoring the cost of the draft.
- **Remember:** these are textbook-style formulas, not predictions for your hardware.

## Walkthrough

A 7-billion-parameter model.

1. 16-bit weights: `7e9 * 16 / 8 / 1e9 = 14` GB. 4-bit: `3.5` GB.
2. KV cache for 32 layers, 8 KV heads, head dimension 128, 4,096 tokens, batch 1, 2 bytes: `2 * 32 * 8 * 128 * 4096 * 2 = 536,870,912` bytes (about 0.54 GB). With batch 8: about 4.3 GB. Long contexts and big batches are memory problems.
3. Batching: single request 40 tokens/s, efficiency 0.7. Batch 4 gives `40 * (1 + 3*0.7) = 124` tokens/s total. If a request's base latency is 1,000 ms and the slowdown is 5% per extra item, batch 4 makes each request `1000 * (1 + 0.05*3) = 1,150` ms.
4. Speculation: `a = 0.8, k = 4`: `(1 - 0.8^5) / 0.2 = 3.36` tokens per step.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Batch | Total tokens/s | Compared with 1 | Latency of one request |
| --- | --- | --- | --- |
| 1 | 40 | 1.0 x | 1,000 ms |
| 4 | 124 | 3.1 x | 1,150 ms |
| 8 | 236 | 5.9 x | 1,350 ms |
| 16 | 460 | 11.5 x | 1,750 ms |
| 32 | 908 | 22.7 x | 2,550 ms |

- Total output is what you pay for, latency is what the user feels: batching trades one for the other.
- The gain per extra request is constant in this formula; on real hardware it fades and then stops when memory is full.
- Start from the latency you promised and read off the largest allowed batch.

**Where this picture is wrong:** A formula with two invented constants, not a benchmark. Measure your own model on your own hardware.
<!-- end results -->

## In practice: the speed-up nobody could feel

```mermaid
flowchart TD
  S["What hurts?"] --> M["Does not fit in memory"]
  S --> T["Too few requests per second"]
  S --> L["Each answer too slow"]
  M --> Q["Quantise, shorten context"]
  T --> B["Batch, share prompt prefixes"]
  L --> O["Shorter output, smaller model, speculative decoding"]
  Q & B & O --> E["Re-run the golden set and the latency test"]
```

**A failure worth knowing (illustrative).** A team triples throughput by raising the batch size from 1 to 8, and users report that the product got slower. Both are true: the server finishes more requests per second while each request waits longer. **Throughput is the owner's metric; latency is the user's.** Choose the largest batch that still meets the latency promise, which is what `best_batch` does.

**Two phases, two bottlenecks.** Reading the prompt (*prefill*) processes many tokens at once and is mostly limited by computing power. Writing the answer (*decode*) goes one token at a time and is mostly limited by how fast weights can be read from memory. So a long prompt hurts the time to first token, while a long answer hurts the total time, and different tricks help each one.

**A quick upper bound.** In the simplest picture, each new token reads all the weights once. A 14 GB model on hardware that reads 100 GB per second cannot exceed about 7 tokens per second for one request; at 4 bits (3.5 GB) the ceiling is about 28. Real numbers are lower. This is why quantising often speeds a model up as well as shrinking it.

**Fewer bits, new mistakes.** Damage from quantising is uneven. Average scores may hold while arithmetic, rare languages or strict formats slip, so compare slice by slice (E02-05).

**Before you ship, ask:** Which phase is slow? Did we measure on our own prompts and lengths? Which slice lost quality?

## Common mistakes

- Treating the toy numbers as benchmarks.
- Quantising without re-running the golden set.
- Forgetting the KV cache when sizing memory.
- Maximising batch size and breaking the latency SLO.
- Assuming speculative decoding is free: the draft model costs something.

<details>
<summary>Optional deep dive</summary>

Real servers add continuous batching, paged KV memory and many kernel optimisations. The right method is the same as everywhere in this course: change one thing, measure on your workload, keep what pays.

</details>

## Summary and key takeaways

- Quantisation shrinks weight memory by bits.
- The KV cache scales with context, layers and batch.
- Batching raises total throughput at the cost of per-request latency.
- Speculation trades a small model's drafts for fewer big-model steps.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/lab.ipynb)

**Say it aloud:** [interview questions for E07](../../study/interview/e07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180)

See also: [AI Odyssey: running LLMs locally](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/05-running-llms-locally) ([being written; read this until then](../../WHILE_YOU_WAIT.md#running-a-model-yourself))

**With real tools:** [E10-08 fine-tune with LoRA and serve it](../../e10-frameworks-and-tools/08-finetune-with-lora/README.md)

---
Previous: [E07-01 Measuring latency and throughput](../01-measuring-latency-and-throughput/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E07-03 Caching: exact and semantic](../03-caching-exact-and-semantic/README.md)
