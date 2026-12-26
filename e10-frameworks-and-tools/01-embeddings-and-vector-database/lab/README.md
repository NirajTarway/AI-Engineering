# Lab: Real embeddings and a vector database

**Goal:** Build a small document store on a real vector database, with a real embedding model.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`embedder.py` holds the embedding model; **do not edit it**. The first run downloads about 80 MB to a cache folder in your home directory; after that the lab works offline.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `open_collection(path, model_name)`: a `chromadb.PersistentClient`, a collection `docs` for cosine distance, and the model's name in its metadata. Another model later is a `ValueError`.
3. **You** implement `sync(col, docs, embed)`: add, update and delete so that the collection equals `docs`. Embed only texts whose hash is new. This is the index sync of E09-06 on a real database.
4. **You** implement `search(col, embed, question, k, topic)`: id, similarity and text, with an optional topic filter that the *database* applies.
5. **You** implement `best_threshold(scored)`: the limit with the fewest mistakes on labelled pairs.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `store.py`.
