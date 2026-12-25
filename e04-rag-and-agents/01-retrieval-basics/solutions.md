# E04-01 solutions: Retrieval basics

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`retrieval.py`** (also in [solution/retrieval.py](solution/retrieval.py))

```python
"""Chunking and ranking: keyword, vector and hybrid."""
import re

from fakellm import cosine, embed


def _words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def chunk_text(text, size, overlap):
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    words = text.split()
    chunks = []
    for start in range(0, len(words), size - overlap):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return chunks


def keyword_scores(query, docs):
    q = set(_words(query))
    if not q:
        return [0.0 for _ in docs]
    return [len(q & set(_words(d))) / len(q) for d in docs]


def vector_scores(query, docs):
    qv = embed(query)
    return [cosine(qv, embed(d)) for d in docs]


def hybrid_scores(query, docs, alpha=0.5):
    v, k = vector_scores(query, docs), keyword_scores(query, docs)
    return [alpha * a + (1 - alpha) * b for a, b in zip(v, k)]


def top_k(scores, k):
    order = sorted(range(len(scores)), key=lambda i: (-scores[i], i))
    return order[:k]
```

## Exercise notes

- **Exercise 1.** Chunks of 50 words with overlap 10 on a 200-word text give 5 chunks.
- **Exercise 2.** Keyword loses on 'items' vs 'item' and synonyms; vector loses on rare exact codes.
- **Exercise 3.** Strip a trailing `s` from both query and document words and the score for chunk 0 becomes 1.0.
- **Exercise 4.** Filter first, then rank only the remaining docs.
- **Exercise 5.** The toy embedding only matches shared words, so it cannot link 'car' with 'automobile'; real embeddings learned from text can.

**Challenge.** Good answers include a table of query, best method, and the reason it failed elsewhere.

## Quiz answers

1. So an idea cut at a boundary survives in a neighbour.
2. On exact names, codes and rare terms.
3. On paraphrases and synonyms.
4. The weight of vector versus keyword scores.
5. A model cannot use a passage it was never shown.
