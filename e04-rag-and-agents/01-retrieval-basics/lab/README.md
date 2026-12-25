# Lab: Retrieval basics

**Goal:** Chunk text and rank chunks by keyword, vector and hybrid scores.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `retrieval.py`.
3. **You** implement `chunk_text(text, size, overlap)`: split on whitespace into windows of `size` words, each starting `size - overlap` words after the previous, stopping once a window reaches the end; raise `ValueError` if `overlap >= size`.
4. **You** implement `keyword_scores(query, docs)`: for each doc, the share of the query's distinct lower-case words (letters and digits) that appear as words in the doc.
5. **You** implement `vector_scores(query, docs)`: cosine of `embed(query)` and `embed(doc)` for each doc (both from `fakellm`).
6. **You** implement `hybrid_scores(query, docs, alpha=0.5)`: `alpha * vector + (1 - alpha) * keyword` per doc.
7. **You** implement `top_k(scores, k)`: the indices of the `k` highest scores, ties going to the lower index.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
