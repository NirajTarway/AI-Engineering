# E02-02 solutions: Exact and functional checks

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`metrics.py`** (also in [solution/metrics.py](solution/metrics.py))

```python
"""Rule-based evaluation checks."""
import json
import re
from collections import Counter


def normalize(s):
    s = re.sub(r"[^\w\s]", "", s.lower())
    return " ".join(w for w in s.split() if w not in {"a", "an", "the"})


def exact_match(pred, gold):
    return normalize(pred) == normalize(gold)


def token_f1(pred, gold):
    p, g = normalize(pred).split(), normalize(gold).split()
    if not p and not g:
        return 1.0
    shared = sum((Counter(p) & Counter(g)).values())
    if not p or not g or shared == 0:
        return 0.0
    prec, rec = shared / len(p), shared / len(g)
    return 2 * prec * rec / (prec + rec)


def valid_json_keys(text, keys):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return False
    return isinstance(data, dict) and all(k in data for k in keys)


def numeric_close(pred, gold, tol=0.01):
    m = re.search(r"-?\d[\d,]*(?:\.\d+)?", pred)
    if not m:
        return False
    value = float(m.group().replace(",", ""))
    if gold == 0:
        return abs(value) <= tol
    return abs(value - gold) / abs(gold) <= tol


def regex_pass(text, pattern):
    return re.search(pattern, text, re.I) is not None
```

## Exercise notes

- **Exercise 1.** Look for edge cases such as double spaces and trailing punctuation.
- **Exercise 2.** 'The dog bit the man' and 'The man bit the dog' both score 1.0.
- **Exercise 3.** Use `re.fullmatch(r'\d{4}-\d{2}-\d{2}', ...)` and also validate month and day ranges.
- **Exercise 4.** Pass a dict of key to type and use isinstance, taking care that bool is a subclass of int.
- **Exercise 5.** Run it on a copy of a test database, read-only, with a timeout, and compare result sets rather than the SQL text.

**Challenge.** Typical wrongly-passed example: an answer that contains the right keywords in the wrong relationship (negation, swapped roles).

## Quiz answers

1. Formatting differences should not count as errors.
2. It ignores word order and negation.
3. That the keys and values are right.
4. Formatting and rounding differences are not errors.
5. Only in a sandbox.
