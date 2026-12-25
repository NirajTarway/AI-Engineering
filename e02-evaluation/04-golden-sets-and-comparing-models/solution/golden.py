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
