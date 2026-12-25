# Lab: Prompts as versioned artifacts

**Goal:** Build a strict, versioned prompt registry.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `prompts.py`.
3. **You** implement `PromptTemplate.variables()`: the set of names written as `{name}` (letters, digits and underscores).
4. **You** implement `PromptTemplate.render(**values)`: raise `KeyError` if a variable is missing and `ValueError` if an unexpected one is passed; otherwise return the text with values filled in, in a single pass, so that a value containing `{question}` is left as it is.
5. **You** implement `PromptTemplate.fingerprint()`: the first 8 hex characters of the SHA-256 of the template text.
6. **You** implement `Registry.add`, `get`, `latest` and `changed`: adding the same name and version with **different** text raises `ValueError`; adding identical text again is allowed; `latest(name)` returns the template with the highest version; `get(name, version)` raises `KeyError` if unknown; `changed(name, v1, v2)` is `True` if their fingerprints differ.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
