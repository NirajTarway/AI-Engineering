"""Versioned, strictly rendered prompt templates."""
import hashlib
import re


class PromptTemplate:
    def __init__(self, name, version, text):
        self.name, self.version, self.text = name, version, text

    def variables(self):
        return set(re.findall(r"\{(\w+)\}", self.text))

    def render(self, **values):
        need = self.variables()
        missing = need - values.keys()
        if missing:
            raise KeyError(f"missing: {sorted(missing)}")
        extra = values.keys() - need
        if extra:
            raise ValueError(f"unexpected: {sorted(extra)}")
        # one pass over the template, so text that was filled in is never scanned for holes
        return re.sub(r"\{(\w+)\}", lambda m: str(values[m.group(1)]), self.text)

    def fingerprint(self):
        return hashlib.sha256(self.text.encode()).hexdigest()[:8]


class Registry:
    def __init__(self):
        self._items = {}

    def add(self, template):
        key = (template.name, template.version)
        old = self._items.get(key)
        if old is not None and old.text != template.text:
            raise ValueError(f"{template.name} v{template.version} already exists with different text")
        self._items[key] = template

    def get(self, name, version):
        return self._items[(name, version)]

    def latest(self, name):
        versions = [v for (n, v) in self._items if n == name]
        if not versions:
            raise KeyError(name)
        return self._items[(name, max(versions))]

    def changed(self, name, v1, v2):
        return self.get(name, v1).fingerprint() != self.get(name, v2).fingerprint()
