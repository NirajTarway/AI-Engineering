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
