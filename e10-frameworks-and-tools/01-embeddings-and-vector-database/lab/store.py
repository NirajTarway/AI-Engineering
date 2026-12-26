"""A small document store on Chroma, a vector database."""
import hashlib

import chromadb


def open_collection(path, model_name):
    """Open (or create) the collection "docs" in the folder `path`, for cosine distance.

    Store `model_name` in the collection's metadata when you create it. If the collection
    exists and was made with another model, raise ValueError: vectors of two models cannot
    be compared.
    """
    raise NotImplementedError


def content_hash(text):
    """A short fingerprint of a text. Given."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def sync(col, docs, embed):
    """Make the collection equal to `docs`: {id: {"text": ..., "topic": ...}}.

    Embed only new and changed texts, and delete what is gone. Keep "topic" and the content
    hash as metadata. A new topic for the same text is a change too, but needs no new embedding.
    Return {"added": [...], "updated": [...], "deleted": [...]}, each list sorted.
    """
    raise NotImplementedError


def search(col, embed, question, k=3, topic=None):
    """The k nearest texts as (id, similarity, text), the most similar first.

    Similarity is 1 minus the cosine distance, rounded to 3 decimals. With `topic`, search
    only inside that topic. An empty collection gives an empty list.
    """
    raise NotImplementedError


def best_threshold(scored):
    """The similarity limit that makes the fewest mistakes on labelled pairs.

    `scored` is a list of (similarity, relevant). A text is accepted if its similarity is at
    least the limit. Try every similarity in the list as a limit. If two limits are equally
    good, take the higher one: showing nothing is safer than showing a wrong text.
    """
    raise NotImplementedError
