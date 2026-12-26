"""Toy embeddings with LangChain's interface, so that this lab needs no download. Do not edit.

They only see shared words (E04-01). For real ones, use the model of E10-01: the rest of the
pipeline does not change.
"""
import hashlib
import math
import re

from langchain_core.embeddings import Embeddings

SMALL = set("a an and are at be can do does for from how i in is it my of on or the to we what when who with you your".split())


class ToyEmbeddings(Embeddings):
    def embed_query(self, text):
        v = [0.0] * 256
        for w in re.findall(r"[a-z0-9]+", text.lower()):
            if w not in SMALL:
                h = int(hashlib.md5(w.encode()).hexdigest(), 16)
                v[h % 256] += 1.0 if (h >> 8) % 2 == 0 else -1.0
        n = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / n for x in v]

    def embed_documents(self, texts):
        return [self.embed_query(t) for t in texts]
