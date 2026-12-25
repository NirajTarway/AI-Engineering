"""Versioned, strictly rendered prompt templates."""
import hashlib
import re


class PromptTemplate:
    def __init__(self, name, version, text):
        self.name, self.version, self.text = name, version, text

    def variables(self):
        raise NotImplementedError("set of {names} in the text")

    def render(self, **values):
        raise NotImplementedError("KeyError if missing, ValueError if unexpected")

    def fingerprint(self):
        raise NotImplementedError("first 8 hex chars of sha256(text)")


class Registry:
    def __init__(self):
        self._items = {}

    def add(self, template):
        raise NotImplementedError("refuse different text for the same name and version")

    def get(self, name, version):
        raise NotImplementedError("KeyError if unknown")

    def latest(self, name):
        raise NotImplementedError("highest version")

    def changed(self, name, v1, v2):
        raise NotImplementedError("True if the fingerprints differ")
