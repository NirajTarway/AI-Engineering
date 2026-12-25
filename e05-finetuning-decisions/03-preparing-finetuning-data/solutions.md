# E05-03 solutions: Preparing finetuning data

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`ftdata.py`** (also in [solution/ftdata.py](solution/ftdata.py))

```python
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
```

## Exercise notes

- **Exercise 1.** A good record has no problems; an empty answer is flagged.
- **Exercise 2.** Two copies of one question can land on different sides of a random split, inflating the score.
- **Exercise 3.** Append `answer too long` when `len(content) > 500`.
- **Exercise 4.** Calling `split_train_val` on each tag does **not** help: each row's hash is the same as before, so you get the same split. Instead sort each tag's rows by their hash and send the first `round(len(rows) * val_frac)` to validation. That is stable for the same data and gives each tag its share; a tag with very few rows can still get none, so print the counts.
- **Exercise 5.** The checklist covers correct and consistent answers, the desired tone, no personal data or secrets, and coverage of the hard cases.

**Challenge.** A good answer reports counts at each stage (loaded, invalid, duplicate, train, validation) and names records that show a labelling disagreement.

## Quiz answers

1. Duplicates would land in both sets and leak.
2. So the split is the same on every run.
3. The same input in training and validation.
4. One JSON object per line.
5. Secrets and personal data.
