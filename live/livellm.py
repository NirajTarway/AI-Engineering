"""A small client for a REAL model, with the same interface as fakellm.FakeModel.

It speaks the OpenAI-compatible chat API, which local runners such as Ollama and many hosted
services accept. Settings come from environment variables, never from code:

  LLM_BASE_URL  default http://localhost:11434/v1  (Ollama on your own computer)
  LLM_MODEL     required, for example the name shown by `ollama list`
  LLM_API_KEY   only for hosted services; a local runner ignores it

Standard library only.
"""
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "capstone" / "lab"))
from fakellm import ModelError, Response, TransientError, count_tokens  # noqa: E402


class LiveModel:
    def __init__(self, base_url=None, model=None, api_key=None, timeout=120):
        self.base_url = (base_url or os.environ.get("LLM_BASE_URL") or "http://localhost:11434/v1").rstrip("/")
        self.name = model or os.environ.get("LLM_MODEL") or ""
        self._key = api_key or os.environ.get("LLM_API_KEY") or "not-needed-locally"
        self.timeout = timeout
        self.calls = []
        if not self.name:
            raise SystemExit("Set LLM_MODEL first (see live/README.md).")

    def __repr__(self):  # never show the key
        return f"LiveModel({self.name!r} at {self.base_url})"

    def complete(self, prompt, system="", temperature=0.0, max_tokens=256):
        self.calls.append(prompt)
        messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        body = json.dumps({"model": self.name, "messages": messages, "temperature": temperature, "max_tokens": max_tokens})
        request = urllib.request.Request(self.base_url + "/chat/completions", data=body.encode("utf-8"),
                                         headers={"Content-Type": "application/json", "Authorization": f"Bearer {self._key}"})
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as reply:
                data = json.loads(reply.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            kind = TransientError if e.code in (408, 429) or e.code >= 500 else ModelError
            raise kind(f"HTTP {e.code} from {self.base_url}") from None
        except (urllib.error.URLError, OSError) as e:  # refused, timed out, name not found
            raise TransientError(f"cannot reach {self.base_url}: {getattr(e, 'reason', e)}") from None
        except ValueError as e:
            raise ModelError(f"reply was not JSON: {e}") from None
        try:
            choice = data["choices"][0]
            text = choice["message"].get("content") or ""
        except (KeyError, IndexError, TypeError):
            raise ModelError("reply has no choices[0].message") from None
        usage = data.get("usage") or {}
        response = Response(text, usage.get("prompt_tokens", count_tokens(prompt)),
                            usage.get("completion_tokens", count_tokens(text)), round((time.perf_counter() - start) * 1000))
        response.finish_reason = choice.get("finish_reason")  # "length" means the answer was cut off
        return response


def load(folder, name):
    """Import a lesson's module. Uses YOUR lab file if LIVE_USE=lab, else the reference solution."""
    import importlib.util
    place = "lab" if os.environ.get("LIVE_USE") == "lab" else "solution"
    path = next(ROOT.glob(f"{folder}*/{place}/{name}.py"))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(run):
    """Run a live lab, with a readable message when the model cannot be reached."""
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    model = LiveModel()
    print(f"Model: {model.name} at {model.base_url}\n")
    try:
        run(model)
    except ModelError as e:
        print(f"\nStopped: {e}\nIs the model running, and is LLM_MODEL spelt correctly? See live/README.md.")
        return 1
    print(f"\nModel calls made: {len(model.calls)}")
    return 0
