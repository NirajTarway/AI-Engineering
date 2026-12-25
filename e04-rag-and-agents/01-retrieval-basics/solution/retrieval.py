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
