"""Better retrieval: rewrite the query, fuse rankings, re-rank candidates."""


def rewrite_query(model, history, question):
    raise NotImplementedError("no history: return the question; else ask the model for a stand-alone question")


def filter_meta(chunks, **want):
    raise NotImplementedError("keep chunks whose meta matches every wanted value")


def rrf(rankings, k=60):
    raise NotImplementedError("ids by the sum of 1 / (k + rank), ties by id")


def rerank(scorer, query, chunks, top):
    raise NotImplementedError("score each (query, text) pair; best ids first")


def two_stage(query, searches, chunks, scorer, candidates=10, top=3):
    raise NotImplementedError("search, fuse, cut to `candidates`, re-rank, cut to `top`")
