"""From code to a service: settings, release id, health, requests, smoke test."""
import hashlib
import json

from fakellm import ModelError

REQUIRED = ("LLM_MODEL", "LLM_API_KEY")
PARTS = ("code", "prompt", "model", "index", "config")


def load_config(env):
    raise NotImplementedError("names of all missing settings in one ValueError; never a value")


def public_config(config):
    raise NotImplementedError("a copy that is safe to log")


def release_id(manifest):
    raise NotImplementedError("8 characters of the SHA-256 of the sorted JSON; ValueError if a part is missing")


def changed_parts(old, new):
    raise NotImplementedError("sorted names of the parts that differ")


def readiness(checks):
    raise NotImplementedError("(ok, report); run every check even if one raises")


def handle(question, model, ready):
    raise NotImplementedError("(status, payload) for 503, 400, 502 and 200")


def smoke_test(ask, cases):
    raise NotImplementedError("the questions that failed, in order")
