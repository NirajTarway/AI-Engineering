"""Staged rollout: assignment, shadow, verdict, rollback."""
import hashlib


def bucket(user_id, salt):
    return int(hashlib.sha256(f"{salt}:{user_id}".encode()).hexdigest(), 16) % 100


def assign(user_id, percent, salt):
    return "new" if bucket(user_id, salt) < percent else "old"


def shadow(old, new, prompt, log):
    answer = old(prompt)
    try:
        other = new(prompt)
        same = other == answer
    except Exception as e:  # whatever breaks in the shadow stays in the shadow
        other, same = f"error: {type(e).__name__}", False
    log.append({"prompt": prompt, "old": answer, "new": other, "same": same})
    return answer


def canary_verdict(old, new, min_n=200, max_extra=0.02):
    if old["n"] == 0:
        return "wait"
    limit = old["bad"] / old["n"] + max_extra
    # with few requests, compare with what a FULL sample may have: beyond that, waiting cannot help
    if new["bad"] > round(limit * max(new["n"], min_n), 6):
        return "rollback"
    return "wait" if new["n"] < min_n else "go"


def next_stage(stages, current, verdict):
    if verdict == "rollback":
        return 0
    if verdict == "wait":
        return current
    return min((s for s in stages if s > current), default=current)


def rollback_target(history, current):
    ids = [r["id"] for r in history]
    earlier = history[:ids.index(current)] if current in ids else history
    return next((r["id"] for r in reversed(earlier) if r["good"]), None)
