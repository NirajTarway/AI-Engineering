"""Exact and semantic caches."""
from fakellm import cosine, embed


def make_key(model_name, temperature, prompt):
    raise NotImplementedError("(model_name, temperature, normalised prompt)")


class ExactCache:
    def __init__(self, ttl, clock):
        self.ttl, self.clock = ttl, clock
        self.hits = 0
        self.misses = 0
        self._store = {}

    def set(self, key, value):
        raise NotImplementedError("store with the current time")

    def get(self, key):
        raise NotImplementedError("value, or None on a miss or expiry; count hits and misses")

    def hit_rate(self):
        raise NotImplementedError("hits / lookups")


class SemanticCache:
    def __init__(self, threshold=0.9):
        self.threshold = threshold
        self._items = []

    def add(self, prompt, answer):
        raise NotImplementedError("store (embedding, answer)")

    def lookup(self, prompt):
        raise NotImplementedError("best answer at or above the threshold, else None")


def cached_call(cache, key, call):
    raise NotImplementedError("(value, hit)")
