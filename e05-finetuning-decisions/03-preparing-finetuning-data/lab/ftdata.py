"""Finetuning data preparation."""
import hashlib
import json


def _user(rec):
    return " ".join(next((m["content"] for m in rec["messages"] if m["role"] == "user"), "").lower().split())


def to_chat_record(user, assistant, system=None):
    raise NotImplementedError("{'messages': [...]} with an optional system message first")


def validate_record(rec):
    raise NotImplementedError("list of problems: no user message, no assistant message, empty content, bad order")


def dedupe_records(recs):
    raise NotImplementedError("first record per distinct user message")


def split_train_val(recs, val_frac=0.2, seed=0):
    raise NotImplementedError("hash-based, deterministic split")


def leakage(train, val):
    raise NotImplementedError("user messages found in both sets")


def to_jsonl(recs):
    raise NotImplementedError("one json.dumps(rec, sort_keys=True) per line")
