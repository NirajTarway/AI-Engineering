"""Prompt patterns as small functions."""
from collections import Counter


def few_shot_prompt(instruction, examples, query):
    raise NotImplementedError("instruction, examples as Input/Output blocks, then the query")


def system_user(system, user):
    raise NotImplementedError("two role messages")


def run_chain(model, steps, text):
    raise NotImplementedError("fill {input}, call, feed the reply to the next step")


def self_consistency(model, prompt, n, temperature=0.7):
    raise NotImplementedError("most common normalised answer; ties go to the first seen")
