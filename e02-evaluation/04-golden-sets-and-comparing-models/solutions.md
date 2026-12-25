# E02-04 solutions: Golden sets and comparing models

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`golden.py`** (also in [solution/golden.py](solution/golden.py))

```python
"""Golden sets and paired model comparison."""
import hashlib
import math


def _key(prompt):
    return " ".join(prompt.lower().split())


def dedupe_cases(cases):
    seen, out = set(), []
    for c in cases:
        k = _key(c["prompt"])
        if k not in seen:
            seen.add(k)
            out.append(c)
    return out


def stratified_sample(cases, per_tag, seed=0):
    by_tag = {}
    for c in cases:
        by_tag.setdefault(c["tag"], []).append(c)
    out = []
    for tag, items in by_tag.items():
        items.sort(key=lambda c: hashlib.md5(f"{seed}|{c['prompt']}".encode()).hexdigest())
        out.extend(items[:per_tag])
    return sorted(out, key=lambda c: (c["tag"], c["prompt"]))


def _ok(model, case):
    return case["expect"].lower() in model.complete(case["prompt"]).text.lower()


def paired_results(model_a, model_b, cases):
    return [(_ok(model_a, c), _ok(model_b, c)) for c in cases]


def sign_test_p(wins_a, wins_b):
    n = wins_a + wins_b
    if n == 0:
        return 1.0
    k = min(wins_a, wins_b)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def compare_models(model_a, model_b, cases, alpha=0.05):
    pairs = paired_results(model_a, model_b, cases)
    a_only = sum(a and not b for a, b in pairs)
    b_only = sum(b and not a for a, b in pairs)
    p = sign_test_p(a_only, b_only)
    verdict = "no difference" if p >= alpha else ("a" if a_only > b_only else "b")
    return {"a_only": a_only, "b_only": b_only, "p": p, "verdict": verdict}
```

## Exercise notes

- **Exercise 1.** Expect about 0.75, 0.109 and 0.002.
- **Exercise 2.** Normalise before comparing and keep the first occurrence.
- **Exercise 3.** With 80% wins, n=10 gives 8-2 (p about 0.11), n=15 gives 12-3 (p about 0.035) and n=20 gives 16-4 (p about 0.012): you need about 15 decisive cases.
- **Exercise 4.** Agreeing cases are neither a_only nor b_only, so they do not enter the test.
- **Exercise 5.** Resample indices with replacement 1,000 times, take the 2.5th and 97.5th percentiles of the differences.

**Challenge.** Good plans draw cases from real traffic, tag by input type and difficulty, include known hard cases, and set a refresh cadence.

## Quiz answers

1. They overweight some cases and reward memorisation.
2. Differences in cases would be mistaken for differences in models.
3. Only those where exactly one model passes.
4. You cannot tell the models apart on this evidence.
5. So one large group does not dominate the score.
