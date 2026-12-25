"""Rule-based evaluation checks."""
import json
import re
from collections import Counter


def normalize(s):
    raise NotImplementedError("lower-case, drop punctuation and articles, collapse spaces")


def exact_match(pred, gold):
    raise NotImplementedError("equal after normalize")


def token_f1(pred, gold):
    raise NotImplementedError("F1 of the word overlap")


def valid_json_keys(text, keys):
    raise NotImplementedError("JSON object with all keys")


def numeric_close(pred, gold, tol=0.01):
    raise NotImplementedError("first number in pred within relative tol of gold")


def regex_pass(text, pattern):
    raise NotImplementedError("pattern found, ignoring case")
