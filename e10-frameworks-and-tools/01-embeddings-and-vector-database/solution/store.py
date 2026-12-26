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
