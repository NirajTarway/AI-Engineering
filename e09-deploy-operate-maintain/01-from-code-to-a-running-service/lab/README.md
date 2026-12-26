# Lab: From code to a running service

**Goal:** Turn a function into a service with checked settings, a release id, health checks and a smoke test, then call it over HTTP.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `service.py`. `serve.py` is given: it is a small web server (standard library only) that calls your functions. Read it, but you do not need to change it.
3. **You** implement `load_config(env)`: `env` is a dictionary of strings. If any name in `REQUIRED` is missing or blank, raise `ValueError("missing settings: A, B")` with the names in the order of `REQUIRED`. `TIMEOUT_MS` is optional (default `3000`) and must be a whole number above 0, else `ValueError`. Return `{"model", "api_key", "timeout_ms"}`. No message may contain a value.
4. **You** implement `public_config(config)`: a copy whose `api_key` is `[set]`; the original stays unchanged.
5. **You** implement `release_id(manifest)`: raise `ValueError` if a name in `PARTS` is missing; otherwise the first 8 characters of the SHA-256 of the manifest as JSON with sorted keys. And `changed_parts(old, new)`: the sorted names in `PARTS` whose values differ.
6. **You** implement `readiness(checks)`: `checks` maps a name to a function. Return `(ok, report)`, where the report says `"ok"` or `"failed: <ErrorType>"` for each name. A function that returns something false counts as `"failed"`. One failing check must not stop the others.
7. **You** implement `handle(question, model, ready)`: return `(status, payload)`: `(503, {"error": "not ready"})` if not ready; `(400, {"error": "question must be non-empty text"})` for a question that is not a string or is blank; `(502, {"error": "the model is unavailable, please try again"})` on `ModelError`; else `(200, {"answer": text})`.
8. **You** implement `smoke_test(ask, cases)`: `ask(question)` returns `(status, payload)`; return the questions whose status is not 200 or whose answer lacks `expect` (ignore case), in order.
9. **Run** `python check.py` until 8/8.
10. **Optional:** start it for real. `LLM_MODEL=fake LLM_API_KEY=sk-FAKE-for-lab-only python serve.py` (in PowerShell, set `$env:LLM_MODEL` and `$env:LLM_API_KEY` first), then open `http://127.0.0.1:8080/readyz`. With Docker installed: `docker build -t docsy .` and `docker run --rm -p 8080:8080 -e LLM_MODEL=fake -e LLM_API_KEY=sk-FAKE-for-lab-only docsy`.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
