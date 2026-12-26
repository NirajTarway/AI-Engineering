"""Staged rollout: assignment, shadow, verdict, rollback."""
import hashlib


def bucket(user_id, salt):
    raise NotImplementedError("SHA-256 of \"salt:user_id\" modulo 100")


def assign(user_id, percent, salt):
    raise NotImplementedError("'new' if the bucket is below percent, else 'old'")


def shadow(old, new, prompt, log):
    raise NotImplementedError("return old's answer; log both; an error of new never reaches the user")


def canary_verdict(old, new, min_n=200, max_extra=0.02):
    raise NotImplementedError("'rollback', 'wait' or 'go'")


def next_stage(stages, current, verdict):
    raise NotImplementedError("0 on rollback, current on wait, the next larger stage on go")


def rollback_target(history, current):
    raise NotImplementedError("id of the latest good release before current, or None")
