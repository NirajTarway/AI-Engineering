# E04-06: Better retrieval: rewrite, fuse, re-rank

> **Learning objectives.** After this lesson you can:
> - Turn a follow-up question into one that can be searched on its own.
> - Combine several rankings without comparing their scores (reciprocal rank fusion).
> - Add a second, more careful ranking stage and measure whether it earned its cost.
>
> **Prerequisites:** [E04-01](../01-retrieval-basics/README.md), [E04-02](../02-evaluating-retrieval/README.md) · **Time:** about 60 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does fusing two rankings do?](images/picture.png)

The example from the walkthrough. With k = 60, being in both lists counts more than being first in one; with a very small k, the first place wins almost everything.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/06-better-retrieval/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Basic retrieval answers basic questions. Real users write "and for sale items?" and expect you to remember the topic. They use words that are not in your documents, and the right passage often sits at position 14 when your prompt holds 5. Three standard improvements deal with these three problems. Each adds cost, so each must prove itself on the metrics from E04-02.

## Intuition

Think of hiring. First you rewrite a vague request into a clear job description (*query rewriting*). Then two recruiters with different styles each send a shortlist, and you prefer people who are high on both lists (*fusion*). Finally you interview the ten finalists properly and invite three (*re-ranking*). Nobody interviews every applicant, and nobody hires from the first pile unseen.

## Concepts

- **Query rewriting:** use the conversation to turn a follow-up into a stand-alone question. With no history there is nothing to rewrite, so skip the call.
- **Metadata filter:** keep only chunks whose facts match, such as `product = pro` or `language = en`, before ranking.
- **Reciprocal rank fusion (RRF):** each list gives a chunk `1 / (k + rank)` points; add them up. It uses only positions, so scores on different scales do not matter. `k = 60` is the customary value.
- **First stage:** fast and generous. Its job is **recall**: get the right chunk somewhere into the candidates.
- **Re-ranker:** slow and careful. It reads the question and one chunk *together* and scores the pair. Its job is to bring the right chunk to the **top**.
- **Ceiling:** a re-ranker can only reorder what it is given. If the first stage missed the chunk, it stays missed.

## Walkthrough

Earlier the user asked about refunds. Now they write: "and for sale items?"

1. **Rewrite.** The words "and for sale items" do not mention refunds. The rewritten question is `What is the refund policy for sale items?`.
2. **Two rankings.** Keyword search returns `[c1, c2, c3]` and vector search returns `[c3, c1, c4]`.
3. **Fuse with k = 60.** c1: `1/61 + 1/62 = 0.03252`. c3: `1/63 + 1/61 = 0.03227`. c2: `1/62 = 0.01613`. c4: `1/63 = 0.01587`.
4. The order is `c1, c3, c2, c4`. The two chunks that *both* searches liked come first, although vector search preferred c3.
5. **Re-rank.** A careful scorer reads each pair and gives c3 the best score, because c3 contains the exception for sale items. The final order starts with c3.
6. **You** measure on the labelled set: recall@1 before and after. If it does not move, remove the stage and keep the money.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| k | Fused order | Scores | In both lists beats one first place down to |
| --- | --- | --- | --- |
| 1 | c1, c3, c2, c4 | 0.8333, 0.7500, 0.3333, 0.2500 | rank 2 |
| 10 | c1, c3, c2, c4 | 0.1742, 0.1678, 0.0833, 0.0769 | rank 11 |
| 60 | c1, c3, c2, c4 | 0.0325, 0.0323, 0.0161, 0.0159 | rank 61 |

- Fusion uses ranks, not scores, so it does not matter that two searches score on different scales.
- A large k makes neighbouring ranks nearly equal: with k = 60, being in both lists beats one first place down to rank 61.
- In this tiny example the order is the same for every k: test k on your own data before you argue about it.

**Where this picture is wrong:** Four chunks. On your data, measure recall before and after: fusion helps only if the two searches make different mistakes.
<!-- end results -->

## In practice: the rewrite that changed the question

```mermaid
flowchart LR
  H["History and follow-up"] --> R["Rewrite: stand-alone question"]
  R --> K["Keyword top 50"] & V["Vector top 50"]
  K & V --> F["Fuse with RRF"]
  F --> C["Top 10 candidates"]
  C --> X["Re-rank: read question and chunk together"]
  X --> P["Top 3 into the prompt"]
```

**A failure worth knowing (illustrative).** A user asks "Is the basic plan enough for 12 people?". The rewriter turns it into "What are the features of the basic plan?" The number is gone, retrieval finds the wrong page, and the log shows a perfectly good answer to a question nobody asked. **Always log the original and the rewritten query side by side**, and test the rewriter alone: do names, numbers and negations survive?

**Measure each stage by its own job.** The first stage is judged on recall at the size of the candidate list (recall@50). The re-ranker is judged on recall at the size of the prompt (recall@3). If recall@50 is 0.70, no re-ranker can lift the final number above 0.70, so work on the first stage.

**Add things in order of cost.** First clean chunks and metadata. Then hybrid search with fusion, which costs almost nothing. Then a re-ranker, which adds a model run for every candidate. Query rewriting adds a whole model call *before* the search even starts, so users feel it.

**Other ideas, same test.** You can write a short context line for every chunk before indexing, search with several versions of the question, or search small chunks and return the larger section around them. All of them are hypotheses. Try one at a time and keep what moves your metric.

**Before you ship, ask:** What is recall at the size of the candidate list? How many milliseconds does each stage add? Which questions got *worse*?

## Common mistakes

- Adding all three stages at once, so nobody knows which one helped.
- Adding raw keyword and vector scores that live on different scales.
- Re-ranking 5 candidates to pick 5.
- Rewriting every query, including those that already stand alone.
- Filtering after the top k, which can leave you with nothing.

<details>
<summary>Optional deep dive</summary>

Why 60? With a large `k` the difference between rank 1 and rank 2 is small, so agreement between lists matters more than one list's favourite. With `k = 0`, first place is worth twice as much as second and a single search can dominate. The value is a convention; test it as you would any other setting.

</details>

## Summary and key takeaways

- Rewrite follow-ups so that they can be searched alone.
- Fuse ranks, not scores.
- Recall first, then precision: a wide first stage, a careful second.
- Every stage must pay for itself on the labelled set.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/06-better-retrieval/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Passage Re-ranking with BERT](https://arxiv.org/abs/1901.04085)
- [Okapi BM25 (Wikipedia)](https://en.wikipedia.org/wiki/Okapi_BM25)
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)

See also: [AI Odyssey: advanced RAG](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/06-advanced-rag) ([being written; read this until then](../../WHILE_YOU_WAIT.md#rag))

---
Previous: [E04-05 Evaluating and bounding agents](../05-evaluating-and-bounding-agents/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-07 Tools that are hard to misuse](../07-tools-that-are-hard-to-misuse/README.md)
