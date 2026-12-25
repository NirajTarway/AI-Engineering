"""A small gateway around two models."""
import re

from fakellm import ModelError, count_tokens

HARD_TERMS = ("legal", "contract", "medical")


def input_guard(prompt, max_tokens):
    raise NotImplementedError("(True, '') or (False, 'empty' | 'too long' | 'suspicious')")


def route(prompt, long_words=50, hard_terms=HARD_TERMS):
    raise NotImplementedError("'large' for long or hard prompts, else 'small'")


def output_guard(answer):
    raise NotImplementedError("[blocked] if the answer contains a key-like string")


class Gateway:
    def __init__(self, small, large, max_tokens=200):
        self.models = {"small": small, "large": large}
        self.max_tokens = max_tokens

    def handle(self, prompt):
        raise NotImplementedError("guard, route, call, fall back, guard the output")
