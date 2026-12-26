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
