"""Turn user feedback into evaluation candidates."""
import re

SIGNALS = {"thumbs_up": 1.0, "copy": 0.5, "thumbs_down": -1.0, "regenerate": -0.5, "edit": -0.5}


def signal(event):
    return SIGNALS[event["kind"]]


def net_scores(events):
    scores = {}
    for e in events:
        scores[e["answer_id"]] = scores.get(e["answer_id"], 0.0) + signal(e)
    return scores


def satisfaction_rate(events):
    up = sum(e["kind"] == "thumbs_up" for e in events)
    down = sum(e["kind"] == "thumbs_down" for e in events)
    return up / (up + down) if up + down else None


def candidate_cases(events, threshold=-1.0):
    scores = net_scores(events)
    seen, cases = set(), []
    for e in events:
        if scores[e["answer_id"]] > threshold:
            continue
        key = " ".join(e["prompt"].lower().split())
        if key in seen:
            continue
        seen.add(key)
        cases.append({"prompt": e["prompt"], "bad_answer": e["answer"], "tag": "feedback"})
    return sorted(cases, key=lambda c: c["prompt"])


def needs_privacy_review(case):
    text = case["prompt"] + " " + case.get("bad_answer", "")
    return bool(re.search(r"\S+@\S+", text) or re.search(r"sk-[A-Za-z0-9-]{8,}", text))
