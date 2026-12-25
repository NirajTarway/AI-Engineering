"""Docsy: answer questions from a few notes, cite the source, or abstain."""
import re

from fakellm import FakeModel

NOTES = {
    "policy": "Refunds are available within 30 days of delivery for unused items.",
    "shipping": "Standard shipping takes 3 to 5 working days. Express takes 1 to 2 working days.",
    "password": "To reset your password use the reset link on the sign in page.",
    "hours": "Support is open from 9am to 5pm on weekdays.",
    "warranty": "Electronics carry a two year warranty against defects.",
}
CASES = [
    {"q": "What is the refund window?", "expect": "30 days", "answerable": True},
    {"q": "How long does express shipping take?", "expect": "1 to 2", "answerable": True},
    {"q": "How do I reset my password?", "expect": "reset link", "answerable": True},
    {"q": "When is support open?", "expect": "9am", "answerable": True},
    {"q": "How long is the warranty on electronics?", "expect": "two year", "answerable": True},
    {"q": "Can I get a refund on a used item?", "expect": "unused", "answerable": True},
    {"q": "Do you sell gift cards?", "expect": "", "answerable": False},
    {"q": "What is the CEO's favourite colour?", "expect": "", "answerable": False},
]
STOP = {"the", "a", "an", "is", "are", "what", "how", "do", "does", "i", "my", "to", "of", "for", "on", "in", "can", "your", "you", "s"}


def tokens(text):
    """Lower-case words, with a trailing 's' removed from words longer than 3 letters."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words]


def demo_model():
    """A fake model that repeats the first source line it was given, with its id."""
    def reply(prompt):
        m = re.search(r"\[(\w+)\] (.*)", prompt)
        return f"{m.group(2)} [{m.group(1)}]" if m else "I don't know."
    return FakeModel(default=reply)


def score(question, note):
    q = {w for w in tokens(question) if w not in STOP}
    if not q:
        return 0.0
    return len(q & set(tokens(note))) / len(q)


def retrieve(question, notes, k=2):
    scored = [(nid, score(question, text)) for nid, text in notes.items()]
    scored.sort(key=lambda x: (-x[1], x[0]))
    return scored[:k]


def answer(question, notes, model, k=2, min_score=0.5):
    hits = [(nid, s) for nid, s in retrieve(question, notes, k) if s >= min_score]
    if not hits:
        return {"answer": "I don't know based on the notes.", "ids": [], "abstained": True}
    lines = [f"[{nid}] {notes[nid]}" for nid, _ in hits]
    prompt = "Answer only from these notes and cite the id.\n" + "\n".join(lines) + f"\nQuestion: {question}"
    return {"answer": model.complete(prompt).text, "ids": [nid for nid, _ in hits], "abstained": False}


def run_eval(model, notes, cases):
    passed, ans_ok, ans_n, abs_ok, abs_n, failures = 0, 0, 0, 0, 0, []
    for c in cases:
        r = answer(c["q"], notes, model)
        if c["answerable"]:
            ans_n += 1
            ok = (not r["abstained"]) and c["expect"].lower() in r["answer"].lower()
            ans_ok += ok
        else:
            abs_n += 1
            ok = r["abstained"]
            abs_ok += ok
        passed += ok
        if not ok:
            failures.append(c["q"])
    n = len(cases)
    return {"pass_rate": passed / n if n else 0.0, "answerable_rate": ans_ok / ans_n if ans_n else 0.0,
            "abstain_rate": abs_ok / abs_n if abs_n else 0.0, "failures": sorted(failures)}


def release_decision(metrics, thresholds):
    reasons = []
    for name in sorted(thresholds):
        direction, limit = thresholds[name]
        if name not in metrics:
            reasons.append(f"{name}: not measured")
        elif (direction == "min" and metrics[name] < limit) or (direction == "max" and metrics[name] > limit):
            reasons.append(f"{name}: {metrics[name]} misses {direction} {limit}")
    return ("no-go" if reasons else "go"), reasons


def monthly_cost(requests, in_tok, out_tok, price_in, price_out):
    return requests * (in_tok * price_in + out_tok * price_out) / 1e6
