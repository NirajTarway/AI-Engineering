# E06-04 solutions: Annotation and agreement

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`annot.py`** (also in [solution/annot.py](solution/annot.py))

```python
"""Annotator agreement."""
from collections import Counter


def agreement_rate(a, b):
    if not a:
        return 0.0
    return sum(x == y for x, y in zip(a, b)) / len(a)


def cohen_kappa(a, b):
    n = len(a)
    if n == 0:
        return 0.0
    po = agreement_rate(a, b)
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[k] / n) * (cb[k] / n) for k in set(ca) | set(cb))
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def disagreements(a, b):
    return [i for i, (x, y) in enumerate(zip(a, b)) if x != y]


def majority_label(labels):
    top = Counter(labels).most_common(2)
    if not top:
        return None
    if len(top) == 2 and top[0][1] == top[1][1]:
        return None
    return top[0][0]


def resolve(annotations):
    final = [majority_label(list(col)) for col in zip(*annotations)]
    return final, [i for i, x in enumerate(final) if x is None]


def kappa_band(k):
    if k < 0:
        return "poor"
    for limit, name in [(0.2, "slight"), (0.4, "fair"), (0.6, "moderate"), (0.8, "substantial")]:
        if k < limit:
            return name
    return "almost perfect"
```

## Exercise notes

- **Exercise 1.** Most first rounds land between fair and substantial.
- **Exercise 2.** With 95% of items in one class and both annotators saying 'a' nearly always, raw agreement is high and kappa is near 0.
- **Exercise 3.** Guidelines improve when each label has a definition, an example and a near-miss example.
- **Exercise 4.** Ties appear whenever two annotators disagree on an item with only two annotators; use three.
- **Exercise 5.** Use a distance-based penalty: `1 - |a-b|/(max-min)` per item as partial agreement.

**Challenge.** A good report lists each disagreement with the rule that would have settled it.

## Quiz answers

1. Chance agreement can be high on unbalanced labels.
2. Agreement at chance level.
3. Unclear guidelines.
4. Send it to a person (or add an annotator).
5. To fix the guideline before labelling many items.
