"""A model client that retries, validates and repairs."""
import json

from fakellm import TransientError


def call_with_retry(model, prompt, retries=3, sleep=None):
    delay = 1
    for attempt in range(retries + 1):
        try:
            return model.complete(prompt)
        except TransientError:
            if attempt == retries:
                raise
            if sleep:
                sleep(delay)
            delay *= 2


def parse_label(text, allowed):
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"not valid JSON: {e}") from e
    label = data.get("label") if isinstance(data, dict) else None
    if not isinstance(label, str) or label not in allowed:  # a list would crash the "in" test
        raise ValueError(f"label must be one of {sorted(allowed)}")
    conf = data.get("confidence")
    if isinstance(conf, bool) or not isinstance(conf, (int, float)) or not 0 <= conf <= 1:
        raise ValueError("confidence must be a number between 0 and 1")
    return data


def classify(model, text, allowed, sleep=None):
    prompt = f"Classify the text as one of {sorted(allowed)}. Reply as JSON with label and confidence.\nText: {text}"
    reply = call_with_retry(model, prompt, sleep=sleep).text
    try:
        return parse_label(reply, allowed)
    except ValueError as err:
        fix = prompt + f"\nYour previous reply was invalid ({err}). Reply with valid JSON only."
        return parse_label(call_with_retry(model, fix, sleep=sleep).text, allowed)
