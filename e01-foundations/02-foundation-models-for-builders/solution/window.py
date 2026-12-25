"""Token budgets and temperature."""
import math

from fakellm import count_tokens


def fits(parts, window, reserve):
    return sum(count_tokens(p) for p in parts) + reserve <= window


def truncate_to_budget(text, budget):
    words = text.split()
    while words and count_tokens(" ".join(words)) > budget:
        words.pop()
    return " ".join(words)


def softmax_with_temperature(scores, t):
    if t <= 0:
        raise ValueError("temperature must be positive")
    top = max(scores)
    exps = [math.exp((s - top) / t) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def pick(scores, t=1.0):
    probs = softmax_with_temperature(scores, t)
    return probs.index(max(probs))
