# E07-03 solutions: Caching: exact and semantic

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 7/7). Compare with your own: yours may differ and still pass.

**`cache.py`** (also in [solution/cache.py](solution/cache.py))

```python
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
```

## Exercise notes

- **Exercise 1.** A hit before the TTL, a miss after it.
- **Exercise 2.** Against `what is the refund policy`, `tell me the refund policy` scores 0.6 and `can I get my money back` scores 0, although all three ask the same thing. `can I cancel after dispatch` and `can I cancel before dispatch` score 0.8 and must **not** share an answer. So with the toy embedding no threshold is both useful and safe here; real embeddings behave differently, so measure with yours.
- **Exercise 3.** Add the version string to the tuple.
- **Exercise 4.** Either skip caching personalised answers or put the user id in the key.
- **Exercise 5.** Two different questions whose embeddings are close (for example differing by a negation) collide; add a second check or a higher threshold for sensitive topics.

**Challenge.** Good answers compute saving as hit rate times cost per request, then subtract the cost of wrong answers served from the cache.

## Quiz answers

1. Model, settings and the normalised prompt.
2. So tests control time.
3. How similar a prompt must be to reuse an answer.
4. Stale answers or serving one user's answer to another.
5. Track the hit rate and the saving.
