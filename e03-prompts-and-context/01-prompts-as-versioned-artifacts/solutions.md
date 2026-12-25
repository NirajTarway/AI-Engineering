# E03-01 solutions: Prompts as versioned artifacts

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`prompts.py`** (also in [solution/prompts.py](solution/prompts.py))

```python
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
```

## Exercise notes

- **Exercise 1.** Fingerprints are 8 hex characters and differ per text.
- **Exercise 2.** Missing: `KeyError`; unexpected: `ValueError`.
- **Exercise 3.** `difflib.unified_diff` on `text.splitlines()`.
- **Exercise 4.** Use the template's name, version and fingerprint in the line.
- **Exercise 5.** Parse the file name with a regular expression; add each file as a template.

**Challenge.** A good rule: a new version for every change, a golden-set run in the change request, and the previous version kept for rollback.

## Quiz answers

1. Results and logs must stay tied to the exact text that ran.
2. It usually means a typo or a stale caller.
3. To tell which text ran, from logs.
4. Otherwise you cannot attribute a change in results.
5. Returns the highest version of a named prompt.
