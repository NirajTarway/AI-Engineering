"""Scorecard for this lab. Run: python check.py   (standard library only)"""
import importlib, sys, traceback
sys.path.insert(0, ".")
sys.dont_write_bytecode = True
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    try:
        ok = bool(fn())
        why = ""
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok = False
        why = f" [{type(e).__name__}: {str(e)[:80]}]"
    RESULTS.append(ok)
    print(("  \u2714 " if ok else "  \u2718 ") + name + ("" if ok else f"\n      hint: {hint}{why}"))


def safe(fn, default=None):
    """Run fn; on any error return default (so one crash cannot hide the other checks)."""
    try:
        return fn()
    except Exception:
        return default


def load(name):
    try:
        return importlib.import_module(name)
    except Exception as e:
        print(f"  ! cannot import {name}.py: {type(e).__name__}: {e}")
        raise


import json, threading, urllib.error, urllib.request
from fakellm import FakeModel, ModelError
S = load("service")
ENV = {"LLM_MODEL": "small-2", "LLM_API_KEY": "sk-FAKE-for-lab-only"}
def err(fn):
    try:
        fn()
    except ValueError as e:
        return str(e)
    return ""
check("load_config reads the settings and the default timeout", lambda: S.load_config(ENV) == {"model": "small-2", "api_key": "sk-FAKE-for-lab-only", "timeout_ms": 3000} and S.load_config({**ENV, "TIMEOUT_MS": "500"})["timeout_ms"] == 500, "TIMEOUT_MS is text in the environment: convert it")
check("load_config names every missing setting and never shows a value", lambda: err(lambda: S.load_config({})) == "missing settings: LLM_MODEL, LLM_API_KEY" and err(lambda: S.load_config({**ENV, "LLM_MODEL": " "})) == "missing settings: LLM_MODEL" and all((lambda m: m and "FAKE" not in m)(err(lambda: S.load_config({**ENV, "TIMEOUT_MS": t}))) for t in ("0", "-5", "soon", "")), "collect all missing names first; a blank value is missing too")
def _public():
    c = {"model": "m", "api_key": "sk-FAKE-for-lab-only", "timeout_ms": 1}
    return S.public_config(c) == {"model": "m", "api_key": "[set]", "timeout_ms": 1} and c["api_key"] == "sk-FAKE-for-lab-only"
check("public_config hides the key in a copy", _public, "do not change the original")
M = {"code": "a1b2c3", "prompt": "v7", "model": "small-2", "index": "2026-12-20", "config": "prod"}
check("release_id covers all five parts; changed_parts names the difference", lambda: len(S.release_id(M)) == 8 and S.release_id(M) == S.release_id(dict(reversed(M.items()))) and all(S.release_id(M) != S.release_id({**M, p: "x"}) for p in M) and err(lambda: S.release_id({"code": "a"})) != "" and S.changed_parts(M, {**M, "prompt": "v8"}) == ["prompt"] and S.changed_parts(M, M) == [], "sorted keys, SHA-256, first 8 characters")
def _boom():
    raise OSError("no index")
check("readiness runs every check and reports each", lambda: S.readiness({"a": lambda: True}) == (True, {"a": "ok"}) and S.readiness({"index": _boom, "b": lambda: True, "c": lambda: False}) == (False, {"index": "failed: OSError", "b": "ok", "c": "failed"}), "catch the exception and go on")
class Down:
    calls = 0
    def complete(self, *a, **k):
        Down.calls += 1
        raise ModelError("secret detail")
check("handle tells causes apart with status codes", lambda: S.handle("hi", FakeModel(default="yes"), True) == (200, {"answer": "yes"}) and S.handle("hi", Down(), False)[0] == 503 and Down.calls == 0 and S.handle("  ", Down(), True)[0] == 400 and S.handle(None, Down(), True)[0] == 400 and S.handle("hi", Down(), True) == (502, {"error": "the model is unavailable, please try again"}), "not ready, bad question, model error, success; no internal detail for the user")
CASES = [{"q": "refund window?", "expect": "30 DAYS"}, {"q": "open?", "expect": "9am"}]
check("smoke_test returns the failing questions", lambda: S.smoke_test(lambda q: (200, {"answer": "30 days, from 9am"}), CASES) == [] and S.smoke_test(lambda q: (200, {"answer": "30 days"}), CASES) == ["open?"] and S.smoke_test(lambda q: (503, {"error": "not ready"}), CASES) == ["refund window?", "open?"], "status first, then the expected text")
def _http():
    import serve
    state = {"ready": False}
    srv = serve.make_server("127.0.0.1", 0, FakeModel(default="30 days"), {"index": lambda: state["ready"]})
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    def call(path, body=None):
        req = urllib.request.Request(f"http://127.0.0.1:{srv.server_port}{path}", data=None if body is None else json.dumps(body).encode())
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())
    try:
        before = (call("/livez")[0], call("/readyz")[0], call("/ask", {"question": "refund?"})[0])
        state["ready"] = True
        after = (call("/readyz")[0], call("/ask", {"question": "refund?"}), call("/ask", {"wrong": 1})[0], call("/ask", [1])[0])
        return before == (200, 503, 503) and after == (200, (200, {"answer": "30 days"}), 400, 400)
    finally:
        srv.shutdown(); srv.server_close()
check("the running service answers over HTTP, first not ready, then ready", _http, "serve.py calls your readiness and handle")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.exit(0 if passed == total else 1)
