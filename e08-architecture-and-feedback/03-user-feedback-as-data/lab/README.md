# Lab: User feedback as data

**Goal:** Score feedback, build candidate evaluation cases and check them for private data.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `feedback.py`. An event is `{"answer_id", "kind", "prompt", "answer"}`.
3. **You** implement `signal(event)` using the `SIGNALS` table (raise `KeyError` for an unknown kind).
4. **You** implement `net_scores(events)`: a dict of `answer_id` to the sum of its signals.
5. **You** implement `satisfaction_rate(events)`: `thumbs_up / (thumbs_up + thumbs_down)`, or `None` if there are no explicit votes.
6. **You** implement `candidate_cases(events, threshold=-1.0)`: for answers whose net score is at or below `threshold`, a case `{"prompt", "bad_answer", "tag": "feedback"}`, one per distinct prompt (lower-case, single spaces; keep the first), sorted by prompt.
7. **You** implement `needs_privacy_review(case)`: `True` if the prompt or answer contains an email-like `\S+@\S+` or a `sk-` key-like string.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
