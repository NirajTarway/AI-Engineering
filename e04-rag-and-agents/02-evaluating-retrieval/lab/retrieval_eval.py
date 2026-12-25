"""Retrieval metrics."""


def recall_at_k(ranked, relevant, k):
    raise NotImplementedError("relevant found in the top k / all relevant")


def precision_at_k(ranked, relevant, k):
    raise NotImplementedError("relevant in the top k / size of the top k")


def reciprocal_rank(ranked, relevant):
    raise NotImplementedError("1 / rank of the first relevant, else 0")


def evaluate_retriever(retrieve, cases, k):
    raise NotImplementedError("dict with mean recall, precision and mrr")


def failures(retrieve, cases, k):
    raise NotImplementedError("sorted queries with recall 0")
