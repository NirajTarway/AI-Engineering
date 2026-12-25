# E01-01 solutions: From ML engineering to AI engineering

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 7/7). Compare with your own: yours may differ and still pass.

**`compare.py`** (also in [solution/compare.py](solution/compare.py))

```python
"""Baseline first: decide whether a model earns its place."""
import re

POSITIVE = {"great", "love", "thanks", "excellent", "helpful"}
NEGATIVE = {"broken", "refund", "angry", "terrible", "late"}
CASES = [
    ("Great support, thanks", "positive"),
    ("My order is late and I am angry", "negative"),
    ("Please send the invoice", "neutral"),
    ("I love the new design", "positive"),
    ("The app is broken again", "negative"),
    ("What time do you open?", "neutral"),
    ("Not great, honestly", "negative"),
    ("Excellent, very helpful", "positive"),
    ("Can I get a refund?", "negative"),
    ("Thanks, but still waiting", "neutral"),
]


def accuracy(preds, labels):
    if not labels:
        return 0.0
    return sum(p == l for p, l in zip(preds, labels)) / len(labels)


def rules_baseline(text):
    words = set(re.findall(r"[a-z]+", text.lower()))
    if words & POSITIVE:
        return "positive"
    if words & NEGATIVE:
        return "negative"
    return "neutral"


def evaluate(predict, cases):
    return accuracy([predict(t) for t, _ in cases], [l for _, l in cases])


def should_use_model(baseline_acc, model_acc, min_gain=0.05):
    return round(model_acc - baseline_acc, 6) >= min_gain
```

## Exercise notes

- **Exercise 1.** The baseline scores 0.8 to start. Removing `refund` or `broken` costs one case, so the score falls to 0.7: one example moves it by ten points, which shows how noisy ten examples are. Removing `late` changes nothing, because that message also contains `angry`: a test set can be blind to a change.
- **Exercise 2.** Check that your own labels are ones you would defend.
- **Exercise 3.** For example `FakeModel(rules=[("still waiting", "neutral"), ("refund", "negative"), ("late", "negative"), ("broken", "negative"), ("great", "positive"), ("love", "positive"), ("excellent", "positive")], default="neutral")` with `predict = lambda t: model.complete(t).text` scores 0.9 (it misses "Not great, honestly"), so `should_use_model(0.8, 0.9)` is `True`. The rules were written while looking at the test cases, so in real life this score would prove nothing.
- **Exercise 4.** With baseline 0.6 and model 0.64, margin 0.05 says no; margin 0.03 says yes.
- **Exercise 5.** Compute accuracy per label: positive 3 of 3, negative 3 of 4, neutral 2 of 3. `neutral` is worst, because "Thanks, but still waiting" contains a positive keyword. With three or four cases per class, one message decides the ranking.

**Challenge.** A good answer names a baseline that someone could build in an hour, and a margin tied to a cost (for example 'at least 5 points, because the model costs more per call').

## Quiz answers

1. Measure a simple baseline on a test set.
2. Before looking at the results.
3. Otherwise the difference may come from the data, not the method.
4. To evaluation, context, cost, latency and operation.
5. It hides poor results on a rare class.
