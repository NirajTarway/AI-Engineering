# E03-04: Building context

> **Learning objectives.** After this lesson you can:
> - Choose and pack retrieved text into a prompt under a token budget.
> - Remove duplicates and order chunks so the important ones are not lost in the middle.
> - Measure how much of the window your context really uses.
>
> **Prerequisites:** [E03-03](../03-defending-your-prompts/README.md), [E01-02](../../e01-foundations/02-foundation-models-for-builders/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

The model only knows what the prompt contains. Most product quality problems are context problems: the right fact was not there, the wrong fact was, or the right fact was buried. Building context is selecting, de-duplicating, ordering and fitting text, and it deserves tests like any other code.

## Intuition

You are packing a small suitcase for the model: a fixed size, many candidate items, each with a usefulness score and a weight in tokens. You pick what is most useful, drop copies, and place the two most important items where they will be seen: models tend to use the start and end of a long context better than the middle.

## Concepts

- **Chunk:** a piece of source text with an id and a relevance score.
- **Budget:** the tokens you allow for context (window minus instructions, question and answer reserve).
- **Packing:** choose chunks by score until the budget is used. A chunk that does not fit is skipped; a smaller, lower-scored one may still fit.
- **Deduplication:** identical chunks (after normalising) waste budget.
- **Ordering for attention:** put the best chunk first and the second best last, with the rest in between by score.
- **Citations:** label each chunk with its id so the answer can cite it.

## Walkthrough

Budget 40 tokens. Chunks: A (score 0.9, 25 tokens), B (0.8, 20), C (0.7, 12), D (0.6, 10), and a copy of A.

1. Deduplicate: the copy of A goes.
2. Pack by score: A (25) fits, total 25. B (20) would make 45: **skip**. C (12) makes 37: fits. D (10) would make 47: skip.
3. Selected: A and C, 37 tokens.
4. Order: best (A) first, second best (C) last; with two chunks that is simply A, C.
5. Format as `[A] text` lines followed by the question, so the model can cite `[A]`.

## Common mistakes

- Filling the window just because it is there.
- Greedy packing that stops at the first chunk that does not fit.
- Duplicate or near-duplicate chunks.
- Burying the key fact in the middle of a long context.
- No ids, so answers cannot cite their sources.

<details>
<summary>Optional deep dive</summary>

More context is not always better: extra irrelevant text can lower accuracy and always raises cost and latency. Measure answer quality while varying the budget, then choose the smallest budget that holds quality.

</details>

## Summary and key takeaways

- Context is selected, de-duplicated, packed and ordered.
- Skip what does not fit but keep trying.
- Best first, second best last.
- Label chunks so answers can cite.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) · [Agentic Engineering: M05-04 context engineering](https://github.com/NirajTarway/agentic-engineering/tree/main/m05-spec-context/04-context-engineering)

---
Previous: [E03-03 Defending your prompts](../../e03-prompts-and-context/03-defending-your-prompts/README.md) · Module: [E03 Prompts and context](../README.md) · Next: [E04-01 Retrieval basics](../../e04-rag-and-agents/01-retrieval-basics/README.md)
