# E08-02 solutions: Observability for LLM apps

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`trace.py`** (also in [solution/trace.py](solution/trace.py))

```python
"""Traces, redaction and summaries."""
import json
import math
import re

SENSITIVE = ("key", "secret", "token", "password")
SAFE = {"tokens", "input_tokens", "output_tokens"}  # counts we need, although "token" is in the name


def make_span(name, start, end, **attrs):
    return {"name": name, "start": start, "end": end, "attrs": attrs}


def _clean(value):
    if isinstance(value, str):
        value = re.sub(r"sk-[A-Za-z0-9-]{8,}", "[REDACTED]", value)
        return re.sub(r"\S+@\S+", "[email]", value)
    return value


def redact(attrs):
    out = {}
    for k, v in attrs.items():
        hide = k.lower() not in SAFE and any(s in k.lower() for s in SENSITIVE)
        out[k] = "[REDACTED]" if hide else _clean(v)
    return out


class Trace:
    def __init__(self):
        self.spans = []

    def add(self, span):
        self.spans.append(span)

    def total_ms(self):
        if not self.spans:
            return 0
        return max(s["end"] for s in self.spans) - min(s["start"] for s in self.spans)

    def slowest(self):
        if not self.spans:
            return None
        return max(self.spans, key=lambda s: s["end"] - s["start"])["name"]

    def to_json_line(self):
        spans = [dict(s, attrs=redact(s["attrs"])) for s in self.spans]
        return json.dumps({"spans": spans}, sort_keys=True)


def summarize_traces(traces):
    n = len(traces)
    if n == 0:
        return {"count": 0, "error_rate": 0.0, "p95_ms": 0, "mean_tokens": 0.0}
    errors = sum(any(s["attrs"].get("error") for s in t.spans) for t in traces)
    totals = sorted(t.total_ms() for t in traces)
    p95 = totals[math.ceil(0.95 * n) - 1]
    tokens = sum(s["attrs"].get("tokens", 0) for t in traces for s in t.spans)
    return {"count": n, "error_rate": errors / n, "p95_ms": p95, "mean_tokens": tokens / n}
```

## Exercise notes

- **Exercise 1.** Total time spans from the first start to the last end, not the sum of spans.
- **Exercise 2.** Look for keys and values such as emails and tokens.
- **Exercise 3.** Put `prompt_version` and `model` in attrs and filter lines by them.
- **Exercise 4.** Reuse the nearest-rank percentile.
- **Exercise 5.** Hash the id, take it modulo 100 and keep if below 10, always keeping errors.

**Challenge.** A good policy stores identifiers and measurements by default and full text only with consent and a short retention.

## Quiz answers

1. One timed step with attributes.
2. Logs spread secrets widely and last long.
3. To tie behaviour to the exact prompt that ran.
4. Spans can overlap and there can be gaps.
5. The tail shows what users feel.
