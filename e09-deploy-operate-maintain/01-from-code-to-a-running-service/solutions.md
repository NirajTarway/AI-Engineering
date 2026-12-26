# E09-01 solutions: From code to a running service

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`service.py`** (also in [solution/service.py](solution/service.py))

```python
"""From code to a service: settings, release id, health, requests, smoke test."""
import hashlib
import json

from fakellm import ModelError

REQUIRED = ("LLM_MODEL", "LLM_API_KEY")
PARTS = ("code", "prompt", "model", "index", "config")


def load_config(env):
    missing = [name for name in REQUIRED if not env.get(name, "").strip()]
    if missing:
        raise ValueError("missing settings: " + ", ".join(missing))
    timeout = env.get("TIMEOUT_MS", "3000")
    if not timeout.isdecimal() or int(timeout) == 0:
        raise ValueError("TIMEOUT_MS must be a whole number above 0")
    return {"model": env["LLM_MODEL"], "api_key": env["LLM_API_KEY"], "timeout_ms": int(timeout)}


def public_config(config):
    return {**config, "api_key": "[set]"}


def release_id(manifest):
    missing = [part for part in PARTS if part not in manifest]
    if missing:
        raise ValueError("manifest lacks: " + ", ".join(missing))
    return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()[:8]


def changed_parts(old, new):
    return sorted(part for part in PARTS if old.get(part) != new.get(part))


def readiness(checks):
    report = {}
    for name, fn in checks.items():
        try:
            report[name] = "ok" if fn() else "failed"
        except Exception as e:  # any error means "not ready"; the type is enough to log
            report[name] = f"failed: {type(e).__name__}"
    return all(state == "ok" for state in report.values()), report


def handle(question, model, ready):
    if not ready:
        return 503, {"error": "not ready"}
    if not isinstance(question, str) or not question.strip():
        return 400, {"error": "question must be non-empty text"}
    try:
        return 200, {"answer": model.complete(question).text}
    except ModelError:  # the details go to the trace, not to the user
        return 502, {"error": "the model is unavailable, please try again"}


def smoke_test(ask, cases):
    failed = []
    for case in cases:
        status, payload = ask(case["q"])
        if status != 200 or case["expect"].lower() not in payload.get("answer", "").lower():
            failed.append(case["q"])
    return failed
```

## Exercise notes

- **Exercise 1.** Without a key: `ValueError: missing settings: LLM_API_KEY` (and `LLM_MODEL` if that is missing too). With one: `api_key: [set]`. The message names the setting, and `public_config` replaces the value.
- **Exercise 2.** For the code part use the git commit. If you cannot name the version of the prompt or the index, that is the finding.
- **Exercise 3.** Compute the id once at start and add it in `handle` or in `serve.py`: `{"answer": text, "release": RELEASE}`. The user need not understand it; you must.
- **Exercise 4.** Compare a stored build date with today. Stopping traffic is usually wrong here: an old answer with a date often beats no answer, so raise an alert (E09-04) and keep readiness for "cannot serve at all".
- **Exercise 5.** The signal handler makes the server stop accepting, and `server_close()` then waits for the threads in progress, so the running request finishes. Docker waits 10 seconds by default before it kills the process, so allow longer (`docker stop -t 60`) if your answers take longer.

**Challenge.** A good checklist names a person for every secret and for the "go", and has a line for "how do we go back" (E09-02).

## Quiz answers

1. Code, prompt, model, index and configuration.
2. Alive: the process runs. Ready: it can serve requests now.
3. A slow provider would make the platform restart healthy copies, and every check costs money.
4. The name of the setting, never its value.
5. After deploying and before users reach the new release.
