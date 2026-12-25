# E03-04 solutions: Building context

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`context.py`** (also in [solution/context.py](solution/context.py))

```python
"""Assemble context under a token budget."""
from fakellm import count_tokens


def dedupe_chunks(chunks):
    seen, out = set(), []
    for c in chunks:
        key = " ".join(c["text"].lower().split())
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def pack_context(chunks, budget):
    chosen, total = [], 0
    for c in sorted(chunks, key=lambda c: -c["score"]):
        size = count_tokens(c["text"])
        if total + size <= budget:
            chosen.append(c)
            total += size
    return chosen


def order_for_attention(chunks):
    if len(chunks) < 3:
        return list(chunks)
    return [chunks[0]] + list(chunks[2:]) + [chunks[1]]


def build_prompt(question, chunks, budget):
    picked = order_for_attention(pack_context(dedupe_chunks(chunks), budget))
    lines = [f"[{c['id']}] {c['text']}" for c in picked]
    return "\n".join(lines + [f"Question: {question}"])


def used_fraction(chunks, window):
    return sum(count_tokens(c["text"]) for c in chunks) / window
```

## Exercise notes

- **Exercise 1.** Budget 10 gives only D; 30 gives A; 100 gives all four.
- **Exercise 2.** Normalise case and spaces before comparing.
- **Exercise 3.** Add `if c['score'] < minimum: continue`.
- **Exercise 4.** With budget 40, stopping at B would give only A (25 tokens) and waste 15 tokens that C would use.
- **Exercise 5.** Track a per-source counter while choosing.

**Challenge.** Good answers run the golden set at several budgets and pick the smallest that keeps the pass rate.

## Quiz answers

1. A smaller later chunk may still fit.
2. Copies waste budget.
3. At the start (and the second best at the end).
4. So answers can cite sources.
5. No: it can reduce accuracy and raises cost and latency.
