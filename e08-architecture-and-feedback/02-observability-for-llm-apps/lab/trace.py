"""Traces, redaction and summaries."""
import json
import math
import re


def make_span(name, start, end, **attrs):
    raise NotImplementedError("dict: name, start, end, attrs")


def redact(attrs):
    raise NotImplementedError("hide sensitive keys, key-like strings and emails")


class Trace:
    def __init__(self):
        self.spans = []

    def add(self, span):
        raise NotImplementedError("append")

    def total_ms(self):
        raise NotImplementedError("max end - min start")

    def slowest(self):
        raise NotImplementedError("name of the longest span")

    def to_json_line(self):
        raise NotImplementedError("sorted-keys JSON with redacted attrs")


def summarize_traces(traces):
    raise NotImplementedError("count, error_rate, p95_ms, mean_tokens")
