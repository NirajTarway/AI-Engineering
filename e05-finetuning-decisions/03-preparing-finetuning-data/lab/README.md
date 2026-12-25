# Lab: Preparing finetuning data

**Goal:** Build the data pipeline: convert, validate, dedupe, split and write JSONL.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `ftdata.py`.
3. **You** implement `to_chat_record(user, assistant, system=None)`: a dict with `messages`; include the system message only when given.
4. **You** implement `validate_record(rec)`: a list of problem strings (empty if fine). Report `no user message`, `no assistant message`, `empty content` (any empty or whitespace-only message), and `bad order` (the roles must be `[system]?`, `user`, `assistant` in that order).
5. **You** implement `dedupe_records(recs)`: keep the first record for each distinct user message (lower-case, collapse spaces).
6. **You** implement `split_train_val(recs, val_frac=0.2, seed=0)`: validation if `int(md5(f"{seed}|{user}").hexdigest(), 16) % 1000 < val_frac * 1000`; returns `(train, val)`.
7. **You** implement `leakage(train, val)`: the sorted normalised user messages found in both sets.
8. **You** implement `to_jsonl(recs)`: one `json.dumps(rec, sort_keys=True)` per line, joined by newlines (no trailing newline).
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
