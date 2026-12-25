"""Chunking and ranking: keyword, vector and hybrid."""
import re

from fakellm import cosine, embed


def chunk_text(text, size, overlap):
    raise NotImplementedError("windows of size words, step size - overlap; ValueError if overlap >= size")


def keyword_scores(query, docs):
    raise NotImplementedError("share of distinct query words found in each doc")


def vector_scores(query, docs):
    raise NotImplementedError("cosine(embed(query), embed(doc))")


def hybrid_scores(query, docs, alpha=0.5):
    raise NotImplementedError("alpha * vector + (1 - alpha) * keyword")


def top_k(scores, k):
    raise NotImplementedError("indices of the k best, ties to the lower index")
