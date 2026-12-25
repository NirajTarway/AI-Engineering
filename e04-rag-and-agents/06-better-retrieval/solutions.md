# E04-06 solutions: Better retrieval: rewrite, fuse, re-rank

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`rerank.py`** (also in [solution/rerank.py](solution/rerank.py))

```python
"""Better retrieval: rewrite the query, fuse rankings, re-rank candidates."""


def rewrite_query(model, history, question):
    if not history:
        return question  # it already stands alone: save the call
    prompt = ("Rewrite the last question so that it can be understood without the conversation. "
              "Keep every name, number and negation. Reply with the question only.\n"
              + "\n".join(history) + f"\nLast question: {question}")
    return model.complete(prompt).text.strip() or question


def filter_meta(chunks, **want):
    missing = object()  # so that a wanted value of None never matches an absent field
    return [c for c in chunks if all(c["meta"].get(k, missing) == v for k, v in want.items())]


def rrf(rankings, k=60):
    points = {}
    for ranking in rankings:
        for rank, cid in enumerate(ranking, 1):
            points[cid] = points.get(cid, 0.0) + 1 / (k + rank)
    return sorted(points, key=lambda cid: (-points[cid], cid))


def rerank(scorer, query, chunks, top):
    scored = [(-scorer(query, c["text"]), c["id"]) for c in chunks]
    return [cid for _, cid in sorted(scored)][:top]


def two_stage(query, searches, chunks, scorer, candidates=10, top=3):
    first = rrf([search(query) for search in searches])[:candidates]
    by_id = {c["id"]: c for c in chunks}
    return rerank(scorer, query, [by_id[cid] for cid in first if cid in by_id], top)
```

## Exercise notes

- **Exercise 1.** c1: 1 + 1/2 = 1.5. c3: 1/3 + 1 = 1.333. c2: 0.5. c4: 0.333. The order is the same here, but the gaps are much larger.
- **Exercise 2.** Good examples use "it", "that one", "and for ...?". The stand-alone version names the thing.
- **Exercise 3.** Give the correct chunk an id that neither search returns. `two_stage` never sees its text.
- **Exercise 4.** Five questions are far too few for a claim (E02-04). The habit of looking for what got worse is the point.
- **Exercise 5.** Compare `re.findall(r"\d+", ...)` on both strings. Log each time the fallback is used.

**Challenge.** Rewriting (400 ms) breaks the budget alone: skip it unless the question depends on the conversation, and accept slower follow-ups or use a faster model. The two searches can run in parallel (40 ms), which leaves 260 ms: at most 32 candidates at 8 ms each, or fewer to leave some room.

## Quiz answers

1. Their scores use different scales; positions are comparable.
2. First stage: recall, get the chunk into the candidates. Re-ranker: bring it to the top.
3. It only reorders the candidates; a missed chunk is not among them.
4. When the question already stands alone, for example when there is no history.
5. Otherwise the top k may be full of chunks that are then removed, and little is left.
