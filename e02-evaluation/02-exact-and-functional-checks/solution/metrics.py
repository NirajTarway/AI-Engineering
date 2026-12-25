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
