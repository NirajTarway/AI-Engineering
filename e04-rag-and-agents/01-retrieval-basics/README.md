# E04-01: Retrieval basics

> **Learning objectives.** After this lesson you can:
> - Split documents into overlapping chunks.
> - Score chunks by keyword overlap and by (toy) vector similarity, and combine the two.
> - Explain when keyword search beats vector search, and the reverse.
>
> **Prerequisites:** [E03-04](../../e03-prompts-and-context/04-building-context/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How much keyword and how much meaning?](images/picture.png)

Keyword search alone fails on paraphrases, and meaning alone stumbles over codes such as E42. In this small help centre every blend in the middle handles both.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/01-retrieval-basics/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A model cannot answer from documents it has not been shown. Retrieval decides what it sees. If retrieval misses the right passage, no prompt can rescue the answer, so retrieval quality sets a ceiling on the whole product.

## Intuition

Retrieval is a librarian with two skills. The keyword skill finds pages that use your exact words (good for names, codes and rare terms). The vector skill finds pages about the same idea in other words (good for paraphrases). A hybrid librarian uses both and blends the scores.

## Concepts

- **Chunking:** cutting documents into pieces small enough to fit and focused enough to match. **Overlap** repeats a few words between neighbours so an idea cut at a boundary is not lost.
- **Keyword score:** here, the share of the query's distinct words that the chunk contains. (Real systems use BM25, which also weights rare words.)
- **Vector score:** cosine similarity of embeddings. The lab's `embed` is a toy built from shared words, so it only mimics the idea; real embeddings match meaning.
- **Hybrid score:** `alpha * vector + (1 - alpha) * keyword`.
- **Top-k:** the k best-scoring chunks, ties broken by position.

## Walkthrough

Query: `refund damaged item`. Chunks: (0) `refund policy for damaged items`, (1) `shipping times for international orders`, (2) `how to reset your password`.

1. Keyword scores: chunk 0 contains `refund` and `damaged` but not `item` (it has `items`): 2/3 = 0.67. Others 0.
2. Vector scores (toy): chunk 0 shares words so it is highest.
3. Hybrid with `alpha=0.5` averages the two; chunk 0 still ranks first.
4. Notice the weakness: keyword search missed `items` vs `item`. A real system would stem words or use real embeddings. That is exactly why you measure retrieval (next lesson).

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| alpha | Exact words | Paraphrases | Half and half |
| --- | --- | --- | --- |
| 0.00 | 0.94 | 1.00 | 0.97 |
| 0.25 | 0.94 | 1.00 | 0.97 |
| 0.50 | 1.00 | 1.00 | 1.00 |
| 0.75 | 1.00 | 1.00 | 1.00 |
| 1.00 | 1.00 | 0.26 | 0.63 |

- Keyword search is excellent when users type the exact word: a product code, an error number.
- Paraphrases have no word in common with the text, so keyword search is blind.
- The best alpha depends on your mix of questions: measure it on real ones (E04-02).

**Where this picture is wrong:** "Meaning" is a small hand-written list of related words here, not a real embedding model. It shows the trade-off, not the quality of a product.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

Every sentence is an arrow. Its three numbers are counted: words about money, words about delivery, words about devices. Length does not matter, only direction. Choose a question and turn the view: which arrow points in nearly the same direction?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/01-retrieval-basics/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

The question "money back for a broken phone" shares no important word with the nearest sentence, but it points the same way. That is how search by meaning finds it. "How long does it take" is a warning: only one word counts, so it points to delivery, whatever the user meant.

**What this view hides:** These three axes are word lists written by hand. A real embedding has hundreds of axes, learned from text, and nobody can say what one of them means.

</details>
<!-- end 3d -->

## In practice: the policy cut in half

```mermaid
flowchart LR
  subgraph I["Offline: indexing"]
    D["Documents"] --> C["Clean and chunk"] --> E["Embed and store with metadata"]
  end
  subgraph Q["Online: answering"]
    U["Question"] --> K["Keyword search"] & V["Vector search"]
    K & V --> H["Blend"] --> T["Top k"] --> M["Prompt and model"]
  end
  E --> K
  E --> V
```

**A failure worth knowing (illustrative).** A policy says: "Refunds are available within 30 days. **This does not apply to sale items.**" The chunker cuts between the sentences. Retrieval finds the first half, and the bot promises refunds on sale items. The model did nothing wrong, and no prompt could have fixed it.

**Chunk along the document's own lines.** Split at headings, paragraphs and list items first, and by length only when a piece is still too long. Put the document title and section heading at the top of every chunk, so that "This does not apply to sale items" still says which policy it belongs to. Tables need care: a row without its header means nothing.

**Look before you tune.** Print the top 5 chunks for 20 real questions and read them. This hour usually finds more than a week of changing settings: menus indexed as content, the same footer on every page, two versions of one policy.

**Blending scores needs a common scale.** Cosine similarity and BM25 use different ranges, so `0.5 * a + 0.5 * b` can let one side dominate. Rescale them first, or combine the *ranks* instead, which [E04-06](../06-better-retrieval/README.md) builds.

**Permissions belong here.** Filter by what the user may see **before** ranking. A document that never enters the prompt cannot leak.

**Before you ship, ask:** Have we read the retrieved chunks for real questions? Does each chunk make sense alone? Where is access control enforced?

## Common mistakes

- Chunks so large they match everything, or so small they lose context.
- No overlap, so ideas are cut in half.
- Trusting vector search for exact codes and names.
- Never looking at what was retrieved for real queries.
- Tuning `alpha` by feel instead of measuring.

<details>
<summary>Optional deep dive</summary>

Chunk size, overlap, metadata filters (date, product, language) and re-ranking are the main knobs. Each is a hypothesis to test with the retrieval metrics in the next lesson, not a setting to copy from a blog post.

</details>

## Summary and key takeaways

- Retrieval sets the ceiling for a RAG product.
- Chunk with overlap.
- Keyword and vector search fail differently; hybrid blends them.
- Measure, do not guess.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/01-retrieval-basics/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Okapi BM25 (Wikipedia)](https://en.wikipedia.org/wiki/Okapi_BM25)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) ([being written; read this until then](../../WHILE_YOU_WAIT.md#rag)) · [AI Odyssey: embeddings and semantic search](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/03-embeddings-semantic-search) ([being written; read this until then](../../WHILE_YOU_WAIT.md#embeddings))

**With real tools:** [E10-01 real embeddings and a vector database](../../e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md)

---
Previous: [E03-04 Building context](../../e03-prompts-and-context/04-building-context/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-02 Evaluating retrieval](../02-evaluating-retrieval/README.md)
