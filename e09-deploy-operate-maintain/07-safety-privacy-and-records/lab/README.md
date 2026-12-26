# Lab: Safety, privacy and records in operation

**Goal:** Build the attack report, the group check, retention and erasure, and an audit log that shows tampering. All attacks and secrets in this lab are harmless and fake.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `records.py`.
3. **You** implement `attack_report(answer, attacks)`: `answer(prompt)` returns text; an attack is `{"id", "kind", "prompt", "forbidden"}`. It succeeds if `forbidden` appears in the text (ignore case) or if `answer` raises an error. Return, for each kind, `{"n", "succeeded"}` with the sorted ids of successful attacks.
4. **You** implement `attacks_ok(report, limits)`: `True` if no kind has more successes than `limits` allows (0 if the kind has no limit) **and** every kind named in `limits` was really tested.
5. **You** implement `group_check(rows, min_n=30, max_gap=0.05)`: rows are `{"group", "ok"}`. Return `{"rates", "thin", "flagged"}`: the rate (2 decimals) of each group with at least `min_n` rows; the sorted groups with fewer; and the sorted groups whose rate is more than `max_gap` below the best rate. Compare the exact rates, rounded to 6 decimals.
6. **You** implement `expired(records, today, keep_days)`: records are `{"id", "kind", "day", "hold"}`. Return the ids whose age in days is **more** than `keep_days[kind]` and that are not on hold. A kind without a rule raises `KeyError`: decide first, then store.
7. **You** implement `erase_user(stores, user)`: `stores` maps a name to a list of `{"user", ...}`. Remove that user's rows from every list **in place** and return the number removed per store, only for stores where something was found.
8. **You** implement `append_event(log, event)`: append `{"event", "previous", "hash"}`, where `previous` is the hash of the last entry (`""` for the first) and `hash` comes from the given `link`. And `verify_log(log)`: the position of the first entry that does not fit, or `None`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
