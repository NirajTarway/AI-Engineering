# Lab: Exact and functional checks

**Goal:** Build the family of rule-based checks.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `metrics.py`.
3. **You** implement `normalize(s)`: lower-case, replace punctuation with nothing, drop the words `a`, `an`, `the`, collapse spaces.
4. **You** implement `exact_match(pred, gold)` using `normalize`.
5. **You** implement `token_f1(pred, gold)`: use the multiset of normalised words (count each shared word at most as often as it appears in both); return `1.0` if both are empty, `0.0` if either is empty or nothing is shared.
6. **You** implement `valid_json_keys(text, keys)`: `True` if `text` is a JSON object containing all `keys`.
7. **You** implement `numeric_close(pred, gold, tol=0.01)`: take the first number in `pred` (allow thousands commas and a decimal part), and return `True` if it is within `tol` relative to `gold` (for `gold == 0`, use absolute difference).
8. **You** implement `regex_pass(text, pattern)`: `True` if the pattern is found, ignoring case.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
