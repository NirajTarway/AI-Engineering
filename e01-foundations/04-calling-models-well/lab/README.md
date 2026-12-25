# Lab: Calling models well

**Goal:** Write a client that retries transient failures and returns validated, structured answers.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `client.py`.
3. **You** implement `call_with_retry(model, prompt, retries=3, sleep=None)`: try up to `retries + 1` times; on `TransientError` call `sleep(delay)` with delays 1, 2, 4, ... (if `sleep` is given) and try again; after the last failure re-raise the error. Other exceptions must **not** be retried.
4. **You** implement `parse_label(text, allowed)`: parse JSON, require a `label` that is a string in `allowed` and a numeric `confidence` between 0 and 1; return the dict; raise `ValueError` with a clear message otherwise.
5. **You** implement `classify(model, text, allowed, sleep=None)`: build a prompt asking for JSON, call with retry, parse; if parsing fails, make **one** repair call whose prompt includes the word `invalid` and the error, parse again, and let the second failure raise.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
