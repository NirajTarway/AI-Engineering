# Lab: Curating and deduplicating

**Goal:** Build exact and near-duplicate removal and a simple quality filter.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `curate.py`.
3. **You** implement `normalize(text)`: lower-case, remove punctuation, collapse spaces.
4. **You** implement `exact_dedupe(rows)`: keep the first row per normalised text. A row is `{"text": ...}`.
5. **You** implement `shingles(text, n=3)`: the set of `n`-word tuples of the normalised words; if there are fewer than `n` words but at least one, a single tuple of all of them; an empty set for no words.
6. **You** implement `jaccard(a, b)`: `|a & b| / |a | b|`, `0.0` if both are empty.
7. **You** implement `drop_near_duplicates(rows, threshold=0.8)`: keep a row unless its Jaccard similarity with an **already kept** row is at least `threshold`.
8. **You** implement `quality_filter(rows, min_words=3, max_words=200, banned=())`: keep rows whose word count is within range and that contain none of the banned strings (case-insensitive).
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
