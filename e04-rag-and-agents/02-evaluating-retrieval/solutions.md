# E04-02 solutions: Evaluating retrieval

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 7/7). Compare with your own: yours may differ and still pass.

**`retrieval_eval.py`** (also in [solution/retrieval_eval.py](solution/retrieval_eval.py))

```python
"""Retrieval metrics."""


def recall_at_k(ranked, relevant, k):
    rel = set(relevant)
    if not rel:
        return 0.0
    return len(rel & set(ranked[:k])) / len(rel)


def precision_at_k(ranked, relevant, k):
    top = ranked[:k]
    if not top:
        return 0.0
    return len(set(relevant) & set(top)) / len(top)


def reciprocal_rank(ranked, relevant):
    rel = set(relevant)
    for i, r in enumerate(ranked, 1):
        if r in rel:
            return 1 / i
    return 0.0


def evaluate_retriever(retrieve, cases, k):
    if not cases:
        return {"recall": 0.0, "precision": 0.0, "mrr": 0.0}
    rows = [(retrieve(c["query"], k), c["relevant"]) for c in cases]
    n = len(rows)
    return {
        "recall": sum(recall_at_k(r, rel, k) for r, rel in rows) / n,
        "precision": sum(precision_at_k(r, rel, k) for r, rel in rows) / n,
        "mrr": sum(reciprocal_rank(r, rel) for r, rel in rows) / n,
    }


def failures(retrieve, cases, k):
    return sorted(c["query"] for c in cases if recall_at_k(retrieve(c["query"], k), c["relevant"], k) == 0)
```

## Exercise notes

- **Exercise 1.** Recall never decreases as k grows.
- **Exercise 2.** Let 20 chunks be relevant and all of the top 3 be among them: precision@3 is 1.0 and recall@3 is 3/20 = 0.15.
- **Exercise 3.** Use the keyword, vector and hybrid scoring from the previous lesson to build `retrieve`.
- **Exercise 4.** Hit rate is the share of cases with recall greater than 0.
- **Exercise 5.** Raising k keeps every chunk already found, so recall can only rise or stay the same. But more chunks add noise and cost, and may push the key fact into the middle of the context.

**Challenge.** Good answers pair the two settings case by case and count the questions where exactly one of them succeeds.

## Quiz answers

1. The share of relevant chunks found in the top k.
2. The mean of 1/rank of the first relevant chunk.
3. To tell retrieval faults from generation faults.
4. A question with recall 0 at k.
5. By what the prompt can hold.
