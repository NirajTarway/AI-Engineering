# E06-02 solutions: Curating and deduplicating

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`curate.py`** (also in [solution/curate.py](solution/curate.py))

```python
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
```

## Exercise notes

- **Exercise 1.** Include a pair of rows that differ only in punctuation.
- **Exercise 2.** Copies with small edits score high. Paraphrases can score anywhere down to 0, because shingles compare wording, not meaning, so this method will not find them. Read the pairs just above and just below your threshold.
- **Exercise 3.** Compute shingles once for the evaluation set and compare each training row to them.
- **Exercise 4.** A smaller `n` makes texts look more alike; a larger `n` less alike.
- **Exercise 5.** MinHash keeps a small signature per text such that the chance two signatures agree at a position equals their Jaccard similarity; bucket by signature parts to find candidates only.

**Challenge.** A good answer reports a count and a handful of example pairs, and removes the overlapping rows from the training side.

## Quiz answers

1. Word order matters, so sequences compare better than sets of words.
2. Shared items divided by all distinct items.
3. You, after inspecting pairs.
4. To avoid leakage that inflates scores.
5. It grows with the square of the number of rows.
