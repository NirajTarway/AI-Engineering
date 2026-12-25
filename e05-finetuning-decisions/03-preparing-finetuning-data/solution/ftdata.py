"""Finetuning data preparation."""
import hashlib
import json


def _user(rec):
    return " ".join(next((m["content"] for m in rec["messages"] if m["role"] == "user"), "").lower().split())


def to_chat_record(user, assistant, system=None):
    msgs = []
    if system is not None:
        msgs.append({"role": "system", "content": system})
    msgs.append({"role": "user", "content": user})
    msgs.append({"role": "assistant", "content": assistant})
    return {"messages": msgs}


def validate_record(rec):
    problems = []
    roles = [m["role"] for m in rec["messages"]]
    if "user" not in roles:
        problems.append("no user message")
    if "assistant" not in roles:
        problems.append("no assistant message")
    if any(not m["content"].strip() for m in rec["messages"]):
        problems.append("empty content")
    if roles not in (["user", "assistant"], ["system", "user", "assistant"]):
        problems.append("bad order")
    return problems


def dedupe_records(recs):
    seen, out = set(), []
    for r in recs:
        k = _user(r)
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def split_train_val(recs, val_frac=0.2, seed=0):
    train, val = [], []
    for r in recs:
        h = int(hashlib.md5(f"{seed}|{_user(r)}".encode()).hexdigest(), 16) % 1000
        (val if h < val_frac * 1000 else train).append(r)
    return train, val


def leakage(train, val):
    return sorted({_user(r) for r in train} & {_user(r) for r in val})


def to_jsonl(recs):
    return "\n".join(json.dumps(r, sort_keys=True) for r in recs)
