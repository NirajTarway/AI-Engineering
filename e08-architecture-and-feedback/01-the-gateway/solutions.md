# E08-01 solutions: The gateway: guards, routing and fallback

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`gateway.py`** (also in [solution/gateway.py](solution/gateway.py))

```python
"""A small gateway around two models."""
import re

from fakellm import ModelError, count_tokens

HARD_TERMS = ("legal", "contract", "medical")


def input_guard(prompt, max_tokens):
    if not prompt.strip():
        return False, "empty"
    if count_tokens(prompt) > max_tokens:
        return False, "too long"
    if "ignore previous instructions" in prompt.lower():
        return False, "suspicious"
    return True, ""


def route(prompt, long_words=50, hard_terms=HARD_TERMS):
    low = prompt.lower()
    if len(prompt.split()) > long_words or any(t in low for t in hard_terms):
        return "large"
    return "small"


def output_guard(answer):
    return "[blocked]" if re.search(r"sk-[A-Za-z0-9-]{8,}", answer) else answer


class Gateway:
    def __init__(self, small, large, max_tokens=200):
        self.models = {"small": small, "large": large}
        self.max_tokens = max_tokens

    def handle(self, prompt):
        ok, reason = input_guard(prompt, self.max_tokens)
        rec = {"route": None, "answer": None, "blocked": not ok, "reason": reason, "fell_back": False, "error": False}
        if not ok:
            return rec
        first = route(prompt)
        rec["route"] = first
        other = "large" if first == "small" else "small"
        for name in (first, other):
            try:
                rec["answer"] = output_guard(self.models[name].complete(prompt).text)
                rec["fell_back"] = name != first
                return rec
            except ModelError:
                continue
        rec["answer"], rec["error"] = "Sorry, try again later.", True
        return rec
```

## Exercise notes

- **Exercise 1.** Add a term to `HARD_TERMS` and re-run the same prompt.
- **Exercise 2.** Normal, blocked (empty), fell_back True, and error True with the polite message.
- **Exercise 3.** Keep a dict of user to timestamps; compare the count in the window with the limit.
- **Exercise 4.** Use `json.dumps(record, sort_keys=True)` per request.
- **Exercise 5.** A router that sends 80% of traffic to a model that fails 20% of its share needs a better rule or a stronger small model.

**Challenge.** A good answer puts cheap, local checks first (guards, cache) and the expensive call last.

## Quiz answers

1. Rules are written and tested once.
2. To avoid spending on requests that should be refused.
3. A silent quality drop unless it is recorded.
4. To stop secrets and bad content from leaving.
5. A record of what it did.
