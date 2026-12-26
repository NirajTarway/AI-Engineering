# E03-04: Building context

> **Learning objectives.** After this lesson you can:
> - Choose and pack retrieved text into a prompt under a token budget.
> - Remove duplicates and order chunks so the important ones are not lost in the middle.
> - Measure how much of the window your context really uses.
>
> **Prerequisites:** [E03-03](../03-defending-your-prompts/README.md), [E01-02](../../e01-foundations/02-foundation-models-for-builders/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does a token budget buy?](images/picture.png)

Twelve chunks, one budget. "Best score first" is simple, but one long chunk can push out several good short ones: at 70 tokens it packs half of what is possible.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e03-prompts-and-context/04-building-context/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Budget | Best score first | Best per token first | Best possible |
| --- | --- | --- | --- |
| 40 | 1.64 | 1.69 | 1.69 |
| 70 | 1.47 | 2.85 | 2.85 |
| 100 | 2.56 | 3.70 | 3.70 |
| 150 | 4.07 | 4.55 | 4.70 |
| 250 | 5.57 | 5.85 | 6.32 |

- 'Best first' can get worse when the budget grows: at 40 tokens it packs 1.64, at 70 only 1.47, because the longest chunk now fits.
- 'Best per token' is close to the optimum here, but it prefers short chunks, also when only the long one has the answer.
- Chunks of similar length make the whole problem small.

**Where this picture is wrong:** Values simply add up here. Real chunks repeat each other, so the second one about the same topic is worth less.
<!-- end results -->

## In practice: the budget that forgot the labels

```mermaid
flowchart LR
  R["Retrieved chunks"] --> D["Remove duplicates"]
  D --> P["Pack by score within the budget"]
  P --> O["Order: best first, second best last"]
  O --> L["Label with ids"]
  L --> C{"Count the FINAL prompt"}
  C -->|fits| M["Model"]
  C -->|too long| P
```

**A failure worth knowing (illustrative).** The packer respects a 3,000-token budget, and the request is still rejected as too long. The budget counted the chunk *text* but not the `[id]` labels, the separators, the instructions or the chat history. The lab has the same simplification: `pack_context` counts only text. In real code, count the **final assembled prompt** with the real tokenizer as the last step before sending.

**Conversation is context too.** In a chat, history grows with every turn and quietly pushes out the documents. Common answers are to keep the last few turns whole, summarise older ones, and store lasting facts (a name, an order number) separately. A summary loses detail, so test the question that depends on something said ten turns ago.

**Find the right budget by experiment.** Run the golden set at several sizes, for example 500, 1,000, 2,000 and 4,000 tokens, and plot quality against tokens. Many products find a point after which more context adds cost and no quality. That point is your budget.

**Stable text first.** Put instructions that never change at the start and changing text at the end. It is easier to read, and some providers can reuse the work for an identical opening (E07-03).

**Before you ship, ask:** Do we count the final prompt or only its parts? What gets dropped first when space runs out? Did extra context improve the score, or only the bill?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e03-prompts-and-context/04-building-context/lab.ipynb)

**Say it aloud:** [interview questions for E03](../../study/interview/e03.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) ([being written; read this until then](../../WHILE_YOU_WAIT.md#rag)) · [Agentic Engineering: M05-04 context engineering](https://github.com/NirajTarway/agentic-engineering/tree/main/m05-spec-context/04-context-engineering)

---
Previous: [E03-03 Defending your prompts](../03-defending-your-prompts/README.md) · Module: [E03 Prompts and context](../README.md) · Next: [E04-01 Retrieval basics](../../e04-rag-and-agents/01-retrieval-basics/README.md)
