# E04-01: Retrieval basics

> **Learning objectives.** After this lesson you can:
> - Split documents into overlapping chunks.
> - Score chunks by keyword overlap and by (toy) vector similarity, and combine the two.
> - Explain when keyword search beats vector search, and the reverse.
>
> **Prerequisites:** [E03-04](../../e03-prompts-and-context/04-building-context/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Okapi BM25 (Wikipedia)](https://en.wikipedia.org/wiki/Okapi_BM25)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) · [AI Odyssey: embeddings and semantic search](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/03-embeddings-semantic-search)

---
Previous: [E03-04 Building context](../../e03-prompts-and-context/04-building-context/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-02 Evaluating retrieval](../../e04-rag-and-agents/02-evaluating-retrieval/README.md)
