"""Abstain, cite and verify."""
import re


def drop_stale(chunks, now, max_age_days):
    raise NotImplementedError("keep chunks with now - updated <= max_age_days")


def cited_ids(text):
    raise NotImplementedError("ids written as [id], in order, no duplicates")


def hallucinated_citations(cited, chunks):
    raise NotImplementedError("cited ids that are not in chunks, sorted")


def answer_with_citations(model, question, chunks, min_score=0.5):
    raise NotImplementedError("abstain without a model call if nothing scores high enough")
