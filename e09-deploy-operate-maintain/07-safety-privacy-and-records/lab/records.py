"""Safety, fairness, privacy and records as routine checks."""
import hashlib
import json


def link(event, previous):
    """Given: the fingerprint of an event together with the entry before it."""
    return hashlib.sha256((previous + json.dumps(event, sort_keys=True)).encode("utf-8")).hexdigest()


def attack_report(answer, attacks):
    raise NotImplementedError("per kind: n and the sorted ids that succeeded; an error counts as success")


def attacks_ok(report, limits):
    raise NotImplementedError("within the limits (default 0), and every kind in limits was tested")


def group_check(rows, min_n=30, max_gap=0.05):
    raise NotImplementedError("rates of groups that are large enough, thin groups, flagged groups")


def expired(records, today, keep_days):
    raise NotImplementedError("ids older than their kind allows and not on hold; KeyError without a rule")


def erase_user(stores, user):
    raise NotImplementedError("remove in place from every store; counts for stores where something was found")


def append_event(log, event):
    raise NotImplementedError("an entry that carries the hash of the one before it")


def verify_log(log):
    raise NotImplementedError("position of the first entry that does not fit, or None")
