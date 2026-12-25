# E07-03: Caching: exact and semantic

> **Learning objectives.** After this lesson you can:
> - Build an exact-match cache with time-to-live (TTL) and a hit rate.
> - Build a semantic cache that reuses answers to similar questions, with a threshold.
> - Name the risks of caching model answers.
>
> **Prerequisites:** [E07-01](../01-measuring-latency-and-throughput/README.md), [E04-01](../../e04-rag-and-agents/01-retrieval-basics/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Many products see the same or similar questions repeatedly. A cache returns instantly and costs nothing. Done badly, it returns the wrong answer confidently, or serves stale information, or leaks one user's answer to another. Caching is where speed, cost and correctness meet.

## Intuition

An exact cache is a notebook indexed by the precise question. A semantic cache is a notebook indexed by meaning: 'what is the refund policy' and 'refund policy, what is it' should find the same entry. The threshold decides how alike is alike enough, and a wrong threshold means wrong answers served fast.

## Concepts

- **Key:** what identifies a cached answer: here `(model, temperature, normalised prompt)`, so changing the model or settings misses.
- **Hit rate:** hits / (hits + misses).
- **TTL:** time to live. After `ttl` units an entry is expired; a miss.
- **Injected clock:** a function returning the current time, so tests control time.
- **Semantic cache:** stores `(embedding, answer)`; a lookup returns the answer of the most similar stored prompt if its cosine similarity reaches the threshold.
- **Risks:** stale answers, serving a personalised answer to the wrong user, a threshold so low that different questions collide, and caching answers that were wrong.
- **Rule:** cache only answers that do not depend on the user, and include the prompt version and model in the key.

## Walkthrough

TTL 100, clock at 0.

1. `get(key)` misses (hit rate 0). The model is called, and `set(key, 'A')` stores at time 0.
2. At time 50: hit. Hit rate 1 of 2 = 0.5.
3. At time 150: the entry expired: miss; the model is called again.

Semantic: stored `what is the refund policy`. Lookup `refund policy what is`: same words, similarity 1.0: hit. Lookup `how do I reset my password`: low similarity: miss. **You** pick the threshold by looking at real pairs.

## Common mistakes

- Caching with a threshold you never inspected.
- Forgetting the model and prompt version in the key.
- No TTL for facts that change.
- Caching answers that contain a user's private data.
- Not tracking hit rate, so no one knows if the cache helps.

<details>
<summary>Optional deep dive</summary>

Some providers also cache the *processing* of a long shared prompt prefix. That is a provider feature with its own rules; check its current documentation and measure the saving rather than assuming one.

</details>

## Summary and key takeaways

- Key on model, settings and normalised prompt.
- TTL and an injected clock keep it correct and testable.
- Semantic caches need a measured threshold.
- Never cache user-specific answers across users.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [GPTCache: a semantic cache for LLM queries (open-source project)](https://github.com/zilliztech/GPTCache)

See also: [AI Odyssey: deploying an LLM application](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/06-deploying-llm-application)

---
Previous: [E07-02 Optimisation ideas, with a simulator](../../e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E07-04 A cost model for your product](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md)
