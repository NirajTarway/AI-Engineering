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
