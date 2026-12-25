"""fakellm: a deterministic stand-in for a language model, used by the labs.

It is NOT a real model. It answers from a rules table, counts tokens with a toy
rule, and can fail or be slow on purpose, so you can practise the engineering
around a model (retries, evaluation, caching, cost) without keys, money or luck.
Standard library only.
"""
import hashlib
import math
import re


class ModelError(Exception):
    """Any failure of a model call."""


class TransientError(ModelError):
    """A failure that may go away if you try again (timeout, overload)."""


def count_tokens(text: str) -> int:
    """Toy tokenizer: words and punctuation marks each count as one token."""
    return len(re.findall(r"\w+|[^\w\s]", text))


class Response:
    def __init__(self, text, input_tokens, output_tokens, latency_ms):
        self.text = text
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.latency_ms = latency_ms

    def __repr__(self):
        return f"Response({self.text!r}, in={self.input_tokens}, out={self.output_tokens}, {self.latency_ms}ms)"


class FakeModel:
    """rules: list of (substring, answer). The first rule whose substring appears in the
    prompt (case-insensitive) wins. An answer is a string, a list of variants, or a function(prompt).
    With temperature 0 the first variant is used; above 0 a variant is chosen from a hash of
    (seed, prompt, call number), so runs are reproducible but not constant."""

    def __init__(self, rules=None, default="I don't know.", fail_first=0, latency_ms=100,
                 per_token_ms=5, seed=0, name="fake-model"):
        self.rules = list(rules or [])
        self.default = default
        self.fail_first = fail_first
        self.latency_ms = latency_ms
        self.per_token_ms = per_token_ms
        self.seed = seed
        self.name = name
        self.calls = []  # every prompt received, including failed calls

    def complete(self, prompt, system="", temperature=0.0, max_tokens=256):
        n = len(self.calls)
        self.calls.append(prompt)
        if n < self.fail_first:
            raise TransientError(f"{self.name}: overloaded (call {n + 1})")
        answer = self.default
        for sub, ans in self.rules:
            if sub.lower() in prompt.lower():
                answer = ans
                break
        if callable(answer):
            answer = answer(prompt)
        if isinstance(answer, (list, tuple)):
            if temperature > 0:
                h = int(hashlib.md5(f"{self.seed}|{prompt}|{n}".encode()).hexdigest(), 16)
                answer = answer[h % len(answer)]
            else:
                answer = answer[0]
        words = str(answer).split(" ")
        text = " ".join(words[:max_tokens])
        out = count_tokens(text)
        return Response(text, count_tokens(system + " " + prompt) if system else count_tokens(prompt),
                        out, self.latency_ms + self.per_token_ms * out)


_WORD = re.compile(r"[a-z0-9]+")


def embed(text: str, dim: int = 64):
    """Toy embedding: hashed bag of words, unit length. Texts that share words are close.
    Real embeddings capture meaning; this one only captures shared vocabulary."""
    v = [0.0] * dim
    for w in _WORD.findall(text.lower()):
        h = int(hashlib.md5(w.encode()).hexdigest(), 16)
        v[h % dim] += 1.0 if (h >> 8) % 2 == 0 else -1.0
    norm = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / norm for x in v]


def cosine(a, b) -> float:
    return sum(x * y for x, y in zip(a, b))
