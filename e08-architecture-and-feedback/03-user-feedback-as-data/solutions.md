# E08-03 solutions: User feedback as data

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`feedback.py`** (also in [solution/feedback.py](solution/feedback.py))

```python
"""Turn user feedback into evaluation candidates."""
import re

SIGNALS = {"thumbs_up": 1.0, "copy": 0.5, "thumbs_down": -1.0, "regenerate": -0.5, "edit": -0.5}


def signal(event):
    return SIGNALS[event["kind"]]


def net_scores(events):
    scores = {}
    for e in events:
        scores[e["answer_id"]] = scores.get(e["answer_id"], 0.0) + signal(e)
    return scores


def satisfaction_rate(events):
    up = sum(e["kind"] == "thumbs_up" for e in events)
    down = sum(e["kind"] == "thumbs_down" for e in events)
    return up / (up + down) if up + down else None


def candidate_cases(events, threshold=-1.0):
    scores = net_scores(events)
    seen, cases = set(), []
    for e in events:
        if scores[e["answer_id"]] > threshold:
            continue
        key = " ".join(e["prompt"].lower().split())
        if key in seen:
            continue
        seen.add(key)
        cases.append({"prompt": e["prompt"], "bad_answer": e["answer"], "tag": "feedback"})
    return sorted(cases, key=lambda c: c["prompt"])


def needs_privacy_review(case):
    text = case["prompt"] + " " + case.get("bad_answer", "")
    return bool(re.search(r"\S+@\S+", text) or re.search(r"sk-[A-Za-z0-9-]{8,}", text))
```

## Exercise notes

- **Exercise 1.** Include a mix of explicit and implicit events.
- **Exercise 2.** Lowering the weight of `regenerate` makes marginal answers disappear from the candidates.
- **Exercise 3.** Reuse the patterns from `needs_privacy_review` in `re.sub`.
- **Exercise 4.** Pick every k-th unreviewed answer, or use a hash of the id.
- **Exercise 5.** Suppose answers get worse and disappointed users stop using the product. The voters who remain are the ones it still serves well, so 60 up and 40 down (0.60) becomes 45 up and 15 down (0.75) while quality fell. Watch the number of voters and a random sample as well as the rate.

**Challenge.** A good loop keeps a held-out evaluation set that feedback never touches, so improvements are measured honestly.

## Quiz answers

1. Copy (positive) and regenerate or edit (negative).
2. Few people vote and they are not representative.
3. Candidate cases, after redaction.
4. User text can contain private data and secrets.
5. The held-out evaluation set.
