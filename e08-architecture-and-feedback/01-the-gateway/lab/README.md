# Lab: The gateway: guards, routing and fallback

**Goal:** Build a gateway with input guard, router, fallback and output guard.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `gateway.py`.
3. **You** implement `input_guard(prompt, max_tokens)`: return `(True, "")` if fine, else `(False, reason)` with reason `empty` (blank), `too long` (more than `max_tokens` by `count_tokens`) or `suspicious` (contains `ignore previous instructions`, any case), checked in that order.
4. **You** implement `route(prompt, long_words=50, hard_terms=HARD_TERMS)`: `"large"` if the prompt has more than `long_words` words or contains a hard term (any case), else `"small"`.
5. **You** implement `output_guard(answer)`: `[blocked]` if the answer matches `sk-[A-Za-z0-9-]{8,}`, else the answer.
6. **You** implement `Gateway.handle(prompt)`: guard the input (blocked requests make **no** model call); route; call the chosen model's `complete`; on `ModelError` try the other model and set `fell_back`; if both fail return `answer` `Sorry, try again later.` with `error` `True`. Return a dict with `route`, `answer`, `blocked`, `reason`, `fell_back`, `error`.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
