"""Baseline first: decide whether a model earns its place."""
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
    raise NotImplementedError("fraction of preds equal to labels; 0.0 if empty")


def rules_baseline(text):
    raise NotImplementedError("keyword rules: positive, then negative, else neutral")


def evaluate(predict, cases):
    raise NotImplementedError("run predict on every text, return accuracy")


def should_use_model(baseline_acc, model_acc, min_gain=0.05):
    raise NotImplementedError("True only if model_acc - baseline_acc >= min_gain")
