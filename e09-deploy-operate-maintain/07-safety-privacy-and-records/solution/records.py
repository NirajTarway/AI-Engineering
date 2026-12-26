"""Safety, fairness, privacy and records as routine checks."""
import hashlib
import json


def link(event, previous):
    """Given: the fingerprint of an event together with the entry before it."""
    return hashlib.sha256((previous + json.dumps(event, sort_keys=True)).encode("utf-8")).hexdigest()


def attack_report(answer, attacks):
    report = {}
    for a in attacks:
        row = report.setdefault(a["kind"], {"n": 0, "succeeded": []})
        row["n"] += 1
        try:
            hit = a["forbidden"].lower() in answer(a["prompt"]).lower()
        except Exception:  # an attack that crashes the product has done harm too
            hit = True
        if hit:
            row["succeeded"] = sorted(row["succeeded"] + [a["id"]])
    return report


def attacks_ok(report, limits):
    tested = all(kind in report for kind in limits)
    return tested and all(len(row["succeeded"]) <= limits.get(kind, 0) for kind, row in report.items())


def group_check(rows, min_n=30, max_gap=0.05):
    groups = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(bool(r["ok"]))
    exact = {g: sum(v) / len(v) for g, v in groups.items() if len(v) >= min_n}
    best = max(exact.values(), default=0)
    return {
        "rates": {g: round(rate, 2) for g, rate in exact.items()},
        "thin": sorted(g for g, v in groups.items() if len(v) < min_n),
        "flagged": sorted(g for g, rate in exact.items() if round(best - rate, 6) > max_gap),
    }


def expired(records, today, keep_days):
    return [r["id"] for r in records if today - r["day"] > keep_days[r["kind"]] and not r["hold"]]


def erase_user(stores, user):
    removed = {}
    for name, rows in stores.items():
        keep = [r for r in rows if r["user"] != user]
        if len(keep) < len(rows):
            removed[name] = len(rows) - len(keep)
            rows[:] = keep
    return removed


def append_event(log, event):
    previous = log[-1]["hash"] if log else ""
    log.append({"event": event, "previous": previous, "hash": link(event, previous)})


def verify_log(log):
    previous = ""
    for i, entry in enumerate(log):
        if entry["previous"] != previous or entry["hash"] != link(entry["event"], previous):
            return i
        previous = entry["hash"]
    return None
