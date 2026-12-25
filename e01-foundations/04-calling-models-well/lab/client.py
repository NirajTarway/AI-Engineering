"""A model client that retries, validates and repairs."""
import json

from fakellm import TransientError


def call_with_retry(model, prompt, retries=3, sleep=None):
    raise NotImplementedError("retry TransientError with delays 1, 2, 4...; re-raise after the last try")


def parse_label(text, allowed):
    raise NotImplementedError("JSON with 'label' in allowed and 'confidence' in [0, 1]; else ValueError")


def classify(model, text, allowed, sleep=None):
    raise NotImplementedError("prompt -> call_with_retry -> parse_label; one repair call on bad output")
