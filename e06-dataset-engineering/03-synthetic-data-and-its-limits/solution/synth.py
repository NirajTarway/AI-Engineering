"""Template-based synthetic data, with diversity and contamination checks."""
import itertools
import re


def _norm(text):
    return " ".join(re.sub(r"[^\w\s]", "", text.lower()).split())


def fill_template(template, values):
    return re.sub(r"\{(\w+)\}", lambda m: str(values[m.group(1)]), template)


def generate(templates, slots, limit=None):
    out = set()
    for t in templates:
        names = list(dict.fromkeys(re.findall(r"\{(\w+)\}", t)))
        for combo in itertools.product(*(slots[n] for n in names)):
            out.add(fill_template(t, dict(zip(names, combo))))
    result = sorted(out)
    return result[:limit] if limit is not None else result


def distinct_ratio(texts):
    if not texts:
        return 0.0
    return len({_norm(t) for t in texts}) / len(texts)


def contaminated(synthetic, real_eval):
    real = {_norm(t) for t in real_eval}
    return sorted(t for t in synthetic if _norm(t) in real)


def check_synthetic(synthetic, real_eval, min_distinct=0.9):
    reasons = []
    if distinct_ratio(synthetic) < min_distinct:
        reasons.append("low diversity")
    if contaminated(synthetic, real_eval):
        reasons.append("contaminated")
    return {"ok": not reasons, "reasons": reasons}
