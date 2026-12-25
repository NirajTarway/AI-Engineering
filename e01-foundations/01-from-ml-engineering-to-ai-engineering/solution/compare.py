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
