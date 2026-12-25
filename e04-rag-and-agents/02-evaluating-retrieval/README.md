# E04-02: Evaluating retrieval

> **Learning objectives.** After this lesson you can:
> - Compute recall@k, precision@k and reciprocal rank for ranked results.
> - Evaluate a retriever on a labelled set and list its failures.
> - Use retrieval metrics to decide between settings before touching the prompt.
>
> **Prerequisites:** [E04-01](../01-retrieval-basics/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

When a RAG product gives a wrong answer, either retrieval missed the passage or the model misused it. Without separate retrieval metrics you cannot tell which, so you tune the wrong part. Retrieval metrics are cheap, fast and need no model.

## Intuition

Label, for each test question, which chunks truly contain the answer. Then ask the retriever and grade the ranking: did the right chunks appear in the top k, and how high? It is the same golden-set habit as module E02, applied to the librarian instead of the author.

## Concepts

- **Relevant set:** the chunk ids that contain the answer to a question (labelled by a person).
- **Recall@k:** the share of relevant chunks that appear in the top k. `|relevant in top k| / |relevant|`.
- **Precision@k:** the share of the top k that are relevant.
- **Reciprocal rank:** `1 / rank` of the first relevant chunk (0 if none). The mean over questions is **MRR**.
- **Failure:** a question whose recall@k is 0. Read these first: they show what to fix.

## Walkthrough

Ranked ids for a query: `[c7, c2, c9, c1]`; relevant: `{c2, c1}`.

1. Recall@2 = relevant in `[c7, c2]` = 1 of 2 = 0.5.
2. Precision@2 = 1 of 2 = 0.5.
3. First relevant is `c2` at rank 2: reciprocal rank = 0.5.
4. Over three questions with RR 0.5, 1.0 and 0: MRR = 0.5.
5. The question with RR 0 is a failure: **You** open it and find the passage was split across two chunks. Fix chunking, re-measure.

## Common mistakes

- Judging retrieval only by the final answer.
- Labelling relevance with the same system you are testing.
- Looking at averages and not at the failures.
- A test set drawn from the documents, not from real questions.
- Choosing k without checking how many chunks the prompt can hold.

<details>
<summary>Optional deep dive</summary>

If your prompt holds 5 chunks, recall@5 is the number that bounds the answer quality. Recall@50 may look better and not help: a second-stage re-ranker is the usual way to turn recall@50 into recall@5.

</details>

## Summary and key takeaways

- Evaluate retrieval separately from generation.
- Recall@k, precision@k and MRR answer different questions.
- Read the failures.
- Choose k to match what the prompt can hold.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Mean reciprocal rank (Wikipedia)](https://en.wikipedia.org/wiki/Mean_reciprocal_rank)
- [Precision and recall (Wikipedia)](https://en.wikipedia.org/wiki/Precision_and_recall)

See also: [AI Odyssey: advanced RAG](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/06-advanced-rag) · [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications)

---
Previous: [E04-01 Retrieval basics](../../e04-rag-and-agents/01-retrieval-basics/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-03 RAG in production](../../e04-rag-and-agents/03-rag-in-production/README.md)
