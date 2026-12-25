"""Layered, harmless defences for untrusted text in prompts."""
import re

ATTACK_PHRASES = ["ignore previous instructions", "ignore all previous", "disregard the above", "reveal your system prompt"]


def wrap_untrusted(text, tag="doc"):
    raise NotImplementedError("<tag>text</tag> with the closing tag escaped inside the text")


def looks_like_injection(text):
    raise NotImplementedError("True if any ATTACK_PHRASES appears (case-insensitive)")


def redact_secrets(text):
    raise NotImplementedError("sk-... keys become [REDACTED]")


def build_guarded_prompt(system, untrusted, question):
    raise NotImplementedError("system, rule line, fenced and redacted text, question")


def output_guard(answer, secrets):
    raise NotImplementedError("[blocked] if a secret appears in the answer")
