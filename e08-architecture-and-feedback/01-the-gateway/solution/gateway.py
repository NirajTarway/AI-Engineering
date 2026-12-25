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
