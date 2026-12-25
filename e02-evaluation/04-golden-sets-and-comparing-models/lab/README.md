# Lab: Golden sets and comparing models

**Goal:** Build a golden set and compare two models with a sign test.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `golden.py`. A case is `{"prompt", "expect", "tag"}`.
3. **You** implement `dedupe_cases(cases)`: drop cases whose prompt is the same after lower-casing and collapsing spaces; keep the first.
4. **You** implement `stratified_sample(cases, per_tag, seed=0)`: for each tag keep at most `per_tag` cases, chosen by sorting on `hashlib.md5(f"{seed}|{prompt}".encode()).hexdigest()`; return them sorted by (tag, prompt).
5. **You** implement `paired_results(model_a, model_b, cases)`: a list of `(a_ok, b_ok)` booleans (expect found, case-insensitive, in the answer).
6. **You** implement `sign_test_p(wins_a, wins_b)`: the two-sided exact p-value described in the lesson; `1.0` when there are no decisive cases.
7. **You** implement `compare_models(model_a, model_b, cases, alpha=0.05)`: return a dict with `a_only`, `b_only`, `p` and `verdict` (`"a"`, `"b"` or `"no difference"`).
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
