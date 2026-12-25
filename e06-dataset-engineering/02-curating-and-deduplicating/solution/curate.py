"""Curate a text dataset: exact and near-duplicate removal, quality filter."""
import re


def normalize(text):
    return " ".join(re.sub(r"[^\w\s]", "", text.lower()).split())


def exact_dedupe(rows):
    seen, out = set(), []
    for r in rows:
        k = normalize(r["text"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def shingles(text, n=3):
    words = normalize(text).split()
    if not words:
        return set()
    if len(words) < n:
        return {tuple(words)}
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def jaccard(a, b):
    union = a | b
    return len(a & b) / len(union) if union else 0.0


def drop_near_duplicates(rows, threshold=0.8):
    kept, kept_sh = [], []
    for r in rows:
        sh = shingles(r["text"])
        if all(jaccard(sh, k) < threshold for k in kept_sh):
            kept.append(r)
            kept_sh.append(sh)
    return kept


def quality_filter(rows, min_words=3, max_words=200, banned=()):
    out = []
    for r in rows:
        n = len(r["text"].split())
        low = r["text"].lower()
        if min_words <= n <= max_words and not any(b.lower() in low for b in banned):
            out.append(r)
    return out
