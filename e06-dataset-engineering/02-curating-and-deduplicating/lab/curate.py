"""Curate a text dataset: exact and near-duplicate removal, quality filter."""
import re


def normalize(text):
    raise NotImplementedError("lower-case, drop punctuation, collapse spaces")


def exact_dedupe(rows):
    raise NotImplementedError("first row per normalised text")


def shingles(text, n=3):
    raise NotImplementedError("set of n-word tuples")


def jaccard(a, b):
    raise NotImplementedError("|a & b| / |a | b|")


def drop_near_duplicates(rows, threshold=0.8):
    raise NotImplementedError("keep a row unless similar to a kept row")


def quality_filter(rows, min_words=3, max_words=200, banned=()):
    raise NotImplementedError("word count in range and no banned strings")
