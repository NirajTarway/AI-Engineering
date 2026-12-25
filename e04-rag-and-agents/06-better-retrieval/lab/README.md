# Lab: Better retrieval: rewrite, fuse, re-rank

**Goal:** Build a two-stage retriever with query rewriting, and show that the second stage helps.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `rerank.py`. A **chunk** is `{"id": ..., "text": ..., "meta": {...}}`.
3. **You** implement `rewrite_query(model, history, question)`: with an empty `history` return the question **without** calling the model; otherwise send one prompt that contains every history line and the question, and return the stripped reply, or the original question if the reply is empty.
4. **You** implement `filter_meta(chunks, **want)`: the chunks whose `meta` matches every given value; a chunk without the field does not match.
5. **You** implement `rrf(rankings, k=60)`: a list of ids ordered by the sum of `1 / (k + rank)` over the rankings (ranks start at 1), ties by id.
6. **You** implement `rerank(scorer, query, chunks, top)`: call `scorer(query, text)` for each chunk and return the `top` ids by score, highest first, ties by id.
7. **You** implement `two_stage(query, searches, chunks, scorer, candidates=10, top=3)`: each search is a function `search(query)` returning ranked ids; fuse them, keep the first `candidates` ids, re-rank only those and return the `top` ids.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

The [live labs](../../../live/README.md) run code like this against a real model on your own computer or an API. This step is optional and is not checked. Never paste a real key into a lab file.
