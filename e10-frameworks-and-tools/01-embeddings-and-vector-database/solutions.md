# E10-01 solutions: Real embeddings and a vector database

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`store.py`** (also in [solution/store.py](solution/store.py))

```python
"""A small document store on Chroma, a vector database."""
import hashlib

import chromadb


def open_collection(path, model_name):
    """Open (or create) the collection "docs" in the folder `path`, for cosine distance.

    Store `model_name` in the collection's metadata when you create it. If the collection
    exists and was made with another model, raise ValueError: vectors of two models cannot
    be compared.
    """
    client = chromadb.PersistentClient(path=str(path))
    if "docs" in [getattr(c, "name", c) for c in client.list_collections()]:
        col = client.get_collection("docs", embedding_function=None)
        made_with = (col.metadata or {}).get("model")
        if made_with != model_name:
            raise ValueError(f"this index was made with {made_with}, not with {model_name}: build a new one")
        return col
    return client.create_collection("docs", embedding_function=None, metadata={"model": model_name},
                                    configuration={"hnsw": {"space": "cosine"}})


def content_hash(text):
    """A short fingerprint of a text. Given."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def sync(col, docs, embed):
    """Make the collection equal to `docs`: {id: {"text": ..., "topic": ...}}.

    Embed only new and changed texts, and delete what is gone. Keep "topic" and the content
    hash as metadata. A new topic for the same text is a change too, but needs no new embedding.
    Return {"added": [...], "updated": [...], "deleted": [...]}, each list sorted.
    """
    have = col.get(include=["metadatas"])
    old = dict(zip(have["ids"], have["metadatas"]))
    new = {i: {"topic": d["topic"], "hash": content_hash(d["text"])} for i, d in docs.items()}
    added = sorted(new.keys() - old.keys())
    deleted = sorted(old.keys() - new.keys())
    updated = sorted(i for i in new.keys() & old.keys() if new[i] != old[i])
    to_embed = added + [i for i in updated if new[i]["hash"] != old[i]["hash"]]
    if to_embed:
        col.upsert(ids=to_embed, embeddings=embed([docs[i]["text"] for i in to_embed]),
                   documents=[docs[i]["text"] for i in to_embed], metadatas=[new[i] for i in to_embed])
    only_meta = [i for i in updated if i not in to_embed]
    if only_meta:
        col.update(ids=only_meta, metadatas=[new[i] for i in only_meta])
    if deleted:
        col.delete(ids=deleted)
    return {"added": added, "updated": updated, "deleted": deleted}


def search(col, embed, question, k=3, topic=None):
    """The k nearest texts as (id, similarity, text), the most similar first.

    Similarity is 1 minus the cosine distance, rounded to 3 decimals. With `topic`, search
    only inside that topic. An empty collection gives an empty list.
    """
    found = col.query(query_embeddings=embed([question]), n_results=k, include=["documents", "distances"],
                      where={"topic": topic} if topic else None)
    return [(i, round(1 - d, 3), t) for i, d, t in zip(found["ids"][0], found["distances"][0], found["documents"][0])]


def best_threshold(scored):
    """The similarity limit that makes the fewest mistakes on labelled pairs.

    `scored` is a list of (similarity, relevant). A text is accepted if its similarity is at
    least the limit. Try every similarity in the list as a limit. If two limits are equally
    good, take the higher one: showing nothing is safer than showing a wrong text.
    """
    def mistakes(limit):
        return sum((s >= limit) != relevant for s, relevant in scored)

    return min(sorted({s for s, _ in scored}, reverse=True), key=mistakes)
```

## Exercise notes

- **Exercise 1.** `refund` 0.024, `cats` 0.005, `cancel` -0.008, `ship` -0.031. All are near 0: the shop has nothing on the subject, but the search still returns four texts.
- **Exercise 2.** 0.933. Dates, numbers and "not" hardly move the vector. For questions such as "is it Monday or Tuesday?" let the model read the passage, or use a normal database field.
- **Exercise 3.** The number grows by 1 for the changed text. A search adds 1 more, because the question is embedded, too.
- **Exercise 4.** Distance 0.921 for a pair whose similarity is 0.539. The default is squared L2. For vectors of length 1 it equals `2 - 2 * similarity`, and 2 - 2 x 0.539 = 0.922 (the last digit is rounding).
- **Exercise 5.** 0.379 with the sentence at the beginning, 0.120 at the end, and also 0.120 for the filler without the sentence: at the end it was never read. The sentence alone gets 0.637. Short, focused chunks are found better than long ones.

**Challenge.** Usually easier: backups, access rights and joins with other data. Usually harder: tuning the index, and a second system to run if it is not the database you had.

## Quiz answers

1. It returns the nearest vectors, however far away they are.
2. The name (and version) of the embedding model.
3. No. Both texts are about the same thing, and that is what the numbers measure.
4. Otherwise the nearest k may all be removed by the filter, or a forbidden text may slip through.
5. It is cut off after 256 tokens and cannot be found.
