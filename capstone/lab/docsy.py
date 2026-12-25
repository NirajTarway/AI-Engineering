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
    raise NotImplementedError("share of the question's content words found in the note")


def retrieve(question, notes, k=2):
    raise NotImplementedError("top k (id, score), score descending, ties by id")


def answer(question, notes, model, k=2, min_score=0.5):
    raise NotImplementedError("abstain without a model call, or cite the source ids")


def run_eval(model, notes, cases):
    raise NotImplementedError("pass_rate, answerable_rate, abstain_rate, failures")


def release_decision(metrics, thresholds):
    raise NotImplementedError("('go' | 'no-go', reasons)")


def monthly_cost(requests, in_tok, out_tok, price_in, price_out):
    raise NotImplementedError("requests * (in * price_in + out * price_out) / 1e6")
