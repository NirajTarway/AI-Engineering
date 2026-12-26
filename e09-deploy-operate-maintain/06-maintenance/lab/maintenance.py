"""Routine work that keeps an AI product true."""
import hashlib
from collections import Counter


def fingerprint(text):
    """Given: a short fingerprint of a document's text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def retirement_plan(models, today, lead_days=60):
    raise NotImplementedError("(name, days_left, state), the most urgent first")


def compare_runs(old, new, must_pass=()):
    raise NotImplementedError("fixed, broken and a verdict; a missing case counts as failed")


def sync_plan(source, index):
    raise NotImplementedError("ids to add, update and delete; an empty source is suspicious")


def coverage_gaps(golden_tags, live_tags, min_share=0.05, min_cases=3):
    raise NotImplementedError("tags that users ask about and the golden set hardly has")


def overdue(tasks, today):
    raise NotImplementedError("never done first, then the longest overdue")
