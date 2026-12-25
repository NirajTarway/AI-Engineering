"""Turn user feedback into evaluation candidates."""
import re

SIGNALS = {"thumbs_up": 1.0, "copy": 0.5, "thumbs_down": -1.0, "regenerate": -0.5, "edit": -0.5}


def signal(event):
    raise NotImplementedError("score for the event kind; KeyError if unknown")


def net_scores(events):
    raise NotImplementedError("answer_id -> sum of signals")


def satisfaction_rate(events):
    raise NotImplementedError("up / (up + down); None without votes")


def candidate_cases(events, threshold=-1.0):
    raise NotImplementedError("one case per distinct prompt for answers at or below the threshold")


def needs_privacy_review(case):
    raise NotImplementedError("email-like or key-like text in the prompt or answer")
