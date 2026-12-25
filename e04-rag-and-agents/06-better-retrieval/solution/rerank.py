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
