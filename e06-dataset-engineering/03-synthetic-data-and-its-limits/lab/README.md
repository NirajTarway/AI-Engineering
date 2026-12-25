# Lab: Synthetic data and its limits

**Goal:** Generate synthetic text from templates and check it.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `synth.py`.
3. **You** implement `fill_template(template, values)`: replace each `{name}` using the `values` dict; raise `KeyError` for a missing name.
4. **You** implement `generate(templates, slots, limit=None)`: for each template, every combination of values for the slot names it uses (in the order the names first appear); return the resulting texts, sorted and without exact duplicates; apply `limit` last if given.
5. **You** implement `distinct_ratio(texts)`: unique normalised texts (lower-case, no punctuation, single spaces) divided by total texts (`0.0` if empty).
6. **You** implement `contaminated(synthetic, real_eval)`: the sorted synthetic texts whose normalised form equals a normalised real evaluation text.
7. **You** implement `check_synthetic(synthetic, real_eval, min_distinct=0.9)`: a dict with `ok` and `reasons`; reasons are `low diversity` when the ratio is below `min_distinct`, and `contaminated` when any text is contaminated.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
