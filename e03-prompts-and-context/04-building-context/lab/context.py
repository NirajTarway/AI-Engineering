"""Assemble context under a token budget."""
from fakellm import count_tokens


def dedupe_chunks(chunks):
    raise NotImplementedError("drop repeated text, keep the first")


def pack_context(chunks, budget):
    raise NotImplementedError("by score, skip what does not fit, keep trying")


def order_for_attention(chunks):
    raise NotImplementedError("best first, second best last")


def build_prompt(question, chunks, budget):
    raise NotImplementedError("dedupe, pack, order, format with [id] labels")


def used_fraction(chunks, window):
    raise NotImplementedError("tokens used / window")
