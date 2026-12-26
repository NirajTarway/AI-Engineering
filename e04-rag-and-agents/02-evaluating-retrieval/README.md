# E04-02: Evaluating retrieval

> **Learning objectives.** After this lesson you can:
> - Compute recall@k, precision@k and reciprocal rank for ranked results.
> - Evaluate a retriever on a labelled set and list its failures.
> - Use retrieval metrics to decide between settings before touching the prompt.
>
> **Prerequisites:** [E04-01](../01-retrieval-basics/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What do you gain and lose with a larger k?](images/picture.png)

With a larger k you find more of what you need and add more noise. Recall and precision pull in opposite directions.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/02-evaluating-retrieval/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| k | Recall | Precision | Hit rate |
| --- | --- | --- | --- |
| 1 | 0.21 | 0.43 | 0.43 |
| 3 | 0.42 | 0.28 | 0.70 |
| 5 | 0.54 | 0.22 | 0.81 |
| 10 | 0.72 | 0.14 | 0.93 |
| 20 | 0.88 | 0.09 | 0.98 |

- Precision has a ceiling: with 2 relevant chunks it cannot pass 2/k. A low precision is not always a bad retriever.
- Hit rate asks for any one relevant chunk, recall for all of them: use the one your questions need.
- The gap to recall 1.0 at your k is the part no prompt can repair.

**Where this picture is wrong:** Simulated rankings: relevant chunks get a higher score on average, with noise. See real_data.ipynb for real questions.
<!-- end results -->

<!-- real data: made by tools/build_playgrounds.py -->
## With real data

The notebook builds the keyword search BM25 and tests it on 2,000 real questions about 2,067 Wikipedia paragraphs ([SQuAD 1.1](https://rajpurkar.github.io/SQuAD-explorer/), CC BY-SA 4.0). The right paragraph is on place 1 for 76% of the questions and among the first 5 for 91%. But where the question shares fewer than 40% of its words with the paragraph, place 1 falls to 28%.

**Do it yourself:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/02-evaluating-retrieval/real_data.ipynb) or open [real_data.ipynb](real_data.ipynb).
<!-- end real data -->

## In practice: the perfect score on easy questions

```mermaid
flowchart TD
  W["Wrong answer"] --> R{"Was the right chunk in the top k?"}
  R -->|no| I{"Is it in the index at all?"}
  I -->|no| A["Ingestion or chunking problem"]
  I -->|yes| B["Ranking problem: query, blend, re-rank"]
  R -->|yes| G["Generation problem: prompt, order, model"]
```

**A failure worth knowing (illustrative).** A team writes test questions by reading each document and asking about it. Recall@5 is 0.97. Real users score 0.61. The test questions reused the documents' own words, while users say "money back" where the policy says "refund". Take questions from real logs, or have someone write them who has **not** seen the documents.

**The diagram is the most useful tool in this module.** Take 20 wrong answers and sort each into one of the three boxes. The biggest box tells you what to work on. Teams that skip this step usually rewrite the prompt for a ranking problem.

**Recall has a hidden assumption.** It treats every relevant chunk as equally needed. A question such as "compare the two plans" needs *both* chunks, so recall of 0.5 means failure. "What are your hours?" may be answered by any of three chunks, so 0.33 is a success. For the second kind, count "at least one relevant chunk in the top k" (the **hit rate**) instead.

**Unlabelled is not the same as irrelevant.** If your system finds a good chunk that nobody labelled, precision drops unfairly. Review the top results that count as wrong now and then, and extend the labels.

**Before you ship, ask:** Where did the test questions come from? Which box do most failures fall in? Does this question need all the chunks, or any one of them?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/02-evaluating-retrieval/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Mean reciprocal rank (Wikipedia)](https://en.wikipedia.org/wiki/Mean_reciprocal_rank)
- [Precision and recall (Wikipedia)](https://en.wikipedia.org/wiki/Precision_and_recall)

See also: [AI Odyssey: advanced RAG](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/06-advanced-rag) ([being written; read this until then](../../WHILE_YOU_WAIT.md#rag)) · [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E04-01 Retrieval basics](../01-retrieval-basics/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-03 RAG in production](../03-rag-in-production/README.md)
