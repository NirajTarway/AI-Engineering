"""Exact and semantic caches."""
from fakellm import cosine, embed


def make_key(model_name, temperature, prompt):
    return (model_name, temperature, " ".join(prompt.lower().split()))


class ExactCache:
    def __init__(self, ttl, clock):
        self.ttl, self.clock = ttl, clock
        self.hits = 0
        self.misses = 0
        self._store = {}

    def set(self, key, value):
        self._store[key] = (value, self.clock())

    def get(self, key):
        entry = self._store.get(key)
        if entry is None or self.clock() - entry[1] >= self.ttl:
            self.misses += 1
            return None
        self.hits += 1
        return entry[0]

    def hit_rate(self):
        total = self.hits + self.misses
        return self.hits / total if total else 0.0


class SemanticCache:
    def __init__(self, threshold=0.9):
        self.threshold = threshold
        self._items = []

    def add(self, prompt, answer):
        self._items.append((embed(prompt), answer))

    def lookup(self, prompt):
        q = embed(prompt)
        best, best_sim = None, -1.0
        for vec, answer in self._items:
            sim = cosine(q, vec)
            if sim > best_sim:
                best, best_sim = answer, sim
        return best if best_sim >= self.threshold else None


def cached_call(cache, key, call):
    value = cache.get(key)
    if value is not None:
        return value, True
    value = call()
    cache.set(key, value)
    return value, False
