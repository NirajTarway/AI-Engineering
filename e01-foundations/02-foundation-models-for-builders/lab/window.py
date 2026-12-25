"""Token budgets and temperature."""
import math

from fakellm import count_tokens


def fits(parts, window, reserve):
    raise NotImplementedError("sum of tokens in parts + reserve <= window")


def truncate_to_budget(text, budget):
    raise NotImplementedError("drop words from the end until count_tokens(text) <= budget")


def softmax_with_temperature(scores, t):
    raise NotImplementedError("exp((s - max) / t), normalised; ValueError if t <= 0")


def pick(scores, t=1.0):
    raise NotImplementedError("index of the most probable item")
