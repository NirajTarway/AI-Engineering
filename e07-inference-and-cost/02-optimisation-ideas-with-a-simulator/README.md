# E07-02: Optimisation ideas, with a simulator

> **Learning objectives.** After this lesson you can:
> - Estimate how quantisation changes memory.
> - Compute how much memory a conversation's key-value cache needs.
> - Explain batching and speculative decoding with simple numerical models.
>
> **Prerequisites:** [E07-01](../01-measuring-latency-and-throughput/README.md), [E05-02](../../e05-finetuning-decisions/02-what-finetuning-costs/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180)

See also: [AI Odyssey: running LLMs locally](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/05-running-llms-locally)

---
Previous: [E07-01 Measuring latency and throughput](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E07-03 Caching: exact and semantic](../../e07-inference-and-cost/03-caching-exact-and-semantic/README.md)
