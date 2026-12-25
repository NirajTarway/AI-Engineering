# Lab: Caching: exact and semantic

**Goal:** Build exact and semantic caches and a wrapper that counts hits.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/7).
2. **You** open `cache.py`.
3. **You** implement `make_key(model_name, temperature, prompt)`: a tuple `(model_name, temperature, normalised prompt)` where the prompt is lower-cased with single spaces.
4. **You** implement `ExactCache(ttl, clock)`: `set(key, value)` stores with the current `clock()` time; `get(key)` returns the value, or `None` on a miss or when `clock() - stored_at >= ttl` (expired; an entry is still valid just before `ttl`); it counts `hits` and `misses`; `hit_rate()` is `hits / (hits + misses)` (`0.0` with no lookups).
5. **You** implement `SemanticCache(threshold)`: `add(prompt, answer)` stores `(embed(prompt), answer)`; `lookup(prompt)` returns the answer with the highest cosine similarity if it is at least `threshold`, else `None`.
6. **You** implement `cached_call(cache, key, call)`: `value = cache.get(key)`; on a miss call `call()` and `cache.set(key, result)`; return `(value, hit)`.
7. **Run** `python check.py` until 7/7.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
