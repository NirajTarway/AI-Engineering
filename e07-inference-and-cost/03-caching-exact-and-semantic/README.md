# E07-03: Caching: exact and semantic

> **Learning objectives.** After this lesson you can:
> - Build an exact-match cache with time-to-live (TTL) and a hit rate.
> - Build a semantic cache that reuses answers to similar questions, with a threshold.
> - Name the risks of caching model answers.
>
> **Prerequisites:** [E07-01](../01-measuring-latency-and-throughput/README.md), [E04-01](../../e04-rag-and-agents/01-retrieval-basics/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How similar is similar enough?](images/picture.png)

Questions with the same meaning and questions that only look alike overlap. A low threshold saves more calls and serves more wrong answers.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/03-caching-exact-and-semantic/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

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

Semantic: stored `what is the refund policy`. Lookup `refund policy what is the`: same words in another order, similarity 1.0: hit. Leave out `the` and it is 0.89: a miss at a threshold of 0.9. Lookup `how do I reset my password`: low similarity: miss. **You** pick the threshold by looking at real pairs.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Threshold | Right hits per 1,000 requests | Wrong hits | Wrong among all hits |
| --- | --- | --- | --- |
| 0.70 | 297 | 128 | 30% |
| 0.80 | 224 | 24 | 10% |
| 0.85 | 130 | 8 | 6% |
| 0.90 | 48 | 2 | 5% |
| 0.95 | 10 | 1 | 5% |

- A wrong hit is worse than a miss: the user gets a fluent answer to another question, and nothing in the log looks broken.
- From about 0.9 the wrong hits are rare here, but most of the saving is gone too.
- An exact cache has no wrong hits of this kind: try it first.

**Where this picture is wrong:** Simulated similarities with invented averages. Collect 200 real pairs and draw your own two hills.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

In the middle sits one stored question. Each point is a new question, and its distance from the middle is 1 - similarity: near means alike. The ball is the threshold: everything inside gets the stored answer. How far can you grow the ball before orange points fall into it?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/03-caching-exact-and-semantic/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

The two clouds overlap, so there is no ball that holds all blue points and no orange ones. Growing the ball from 0.90 to 0.80 catches many more right hits, and wrong ones come with them.

**What this view hides:** Only the distance from the middle means something. The direction of a point is random. And 1,000 drawn points are a small sample, so the counts differ a little from the table above.

</details>
<!-- end 3d -->

## In practice: the cache that answered the opposite question

```mermaid
flowchart TD
  Q["Request"] --> P{"Personal or changing data?"}
  P -->|yes| M["Call the model"]
  P -->|no| E{"Exact key found and fresh?"}
  E -->|yes| H["Return the stored answer"]
  E -->|no| S{"Similar enough, threshold tested?"}
  S -->|yes| H
  S -->|no| M
  M --> C["Check, then store with a TTL"]
```

**A failure worth knowing (illustrative).** A user asks "Can I cancel after dispatch?" and gets the cached answer to "Can I cancel **before** dispatch?". One word differs, the similarity is very high, and the meaning is the opposite. Negation, numbers, dates and names are exactly what similarity handles worst. Before trusting a semantic cache, build a list of *near misses* (before and after, with and without, 2025 and 2026) and find a threshold that rejects **all** of them. If none exists, do not use a semantic cache for that topic.

**Try it on the lab's cache.** `dog bites man` and `man bites dog` have similarity 1.0 under the toy embedding, because it ignores word order. No threshold can separate them. Real embeddings are better and not immune.

**A wrong answer is served many times.** Without a cache, one bad answer reaches one person. With a cache, it reaches everyone until it expires. Check answers before storing them, never store errors or "I don't know", and keep a way to delete an entry at once.

**The key must include who may see it.** Add the customer or permission group to the key whenever the answer depends on it. A leak between customers through a cache is a security incident, not a performance bug.

**Prompt caching is different.** Providers may reuse the *processing* of an identical opening, while the answer is still generated fresh. It carries no wrong-answer risk. It helps only if the shared text comes first and is identical to the letter; a timestamp on line one ruins it.

**Before you ship, ask:** Which near misses did we test? How do we delete a bad entry now? Could two users ever share an entry they should not?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/03-caching-exact-and-semantic/lab.ipynb)

**Say it aloud:** [interview questions for E07](../../study/interview/e07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [GPTCache: a semantic cache for LLM queries (open-source project)](https://github.com/zilliztech/GPTCache)

See also: [AI Odyssey: deploying an LLM application](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/06-deploying-llm-application) ([being written; read this until then](../../WHILE_YOU_WAIT.md#deploying-an-application))

---
Previous: [E07-02 Optimisation ideas, with a simulator](../02-optimisation-ideas-with-a-simulator/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E07-04 A cost model for your product](../04-a-cost-model-for-your-product/README.md)
